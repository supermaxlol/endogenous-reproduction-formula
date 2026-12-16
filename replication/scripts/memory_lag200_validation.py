#!/usr/bin/env python3
"""Port of Julou 2020 lag_200 (first lactose switch) — validation run."""
import tarfile, json, sys, os
from collections import defaultdict

DL = 0.065
AUTOFLUO_PER_UM = 422.8
FP_PER_DN = 0.0361 * 4
DT = 180  # seconds

# date -> (condition, phase durations minutes) from article dataLoad.R paths
CONDITIONS = {
    "20151204": ("switch_06h", [360, 240, 360, 240, 360, 240]),
    "20151218": ("switch_08h", [360, 240, 480, 240, 480, 240]),  # author-discarded
    "20180206": ("switch_08h", [360, 240, 480, 240, 480, 240]),
    "20180207": ("switch_12h", [360, 240, 720, 360]),
    "20180216": ("switch_12h", [360, 240, 720, 360]),
    "20160912": ("switch_16h", [360, 240, 960, 360]),
    "20161014": ("switch_20h", [360, 240, 1200, 360]),
    "20161007": ("switch_24h", [360, 240, 1440, 360]),
    "20180313": ("switch_24h", [360, 240, 1440, 360]),  # author-discarded
}
DISCARDED = {"20151218", "20180313"}


def parse_lane(lines):
    segs = {}
    cur = None
    cols = None
    for ln in lines:
        if ln.startswith("#CELL"):
            continue
        if ln.startswith("#frame"):
            cols = ln.lstrip("#").strip().split("\t")
            continue
        if ln.startswith(">CELL"):
            p = ln.rstrip("\n").split("\t")
            try:
                cid = int(p[1]); par = int(p[2]); first = int(p[4]); last = int(p[5])
            except Exception:
                cur = None; continue
            cur = {"parent": par, "first": first, "last": last, "frames": {}, "vt": {},
                   "end_type": p[6] if len(p) > 6 else ""}
            segs[cid] = cur
            continue
        if cur is None or cols is None:
            continue
        p = ln.rstrip("\n").split("\t")
        if len(p) < len(cols):
            continue
        d = dict(zip(cols, p))
        try:
            f = int(float(d["frame"]))
            vt = float(d["vertical_top"]); vb = float(d["vertical_botom"])
            fl = float(d.get("fluo_amplitude") or d["fluo_ampl_ch_2"])
        except Exception:
            continue
        length_um = (vb - vt) * DL
        cur["frames"][f] = (fl - AUTOFLUO_PER_UM * length_um) * FP_PER_DN
        cur["vt"][f] = vt
    return segs


def lag200_for_lane(segs, switch_frame, lac_end_frame):
    daughters = defaultdict(list)
    for cid, s in segs.items():
        daughters[s["parent"]].append(cid)
    # touch-exit discard: first frame with vertical_top <= 4um cutoff (61.54px),
    # propagated to progeny (article which_touch_exit / which_to_progeny)
    CUTOFF = 4 / DL
    touch = {}
    mode = os.environ.get("MEMORY_TOUCH_MODE", "coord")
    for cid, s in segs.items():
        if mode == "none":
            tf = None
        elif mode == "exit":
            tf = s["first"] if s.get("end_type") == "exit" else None
        else:
            tf = next((f for f in sorted(s["vt"]) if s["vt"][f] <= CUTOFF), None)
        touch[cid] = tf

    def blocked_from(cid, seen=None):
        vals = [touch[cid]] if touch.get(cid) is not None else []
        par = segs[cid]["parent"]
        if par in segs and par != cid:
            b = blocked_from(par)
            if b is not None:
                vals.append(b)
        return min(vals) if vals else None

    blocked = {cid: blocked_from(cid) for cid in segs}

    def prolonged(cid, f):
        s = segs[cid]
        if blocked[cid] is not None and f >= blocked[cid]:
            return None
        if f in s["frames"]:
            return s["frames"][f]
        if f > s["last"]:
            ds = daughters.get(cid, [])
            if len(ds) == 2:
                vals = [prolonged(d, f) if f in segs[d]["frames"] else None for d in ds]
                # one-generation prolongation (article): daughters' own frames only in practice;
                # recursive call above only falls through if daughter segment ended - treat as lost.
                if all(v is not None for v in vals):
                    return sum(vals)
            return None
        return None

    out = []
    for cid, s in segs.items():
        if not (s["first"] <= switch_frame <= s["last"]):
            continue
        pre_frames = [switch_frame + 1, switch_frame + 2, switch_frame + 3]
        pre = [(f, prolonged(cid, f)) for f in pre_frames]
        pre = [(f, v) for f, v in pre if v is not None]
        if not pre:
            continue
        base = sum(v for _, v in pre) / len(pre)
        tmin_f = max(f for f, _ in pre)
        # trace availability after switch (for fit_lag tail / reach-end)
        last_avail = None
        for f in range(switch_frame, lac_end_frame + 2):
            if prolonged(cid, f) is not None:
                last_avail = f
        if last_avail is None or last_avail <= switch_frame + 4:
            continue  # fit_lag tail condition (>4 frames after switch)
        lag = None
        for f in range(tmin_f + 1, lac_end_frame + 1):
            v = prolonged(cid, f)
            if v is not None and v > base + 200:
                lag = (f - switch_frame) * DT // 60  # minutes
                break
        reach_end = last_avail >= lac_end_frame
        if lag is None:
            lag = float("inf") if reach_end else None
        out.append({"cell": cid, "lag_min": lag, "base": base})
    return out


def main():
    tar_path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/julou_preproc.tar.gz"
    results = {}
    grand = {"present_notNA": 0, "finite": 0, "short": 0, "inf": 0}
    all_finite_lags = []
    tf = tarfile.open(tar_path, "r:gz")
    members = [m for m in tf.getnames() if m.endswith("_frames.txt")]
    by_date = defaultdict(list)
    for m in members:
        parts = m.split("/")
        if len(parts) >= 2 and parts[1] in CONDITIONS:
            by_date[parts[1]].append(m)
    for date in sorted(CONDITIONS):
        cond, durations = CONDITIONS[date]
        switch_frame = durations[0] * 60 // DT
        lac_end_frame = switch_frame + durations[1] * 60 // DT  # exclusive boundary frame
        lags = []
        for m in by_date.get(date, []):
            lines = tf.extractfile(m).read().decode("utf-8", "replace").splitlines()
            segs = parse_lane(lines)
            lags.extend(lag200_for_lane(segs, switch_frame, lac_end_frame - 1))
        finite = [x["lag_min"] for x in lags if x["lag_min"] is not None and x["lag_min"] != float("inf")]
        infs = [x for x in lags if x["lag_min"] == float("inf")]
        short = [x for x in finite if x < 50]
        rec = {"condition": cond, "n_files": len(by_date.get(date, [])),
               "n_notNA": len(lags), "n_finite": len(finite),
               "n_short_lt50": len(short), "n_inf_reach_end": len(infs),
               "short_share_of_notNA": (len(short) / len(lags)) if lags else None}
        results[date] = rec
        print(date, rec)
        if date not in DISCARDED:
            grand["present_notNA"] += len(lags)
            grand["finite"] += len(finite)
            grand["short"] += len(short)
            grand["inf"] += len(infs)
            all_finite_lags.extend(finite)
    tf.close()
    if all_finite_lags:
        import statistics
        s = sorted(all_finite_lags)
        def q(p): return s[min(len(s) - 1, int(p * len(s)))]
        bins = {"<50": sum(1 for x in s if x < 50), "50-60": sum(1 for x in s if 50 <= x < 60),
                "60-180": sum(1 for x in s if 60 <= x <= 180), ">180": sum(1 for x in s if x > 180)}
        print(f"finite lag quantiles min={s[0]} q25={q(.25)} median={statistics.median(s):.0f} q75={q(.75)} max={s[-1]} bins={bins}")
    print("\nVALIDATION POPULATION (excl. author-discarded dates):", grand)
    if grand["present_notNA"]:
        print("short share:", grand["short"] / grand["present_notNA"])
    print("published target: n=1633, short fraction ~0.3 (FLIM.Rmd), 9 replicates")


if __name__ == "__main__":
    main()
