#!/usr/bin/env python3
"""T3: dwell-kink derivation from dilution (frozen).

Registration: formula repo PREREGISTRATION_MEMORY_KINK.md (committed
with this script's SHA-256 BEFORE this run). Question: does
dilution-to-threshold, computed only from pre-final-switch frames,
quantitatively predict short-lag status at the final lactose switch
in held-out experiments?

Pipeline reuse (exact): parsing, calibration and lag_200 from the
frozen dwell script `memory_dwell_run.py` imported unchanged
(Julou 2020 gfp_nb calibration; one-generation daughter prolongation;
present-at-switch lanes; Inf = not-short). Experiments, durations and
author-discarded exclusions are that script's PRIMED/CONTROL tables.

Predictor per lane (pre-switch frames only):
  * ancestor `a` = segment on the lane's parent chain present at the
    glucose-dwell start frame (switch_frame - durations[-2] in frames);
  * depth d = parent links from lane cell up to `a` (divisions elapsed);
  * N0 = median calibrated molecules of `a` over frames
    [dwell_start-3, dwell_start);
  * N_pred = N0 / 2**d  (conservation + symmetric partition; no
    production/degradation during glucose dwell -- an upper-bound
    dilution model, stated as a limitation).
  Predictor undefined if no such ancestor, no N0 frames, or N_pred<=0
  (lane counted, excluded from both AUCs).

Frozen split by experiment (alternating dwell ranks):
  TRAIN = {20151204 (6h), 20180207 (12h#1), 20161014 (20h)}
  TEST  = {20180206 (8h), 20180216 (12h#2), 20160912 (16h),
           20161007 (24h)}
Control 20180516: short-share descriptive only (no priming ancestor
definition); no predictor fitted on it.

Models (fit on TRAIN lanes only, defined-N_pred lanes):
  dilution : logistic P(short) ~ log2(N_pred), x standardised by
             train mean/sd, Newton/IRLS 100 iters, ridge 0.01 on the
             standardised slope (intercept unpenalised).
  hours    : logistic P(short) ~ dwell_hours (comparator, same lanes).
Metrics on TEST lanes: AUC (Mann-Whitney, tie-corrected) for both;
per-test-experiment mean predicted probability vs observed
short-share; MAE across the 4 test experiments (dilution model).
REGISTERED CRITERIA:
  C1 dilution test AUC >= 0.80
  C2 dilution test AUC >= hours-only test AUC
  C3 (calibration check, reported) per-experiment MAE <= 0.20
PRIMARY VERDICT = C1 and C2. Train AUC and N50 (=2**(-b0/b1) on the
raw log2 scale) reported descriptively.

Usage: memory_dwell_kink.py <preproc.tar.gz> <out.json>
       memory_dwell_kink.py --self-test <out.json>
"""
import json
import math
import os
import statistics
import sys
import tarfile
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memory_dwell_run as dw  # frozen pipeline, imported unchanged

TRAIN_EXPS = {"20151204", "20180207", "20161014"}
TEST_EXPS = {"20180206", "20180216", "20160912", "20161007"}
RIDGE = 0.01


def lane_predictor(segs, cid, dwell_start):
    """Return (N_pred, depth, N0) or None. Pre-switch frames only."""
    a = cid; depth = 0; found = None; seen = set()
    while a in segs and a not in seen:
        seen.add(a)
        s = segs[a]
        if s["first"] <= dwell_start <= s["last"]:
            found = a
            break
        a = s["parent"]; depth += 1
    if found is None:
        return None
    s = segs[found]
    vals = [s["frames"][f] for f in range(dwell_start - 3, dwell_start) if f in s["frames"]]
    if not vals:
        return None
    n0 = statistics.median(vals)
    n_pred = n0 / (2 ** depth)
    if not (n_pred > 0):
        return None
    return n_pred, depth, n0


def fit_logistic(xs, ys):
    """Standardised-x logistic regression, Newton steps, ridge on slope.
    Returns (b0_raw, b1_raw, x_mean, x_sd) on the raw x scale."""
    n = len(xs)
    mx = sum(xs) / n
    var = sum((x - mx) ** 2 for x in xs) / n
    sd = math.sqrt(var) if var > 0 else 1.0
    if sd == 0:
        sd = 1.0
    zs = [(x - mx) / sd for x in xs]
    b0 = 0.0; b1 = 0.0
    for _ in range(100):
        g0 = g1 = h00 = h01 = h11 = 0.0
        for z, y in zip(zs, ys):
            eta = max(-35.0, min(35.0, b0 + b1 * z))
            p = 1.0 / (1.0 + math.exp(-eta))
            w = max(p * (1 - p), 1e-12)
            g0 += (y - p); g1 += (y - p) * z
            h00 += w; h01 += w * z; h11 += w * z * z
        g1 -= RIDGE * b1
        h11 += RIDGE
        det = h00 * h11 - h01 * h01
        if abs(det) < 1e-14:
            break
        d0 = (h11 * g0 - h01 * g1) / det
        d1 = (h00 * g1 - h01 * g0) / det
        b0 += d0; b1 += d1
        if abs(d0) < 1e-10 and abs(d1) < 1e-10:
            break
    b1_raw = b1 / sd
    b0_raw = b0 - b1 * mx / sd
    return b0_raw, b1_raw, mx, sd


def predict(b0, b1, x):
    eta = max(-35.0, min(35.0, b0 + b1 * x))
    return 1.0 / (1.0 + math.exp(-eta))


def auc(scores, labels):
    """Mann-Whitney AUC with tie handling."""
    pairs = sorted(zip(scores, labels))
    n_pos = sum(labels); n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        return None
    # rank with ties (average ranks, 1-based)
    ranks = [0.0] * len(pairs)
    i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg = (i + 1 + j + 1) / 2.0
        for k in range(i, j + 1):
            ranks[k] = avg
        i = j + 1
    rank_sum_pos = sum(r for r, (_s, y) in zip(ranks, pairs) if y == 1)
    return (rank_sum_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def collect(tar_path):
    tf = tarfile.open(tar_path, "r:gz")
    members = [m for m in tf.getnames() if m.endswith("_frames.txt")]
    by_date = defaultdict(list)
    for m in members:
        parts = m.split("/")
        if len(parts) >= 2:
            by_date[parts[1]].append(m)
    lanes = []          # primed lanes: dicts exp,dwell_h,short,n_pred(possibly None)
    control_short = {}
    for date, (cond, durations, primed) in (
            [(d, v + (True,)) for d, v in dw.PRIMED.items()] +
            [(d, v + (False,)) for d, v in dw.CONTROL.items()]):
        switch_frame = sum(durations[:-1]) * 60 // dw.DT
        lac_end_last = switch_frame + durations[-1] * 60 // dw.DT - 1
        dwell_h = durations[-2] / 60.0 if primed else 26.0
        dwell_start = switch_frame - durations[-2] * 60 // dw.DT if primed else None
        n_short = n_tot = 0
        for mname in by_date.get(date, []):
            lines = tf.extractfile(mname).read().decode("utf-8", "replace").splitlines()
            segs = dw.parse_lane(lines)
            if not segs:
                continue
            lags, _npres = dw.lag200_for_lane(segs, switch_frame, lac_end_last)
            for entry in lags:
                lag = entry["lag_min"]
                short = 1 if (math.isfinite(lag) and lag < 50) else 0
                n_tot += 1; n_short += short
                if primed:
                    pred = lane_predictor(segs, entry["cell"], dwell_start)
                    lanes.append({
                        "exp": date, "dwell_h": dwell_h, "short": short,
                        "n_pred": pred[0] if pred else None,
                        "depth": pred[1] if pred else None,
                        "n0": pred[2] if pred else None,
                    })
        if not primed:
            control_short[date] = {"n": n_tot, "short_share": (n_short / n_tot if n_tot else None)}
        print(f"[exp] {date} {cond} primed={primed} lanes={n_tot} short_share={n_short / n_tot if n_tot else None}", flush=True)
    tf.close()
    return lanes, control_short


def analyse(tar_path):
    lanes, control_short = collect(tar_path)
    defined = [ln for ln in lanes if ln["n_pred"] is not None]
    train = [ln for ln in defined if ln["exp"] in TRAIN_EXPS]
    test = [ln for ln in defined if ln["exp"] in TEST_EXPS]
    # dilution model
    b0, b1, _mx, _sd = fit_logistic([math.log2(ln["n_pred"]) for ln in train],
                                    [ln["short"] for ln in train])
    # hours comparator on the same train/test lanes
    h0, h1, _hmx, _hsd = fit_logistic([ln["dwell_h"] for ln in train],
                                     [ln["short"] for ln in train])
    test_scores_d = [predict(b0, b1, math.log2(ln["n_pred"])) for ln in test]
    test_scores_h = [predict(h0, h1, ln["dwell_h"]) for ln in test]
    y_test = [ln["short"] for ln in test]
    auc_d = auc(test_scores_d, y_test)
    auc_h = auc(test_scores_h, y_test)
    train_scores = [predict(b0, b1, math.log2(ln["n_pred"])) for ln in train]
    auc_train = auc(train_scores, [ln["short"] for ln in train])
    per_exp = {}
    for exp in sorted(TEST_EXPS):
        idx = [i for i, ln in enumerate(test) if ln["exp"] == exp]
        if idx:
            pred_mean = sum(test_scores_d[i] for i in idx) / len(idx)
            obs = sum(test[i]["short"] for i in idx) / len(idx)
            per_exp[exp] = {"n_test_lanes_defined": len(idx),
                            "observed_short_share": obs,
                            "predicted_mean_prob": pred_mean,
                            "abs_error": abs(pred_mean - obs)}
    mae = (sum(v["abs_error"] for v in per_exp.values()) / len(per_exp)) if per_exp else None
    exp_summary = {}
    for exp in sorted({ln["exp"] for ln in lanes}):
        els = [ln for ln in lanes if ln["exp"] == exp]
        defs = [ln for ln in els if ln["n_pred"] is not None]
        exp_summary[exp] = {
            "dwell_h": els[0]["dwell_h"] if els else None,
            "split": "train" if exp in TRAIN_EXPS else ("test" if exp in TEST_EXPS else None),
            "n_lanes_notNA": len(els),
            "n_defined": len(defs),
            "observed_short_share_all_lanes": (sum(ln["short"] for ln in els) / len(els)) if els else None,
            "median_depth": statistics.median([ln["depth"] for ln in defs]) if defs else None,
            "median_n0": statistics.median([ln["n0"] for ln in defs]) if defs else None,
            "median_n_pred": statistics.median([ln["n_pred"] for ln in defs]) if defs else None,
        }
    C1 = auc_d is not None and auc_d >= 0.80
    C2 = auc_d is not None and auc_h is not None and auc_d >= auc_h
    C3 = mae is not None and mae <= 0.20
    n50 = (2 ** (-b0 / b1)) if b1 != 0 else None
    return {
        "config": {"train_exps": sorted(TRAIN_EXPS), "test_exps": sorted(TEST_EXPS),
                   "ridge": RIDGE},
        "experiments": exp_summary,
        "control_short_share": control_short,
        "dilution_model_trainfit": {"b0": b0, "b1_log2npred": b1, "N50_molecules": n50,
                                    "train_AUC_in_sample": auc_train},
        "hours_model_trainfit": {"b0": h0, "b1_per_hour": h1},
        "test": {"n_lanes_defined": len(test), "n_short": sum(y_test),
                 "AUC_dilution": auc_d, "AUC_hours_only": auc_h,
                 "per_experiment": per_exp, "short_share_MAE": mae},
        "criteria": {"C1_AUC_ge_0p80": bool(C1), "C2_dilution_ge_hours": bool(C2),
                     "C3_MAE_le_0p20": bool(C3), "primary_verdict_C1_and_C2": bool(C1 and C2)},
    }


def self_test(out_path):
    # AUC known case: scores [.1,.4,.35,.8], labels [0,0,1,1] -> 0.75
    a = auc([0.1, 0.4, 0.35, 0.8], [0, 0, 1, 1])
    assert abs(a - 0.75) < 1e-12, a
    # logistic recovery on synthetic separable data
    xs = [-2.0, -1.0, 1.0, 2.0, -1.5, 1.5]
    ys = [0, 0, 1, 1, 0, 1]
    b0, b1, _mx, _sd = fit_logistic(xs, ys)
    assert b1 > 0, (b0, b1)
    a2 = auc([predict(b0, b1, x) for x in xs], ys)
    assert a2 == 1.0, a2
    # predictor: depth halves molecules per division
    segs = {1: {"parent": 0, "first": 0, "last": 10, "frames": {7: 800.0, 8: 800.0, 9: 800.0}},
            2: {"parent": 1, "first": 11, "last": 20, "frames": {15: 0.0}},
            3: {"parent": 2, "first": 21, "last": 30, "frames": {25: 0.0}}}
    pr = lane_predictor(segs, 3, dwell_start=10)
    assert pr is not None and pr[1] == 2 and abs(pr[0] - 200.0) < 1e-9, pr
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic_AUC": a, "fit_b0": b0, "fit_b1": b1,
                   "predictor_check": pr}, fh)
    print("SELF-TEST PASS", a, b0, b1, pr)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps({k: res[k] for k in ("dilution_model_trainfit", "test", "criteria")}, indent=2)[:4000])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
