#!/usr/bin/env python3
"""Memory dwell successor run — FROZEN by
REAL_MEASUREMENT_MEMORY_DWELL_REGISTRATION.md (formula repo) before this
script was run on outcomes. Replication/bridge estimand only; the withdrawn
memory-BENEFIT claim is not revived by any result here.

Frozen choices (see registration doc for full text):
  * Calibration: gfp_nb = (fluo - 422.8*length_um) * 0.1444,
    length_um = (vertical_botom - vertical_top) * 0.065
    (Julou 2020 dataLoad.R, Kaiser2018 params; fluo = fluo_amplitude
    in older files, fluo_ampl_ch_2 in newer MMStack files).
  * lag_200 port of MoM_lacInduction_Lags_Estimation.Rmd: one-generation
    daughter prolongation (sum of 2 daughters; trace ends if <2),
    pre-switch mean over frames switch+1..+3 (dt=180 s), first frame
    after that window exceeding pre-switch + 200 molecules;
    no crossing by lactose-phase end -> Inf if trace reaches phase end,
    else NA (excluded). Present-at-switch cells only.
  * Touch-exit discard: NONE (core validated port). Deviation recorded:
    article touch semantics do not transfer literally to deposited
    coordinates (validation doc: coordinate/exit variants give
    n=1238/1204 vs published 1633; core gives 1725).
  * Experiments: article conditions switch_06h..24h + switch_late control,
    author-discarded dates excluded (20151218, 20180313 primed;
    20161021, 20170108, 20180615 controls; 20160526 switch_12h_old
    excluded as discarded + outside ^switch_[0-9]+h$).
    Retained: primed 20151204, 20180206, 20180207, 20180216, 20160912,
    20161014, 20161007; control 20180516 only.
  * Estimand: at the FINAL glucose->lactose switch of each primed
    experiment (control: its only switch), per-experiment median finite
    lag_200 and short (<50 min, Inf counts as not-short) share of notNA.
    Primary summaries (all reported, no selection):
      A) Spearman rho across the 7 primed experiments between glucose
         dwell hours (6,8,12,12,16,20,24) and per-experiment median
         finite lag; exact permutation p over all 7! dwell-label
         assignments, two-sided.
      B) Priming contrast (descriptive, no p-value: single control
         experiment): mean per-experiment short share, primed vs control.
         Experiments with zero notNA lags (short share undefined) are
         excluded from these means and counted in the output
         (engineering amendment after run 49629148809 crashed on
         mean(None) before producing any results; no outcome was seen).
    Bridge quality flag: finite+Inf fraction of present-at-switch cells
    per experiment (reported; <50% would flag data-quality failure).
Usage: memory_dwell_run.py <preproc.tar.gz> <out.json>
       memory_dwell_run.py --self-test <out.json>
"""
import itertools
import json
import math
import statistics
import sys
import tarfile
from collections import defaultdict

DL = 0.065
AUTOFLUO = 422.8
FP_PER_DN = 0.0361 * 4
DT = 180

PRIMED = {
    "20151204": ("switch_06h", [360, 240, 360, 240, 360, 240]),
    # Amendment 2 (structural, pre-rerun): deposited 20180206 files end at
    # frame 439 = prefix protocol [360,240,480,240] min exactly, and median
    # calibrated GFP jumps at frame 360 (5 -> 2658 molecules by frame 390),
    # confirming the final lactose switch there (dwell 480 min = 8 h).
    # Frozen run 49630034436 used the full condition durations (switch at
    # frame 600, beyond deposited data -> present=0, excluded there).
    "20180206": ("switch_08h", [360, 240, 480, 240]),
    "20180207": ("switch_12h", [360, 240, 720, 360]),
    "20180216": ("switch_12h", [360, 240, 720, 360]),
    "20160912": ("switch_16h", [360, 240, 960, 360]),
    "20161014": ("switch_20h", [360, 240, 1200, 360]),
    "20161007": ("switch_24h", [360, 240, 1440, 360]),
}
CONTROL = {
    "20180516": ("switch_late", [1560, 480]),
}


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
            cur = {"parent": par, "first": first, "last": last, "frames": {}}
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
        cur["frames"][f] = (fl - AUTOFLUO * length_um) * FP_PER_DN
    return segs


def lag200_for_lane(segs, switch_frame, lac_end_last_frame):
    daughters = defaultdict(list)
    for cid, s in segs.items():
        daughters[s["parent"]].append(cid)

    def prolonged(cid, f):
        s = segs[cid]
        if f in s["frames"]:
            return s["frames"][f]
        if f > s["last"]:
            ds = daughters.get(cid, [])
            if len(ds) == 2:
                vals = []
                for d in ds:
                    if f in segs[d]["frames"]:
                        vals.append(segs[d]["frames"][f])
                if len(vals) == 2:
                    return sum(vals)
            return None
        return None

    out = []
    n_present = 0
    for cid, s in segs.items():
        if not (s["first"] <= switch_frame <= s["last"]):
            continue
        n_present += 1
        pre = [(f, prolonged(cid, f)) for f in
               (switch_frame + 1, switch_frame + 2, switch_frame + 3)]
        pre = [(f, v) for f, v in pre if v is not None]
        if not pre:
            continue
        base = sum(v for _, v in pre) / len(pre)
        tmin_f = max(f for f, _ in pre)
        last_avail = None
        for f in range(switch_frame, lac_end_last_frame + 1):
            if prolonged(cid, f) is not None:
                last_avail = f
        if last_avail is None or last_avail <= switch_frame + 4:
            continue
        lag = None
        for f in range(tmin_f + 1, lac_end_last_frame + 1):
            v = prolonged(cid, f)
            if v is not None and v > base + 200:
                lag = (f - switch_frame) * DT // 60
                break
        if lag is None:
            lag = float("inf") if last_avail >= lac_end_last_frame else None
        if lag is not None:
            out.append({"cell": cid, "lag_min": lag, "base": base})
    return out, n_present


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(xs, ys):
    rx, ry = ranks(xs), ranks(ys)
    n = len(xs)
    mx = sum(rx) / n; my = sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")


def summarise(lags_entry):
    finite = sorted(x["lag_min"] for x in lags_entry if x["lag_min"] != float("inf"))
    n_notna = len(lags_entry)
    n_short = sum(1 for x in finite if x < 50)
    return {
        "n_notNA": n_notna, "n_finite": len(finite),
        "n_inf": n_notna - len(finite), "n_short_lt50": n_short,
        "short_share_notNA": (n_short / n_notna) if n_notna else None,
        "median_finite_min": statistics.median(finite) if finite else None,
        "q25_finite_min": finite[len(finite) // 4] if finite else None,
        "q75_finite_min": finite[(3 * len(finite)) // 4] if finite else None,
        "min_finite_min": finite[0] if finite else None,
        "max_finite_min": finite[-1] if finite else None,
    }


def run(tar_path):
    experiments = {}
    primed_pts = []  # (date, dwell_h, median_finite)
    primed_shorts = []
    control_shorts = []
    tf = tarfile.open(tar_path, "r:gz")
    members = [m for m in tf.getnames() if m.endswith("_frames.txt")]
    by_date = defaultdict(list)
    for m in members:
        parts = m.split("/")
        if len(parts) >= 2:
            by_date[parts[1]].append(m)

    def process(date, cond, durations, primed):
        switch_frame = sum(durations[:-1]) * 60 // DT
        lac_end_last = switch_frame + durations[-1] * 60 // DT - 1
        lags = []
        n_present = 0
        for m in by_date.get(date, []):
            lines = tf.extractfile(m).read().decode("utf-8", "replace").splitlines()
            segs = parse_lane(lines)
            lo, npres = lag200_for_lane(segs, switch_frame, lac_end_last)
            lags.extend(lo); n_present += npres
        s = summarise(lags)
        s.update({"condition": cond, "primed": primed,
                  "n_files": len(by_date.get(date, [])),
                  "n_present_at_switch": n_present,
                  "frac_notNA_of_present": (s["n_notNA"] / n_present) if n_present else None,
                  "dwell_hours": (durations[-2] / 60.0) if primed else 26.0,
                  "switch_frame": switch_frame})
        print(f"[exp] {date} {cond} files={s['n_files']} present={n_present} "
              f"notNA={s['n_notNA']} finite={s['n_finite']}", flush=True)
        return s

    n_excluded_none = {"primed": 0, "control": 0}
    for date, (cond, dur) in PRIMED.items():
        s = process(date, cond, dur, True)
        experiments[date] = s
        if s["median_finite_min"] is not None:
            primed_pts.append((date, s["dwell_hours"], s["median_finite_min"]))
        if s["short_share_notNA"] is None:
            n_excluded_none["primed"] += 1
        else:
            primed_shorts.append(s["short_share_notNA"])
    for date, (cond, dur) in CONTROL.items():
        s = process(date, cond, dur, False)
        experiments[date] = s
        if s["short_share_notNA"] is None:
            n_excluded_none["control"] += 1
        else:
            control_shorts.append(s["short_share_notNA"])
    tf.close()

    dwells = [d for _, d, _ in primed_pts]
    medians = [m for _, _, m in primed_pts]
    rho = spearman(dwells, medians)
    n_ge = 0; n_perm = 0
    for perm in itertools.permutations(range(len(dwells))):
        pd = [dwells[perm[i]] for i in range(len(dwells))]
        rp = spearman(pd, medians)
        n_perm += 1
        if abs(rp) >= abs(rho) - 1e-12:
            n_ge += 1
    result = {
        "experiments": experiments,
        "primed_spearman_dwell_vs_median_lag": {
            "points": [{"date": d, "dwell_h": dw, "median_min": m}
                       for d, dw, m in primed_pts],
            "rho": rho, "permutation_two_sided_p": n_ge / n_perm,
            "n_permutations": n_perm},
        "priming_contrast_descriptive": {
            "primed_mean_short_share":
                statistics.mean(primed_shorts) if primed_shorts else None,
            "control_short_shares": control_shorts,
            "n_experiments_excluded_none_short_share": n_excluded_none,
            "difference_primed_mean_minus_control_mean":
                (statistics.mean(primed_shorts) - statistics.mean(control_shorts))
                if primed_shorts and control_shorts else None},
    }
    return result


def self_test(out_path):
    # synthetic lane: cell 1 present at switch frame 120, baseline 100,
    # jumps to 500 at frame 130 -> lag 30 min. Cell 2 divides at 124 into
    # daughters summing to cross at frame 135 -> lag 45 min.
    segs = {
        1: {"parent": -1, "first": 0, "last": 200,
            "frames": {f: (500.0 if f >= 130 else 100.0) for f in range(0, 201)}},
        2: {"parent": -1, "first": 0, "last": 124,
            "frames": {f: 50.0 for f in range(0, 125)}},
        3: {"parent": 2, "first": 125, "last": 200,
            "frames": {f: (200.0 if f >= 135 else 30.0) for f in range(125, 201)}},
        4: {"parent": 2, "first": 125, "last": 200,
            "frames": {f: (200.0 if f >= 135 else 30.0) for f in range(125, 201)}},
    }
    out, npres = lag200_for_lane(segs, 120, 199)
    by_cell = {x["cell"]: x["lag_min"] for x in out}
    assert npres == 2, npres
    assert by_cell.get(1) == 30, by_cell
    assert by_cell.get(2) == 45, by_cell
    assert spearman([6, 12, 24], [30, 60, 90]) == 1.0
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "lags": {str(k): v for k, v in by_cell.items()}}, fh)
    print("SELF-TEST PASS", by_cell)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    tar_path, out_path = args[0], args[1]
    res = run(tar_path)
    with open(out_path, "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2)[:8000])
    print("WROTE", out_path)


if __name__ == "__main__":
    main()
