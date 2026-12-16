#!/usr/bin/env python3
"""Watcher-R (Tier-R relaxed gate): author-tracked SOS first-crossing rates.

Registration: formula repo PREREGISTRATION_RELAXED_GATES.md (W-R),
frozen before this run. Adjacent quantity ONLY: first-crossing time
to high-SOS state per author-tracked (BACMMAN) mother-machine
lineage in Jaramillo-Riveri et al. 2022's deposited matrices
(GitLab MEKlab/growth-sos-msb-2021 @ 53b99e6). No re-tracking from
images; no repair-outcome or organ-benefit claim.

Frozen processing (authors' mmc_postanalysis semantics):
  * Experiments: Data tables/{WT,2pal}/<date>_<strain>_<media>_Analysis_tables/
    (media Gly/Glu/Gluaa); skip dirs matching authors' excluded
    repeats {Gly_20191222, Gluaa_20191101} (media_date substring).
  * Matrices are headerless numeric CSVs (rows=lineages, cols=frames);
    read all rows as data (stated divergence from MATLAB readtable).
  * Per lineage: valid entries = finite entries of lengthmat row;
    GFP valid entries aligned by position; lengths must match else
    lineage skipped (counted). Time_h = frame_index * interval_min/60
    (interval parsed from the experiment's interval*.txt filename).
  * GFP smoothed: 5-point moving average, edge windows truncated
    (MATLAB smooth(x,5) convention). Minimal filter: >=10 valid frames.
  * Primary: strain 2pal, threshold 5.0. Lineages starting smoothed
    GFP < 5 only. Event = first frame smoothed >= 5; exposure =
    event time else last time. alpha_media = events / exposure_hours,
    pooled over repeats. Criterion: alpha ordering Gluaa > Glu > Gly
    AND repeat-cluster bootstrap (10,000, seed 20261231) 95% CI for
    alpha_Gluaa - alpha_Gly excludes 0 (positive side).
  * Secondary (descriptive): WT alphas at thr 5; sweep thr in
    {10,15,20} for 2pal (ordering check count); crossing fractions.
Per-file SHA-256 of every used CSV is recorded in the output.

Usage: watcher_tierr.py <extracted_repo_root> <out.json>
       watcher_tierr.py --self-test <out.json>
"""
import hashlib
import json
import os
import re
import sys

import numpy as np

BOOT_N = 10000
BOOT_SEED = 20261231
PRIMARY_THR = 5.0
SWEEP = [10.0, 15.0, 20.0]
EXCLUDED = ("Gly_20191222", "Gluaa_20191101")
MIN_FRAMES = 10
DIR_RE = re.compile(r"^(\d{8})_(WT|2pal)_(Gluaa|Glu|Gly)_Analysis_tables$")


def smooth5(x):
    x = np.asarray(x, dtype=float)
    n = len(x)
    if n == 0:
        return x
    c = np.concatenate([[0.0], np.cumsum(x)])
    out = np.empty(n)
    for i in range(n):
        lo = max(0, i - 2); hi = min(n, i + 3)
        out[i] = (c[hi] - c[lo]) / (hi - lo)
    return out


def read_matrix(path):
    with open(path, "rb") as fh:
        data = fh.read()
    sha = hashlib.sha256(data).hexdigest()
    txt = data.decode("utf-8", errors="replace")
    rows = []
    for line in txt.splitlines():
        line = line.strip()
        if not line:
            continue
        vals = []
        for tok in line.split(","):
            tok = tok.strip()
            if tok == "" or tok.lower() in ("nan", "na"):
                vals.append(np.nan)
            else:
                try:
                    vals.append(float(tok))
                except ValueError:
                    vals.append(np.nan)
        rows.append(vals)
    if not rows:
        return np.zeros((0, 0)), sha
    w = max(len(r) for r in rows)
    M = np.full((len(rows), w), np.nan)
    for i, r in enumerate(rows):
        M[i, :len(r)] = r
    return M, sha


def find_data_root(root):
    hits = []
    for dirpath, dirnames, _files in os.walk(root):
        if os.path.basename(dirpath) == "Data tables":
            hits.append(dirpath)
    if not hits:
        raise FileNotFoundError(f"no 'Data tables' dir under {root}")
    hits.sort(key=len)
    return hits[0]


def lineage_events(exp_dir):
    """Return (events_list, exposure_list, diag) at each threshold handled by caller via raw series.
    Here: return list of (smoothed_gfp_valid, interval_min) per kept lineage + diag."""
    files = os.listdir(exp_dir)
    def find(suffix):
        m = [f for f in files if f.endswith(suffix)]
        return sorted(m)[0] if m else None
    f_len = find("_lengthmats.csv"); f_gfp = find("_gfpmat_scaled.csv")
    if f_len is None or f_gfp is None:
        return [], {"missing_matrices": True}
    int_files = [f for f in files if f.startswith("interval") and f.endswith(".txt")]
    interval_min = None
    if int_files:
        m = re.search(r"\d+", int_files[0].split("=")[-1])
        if m:
            interval_min = float(m.group(0))
    if interval_min is None:
        return [], {"missing_interval": True}
    L, sha_l = read_matrix(os.path.join(exp_dir, f_len))
    G, sha_g = read_matrix(os.path.join(exp_dir, f_gfp))
    diag = {"sha_length": sha_l, "sha_gfp": sha_g, "interval_min": interval_min,
            "n_rows_length": int(L.shape[0]), "n_rows_gfp": int(G.shape[0]),
            "skipped_len_mismatch": 0, "skipped_short": 0, "kept": 0}
    series = []
    n = min(L.shape[0], G.shape[0])
    for i in range(n):
        lv = L[i][np.isfinite(L[i])]
        gv = G[i][:len(lv)] if np.isfinite(G[i]).sum() >= len(lv) else G[i][np.isfinite(G[i])]
        # authors: valids trimmed independently; lengths must match
        gv_all = G[i][np.isfinite(G[i])]
        if len(gv_all) != len(lv):
            diag["skipped_len_mismatch"] += 1
            continue
        if len(lv) < MIN_FRAMES:
            diag["skipped_short"] += 1
            continue
        series.append(smooth5(gv_all))
        diag["kept"] += 1
    return series, diag


def alpha_for(series_list, interval_min, thr):
    """series_list: list of smoothed GFP arrays (one experiment).
    Returns (events, exposure_hours) pooled."""
    events = 0; exposure = 0.0
    for s in series_list:
        if len(s) == 0 or not (s[0] < thr):
            continue
        t = np.arange(len(s)) * interval_min / 60.0
        idx = np.where(s >= thr)[0]
        if len(idx):
            events += 1; exposure += float(t[idx[0]])
        else:
            exposure += float(t[-1])
    return events, exposure


def analyse(root):
    data_root = find_data_root(root)
    inventory = []
    # per (strain, media, repeat): {interval, series}
    repeats = {}  # (strain, media) -> list of dicts
    for strain in ("WT", "2pal"):
        sdir = os.path.join(data_root, strain)
        if not os.path.isdir(sdir):
            continue
        for dname in sorted(os.listdir(sdir)):
            m = DIR_RE.match(dname)
            if not m:
                inventory.append({"dir": dname, "status": "name_unparsed"})
                continue
            date, _strain, media = m.group(1), m.group(2), m.group(3)
            if any(f"{media}_{date}" in ex or ex in dname for ex in EXCLUDED):
                inventory.append({"dir": dname, "status": "excluded_author_repeat"})
                continue
            exp_dir = os.path.join(sdir, dname)
            series, diag = lineage_events(exp_dir)
            inventory.append({"dir": dname, "strain": strain, "media": media,
                              "date": date, **diag})
            if series:
                repeats.setdefault((strain, media), []).append(
                    {"repeat": dname, "interval_min": diag["interval_min"],
                     "series": series})
    def pooled_alpha(strain, media, thr):
        ev = 0; ex = 0.0; per_rep = []
        for r in repeats.get((strain, media), []):
            e, x = alpha_for(r["series"], r["interval_min"], thr)
            ev += e; ex += x
            per_rep.append({"repeat": r["repeat"], "events": e,
                            "exposure_h": x, "alpha": (e / x if x > 0 else None)})
        return (ev / ex if ex > 0 else None), ev, ex, per_rep

    primary = {}
    for media in ("Gly", "Glu", "Gluaa"):
        a, ev, ex, per_rep = pooled_alpha("2pal", media, PRIMARY_THR)
        primary[media] = {"alpha": a, "events": ev, "exposure_h": ex,
                          "n_repeats": len(per_rep), "per_repeat": per_rep}
    # repeat-cluster bootstrap for alphas and diffs (2pal, thr5)
    rng = np.random.default_rng(BOOT_SEED)
    def boot_alpha(strain, media, thr):
        reps = repeats.get((strain, media), [])
        agg = []
        for r in reps:
            agg.append(alpha_for(r["series"], r["interval_min"], thr))
        if not agg:
            return np.array([])
        idx = rng.integers(0, len(agg), size=(BOOT_N, len(agg)))
        ev = np.array([a[0] for a in agg]); ex = np.array([a[1] for a in agg])
        return ev[idx].sum(axis=1) / np.maximum(ex[idx].sum(axis=1), 1e-12)
    boots = {med: boot_alpha("2pal", med, PRIMARY_THR) for med in ("Gly", "Glu", "Gluaa")}
    def ci(arr):
        return [float(np.percentile(arr, 2.5)), float(np.percentile(arr, 97.5))] if len(arr) else None
    diff_gl_gly = boots["Gluaa"] - boots["Gly"] if len(boots["Gluaa"]) and len(boots["Gly"]) else np.array([])
    boot_out = {med: {"alpha_ci95": ci(boots[med])} for med in boots}
    boot_out["diff_Gluaa_minus_Gly_ci95"] = ci(diff_gl_gly)
    boot_out["diff_Gluaa_minus_Glu_ci95"] = ci(boots["Gluaa"] - boots["Glu"]) if len(boots["Gluaa"]) else None
    boot_out["diff_Glu_minus_Gly_ci95"] = ci(boots["Glu"] - boots["Gly"]) if len(boots["Glu"]) else None
    a_gly, a_glu, a_gluaa = (primary[m]["alpha"] for m in ("Gly", "Glu", "Gluaa"))
    ordering = (None not in (a_gly, a_glu, a_gluaa) and a_gluaa > a_glu > a_gly)
    sep = bool(len(diff_gl_gly) and np.percentile(diff_gl_gly, 2.5) > 0)
    sweep = {}
    for thr in SWEEP:
        row = {}
        for media in ("Gly", "Glu", "Gluaa"):
            a, ev, ex, _ = pooled_alpha("2pal", media, thr)
            row[media] = a
        sweep[str(thr)] = row
    wt = {}
    for media in ("Gly", "Glu", "Gluaa"):
        a, ev, ex, _ = pooled_alpha("WT", media, PRIMARY_THR)
        wt[media] = {"alpha": a, "events": ev, "exposure_h": ex}
    return {
        "inventory": inventory,
        "primary_2pal_thr5": primary,
        "bootstrap": boot_out,
        "criterion_ordering_Gluaa_gt_Glu_gt_Gly": bool(ordering),
        "criterion_ci_separation_Gluaa_over_Gly": sep,
        "reproduction_pass": bool(ordering and sep),
        "sweep_secondary_2pal": sweep,
        "wt_control_thr5": wt,
        "config": {"boot_n": BOOT_N, "boot_seed": BOOT_SEED, "primary_thr": PRIMARY_THR,
                   "sweep": SWEEP, "min_frames": MIN_FRAMES, "excluded_repeats": list(EXCLUDED)},
    }


def mat_csv(M):
    lines = []
    for row in M:
        lines.append(",".join("" if not np.isfinite(v) else f"{v:.4f}" for v in row))
    return "\n".join(lines) + "\n"


def self_test(out_path):
    rng = np.random.default_rng(3)
    root = out_path + "_tree"
    os.makedirs(root, exist_ok=True)
    # (media, cross_prob, cross_frame)
    plan = {"Gly": (0.1, 80), "Glu": (0.3, 50), "Gluaa": (0.6, 20)}
    for strain in ("WT", "2pal"):
        for media, (pcross, frame) in plan.items():
            for rep in range(2):
                d = os.path.join(root, "Data tables", strain,
                                 f"20210{rep+1}01_{strain}_{media}_Analysis_tables")
                os.makedirs(d, exist_ok=True)
                n = 40
                L = np.full((n, 100), 2.0)
                G = np.full((n, 100), 1.5)
                for i in range(n):
                    p = pcross if strain == "2pal" else 0.0
                    if rng.random() < p:
                        G[i, frame:] = 8.0
                with open(os.path.join(d, f"x_lengthmats.csv"), "w") as fh:
                    fh.write(mat_csv(L))
                with open(os.path.join(d, f"x_gfpmat_scaled.csv"), "w") as fh:
                    fh.write(mat_csv(G))
                with open(os.path.join(d, "interval = 5 min.txt"), "w") as fh:
                    fh.write("5\n")
    res = analyse(root)
    assert res["criterion_ordering_Gluaa_gt_Glu_gt_Gly"], res["primary_2pal_thr5"]
    assert res["reproduction_pass"], res["bootstrap"]
    assert res["wt_control_thr5"]["Glu"]["events"] == 0
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS",
                   "primary_alphas": {m: res["primary_2pal_thr5"][m]["alpha"] for m in ("Gly", "Glu", "Gluaa")}}, fh)
    print("SELF-TEST PASS", {m: res["primary_2pal_thr5"][m]["alpha"] for m in ("Gly", "Glu", "Gluaa")})


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2, default=str)
    print("reproduction_pass:", res["reproduction_pass"],
          "ordering:", res["criterion_ordering_Gluaa_gt_Glu_gt_Gly"],
          "ci_sep:", res["criterion_ci_separation_Gluaa_over_Gly"])
    for med in ("Gly", "Glu", "Gluaa"):
        p = res["primary_2pal_thr5"][med]
        print(med, "alpha=", p["alpha"], "events=", p["events"], "repeats=", p["n_repeats"])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
