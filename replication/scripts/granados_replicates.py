#!/usr/bin/env python3
"""Granados replicates completion (Study 106 open item 3b) — descriptive.

Inputs (Edinburgh DataShare ds/2214, verified by caller):
  * fig2_stress_type_replicates.json — publisher nucLocNorm matrices,
    hog1/nacl/rep1 (211 cells) and rep2 (206 cells), 96 timepoints,
    origin index 49 in both. No times vector in this file.
  * fig2_stress_type_expts.json — hog1/nacl pooled experiment
    (210 cells, raw nucLoc + per-cell times), SHA-256 pinned in Study 106.

Frozen computations:
  * Per replicate: median peak nucLocNorm over indices [origin, origin+24]
    (~0-60 min at the files' ~2.5 min spacing; expts times confirm spacing),
    IQR, fraction of cells with peak > 1, median pre-origin nucLocNorm
    (baseline check, should be ~0 by publisher normalisation).
  * Expts-file reproduction of Study 106's derived quantity on the same
    210 cells: baseline = median nucLoc over t in [-60,0); derived peak =
    max over t in [0,60] of nucLoc/baseline. (Sanity: published median 1.612.)
  * No cell-level matching between reps and expts files is attempted:
    cell counts differ (211+206 vs 210) and no cell IDs are deposited;
    replicate-level consistency is reported descriptively (n=2 reps).
Usage: granados_replicates.py <replicates.json> <expts.json> <out.json>
       granados_replicates.py --self-test <out.json>
"""
import json
import statistics
import sys


def median(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def peak_stats(matrix, origin, win=24):
    peaks = []
    pres = []
    for row in matrix:
        seg = [v for v in row[origin:origin + win + 1] if v is not None]
        if seg:
            peaks.append(max(seg))
        pre = [v for v in row[:origin] if v is not None]
        if pre:
            pres.append(statistics.median(pre))
    q = lambda xs, p: sorted(xs)[min(len(xs) - 1, int(p * len(xs)))] if xs else None
    return {
        "n_cells": len(matrix),
        "median_peak": median(peaks),
        "peak_q25": q(peaks, 0.25), "peak_q75": q(peaks, 0.75),
        "frac_peak_gt1": (sum(1 for x in peaks if x > 1) / len(peaks)) if peaks else None,
        "median_pre_origin_value": median(pres),
    }


def derived_peaks(expts_nacl):
    gen = expts_nacl["general"]
    times_per_cell = gen["times"]
    nuc = expts_nacl["GFP"]["nucLoc"]
    peaks = []
    for row, times in zip(nuc, times_per_cell):
        base_vals = [v for v, t in zip(row, times) if v is not None and -60 <= t < 0]
        if not base_vals:
            continue
        base = statistics.median(base_vals)
        if not base:
            continue
        cand = [v / base for v, t in zip(row, times)
                if v is not None and 0 <= t <= 60]
        if cand:
            peaks.append(max(cand))
    return peaks


def analyse(rep_path, ex_path):
    reps = json.load(open(rep_path))["hog1"]["nacl"]
    ex = json.load(open(ex_path))["hog1"]["nacl"]
    out = {"replicates_nucLocNorm": {}, "expts_derived": {}}
    for rep in sorted(reps):
        g = reps[rep]["GFP"]
        out["replicates_nucLocNorm"][rep] = {
            "origin": g["origin"], **peak_stats(g["nucLocNorm"], g["origin"])}
    peaks = derived_peaks(ex)
    out["expts_derived"] = {
        "n_cells_with_peak": len(peaks),
        "median_peak_derived": median(peaks),
        "peak_q25": sorted(peaks)[len(peaks) // 4] if peaks else None,
        "peak_q75": sorted(peaks)[(3 * len(peaks)) // 4] if peaks else None,
        "study106_published_median": 1.612,
    }
    return out


def self_test(out_path):
    # synthetic: baseline nucLoc 1.0 -> peak 2.0 in window; derived peak = 2.0
    ex = {"general": {"origin": 4, "times": [[-10, -5, 0, 2, 4] for _ in range(3)]},
          "GFP": {"nucLoc": [[1.0, 1.0, 1.0, 2.0, 1.0]] * 1 + [[1.0, 1.0, 1.0, 1.6, 1.0]] * 2}}
    peaks = derived_peaks(ex)
    assert peaks and abs(statistics.median(peaks) - 1.6) < 1e-9, peaks
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "peaks": peaks}, fh)
    print("SELF-TEST PASS", peaks)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0], args[1])
    with open(args[2], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2))
    print("WROTE", args[2])


if __name__ == "__main__":
    main()
