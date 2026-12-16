#!/usr/bin/env python3
"""Study 112: exact Bayesian regime filter vs fixed EMA (frozen).

Registration: formula repo PREREGISTRATION_MEMORY_BAYES.md
(committed with this script's SHA-256 BEFORE this run). Menu item 1
of MECHANISM_EXPANSION.md's non-EMA line: the exact HMM forward
filter is the optimal filter for the binary geometric-switching
task; it bounds what any memory variant can gain gross of upkeep.
Question: how large is the Bayes-EMA gross gap on the frozen
Study-108 generator? If ~0, memory-class search in this task is
finished; if material, the gap localises where better filters win.

Generator/policies reused unchanged by importing the frozen
Study-108 module `memory_timescale_sweep` (gen_episode, EMA/reactive
run_policies, constants, per-cell seeds MASTER_SEED=20261216), so
streams are identical and paired against Study 108's numbers.
Added policies (same timing convention: observe X_t, then act):
  * bayes       : exact forward filter, hazard p=1/D (known D per
                  cell), emission q=0.75 hidden / exact observable,
                  prior 0.5, action 1[posterior>=0.5], upkeep 0.02.
  * bayesD100   : same filter with hazard fixed at p=1/100 in every
                  cell (misspecified-hazard robustness, descriptive).
Grid/episodes identical to Study 108 (D grid, 200 eps/cell).

REGISTERED CRITERIA (computed exactly here):
  B1 gap exists    : hidden D in {50,100,250}: paired gross gap
                     (bayes - fixed EMA) > 0 with 95% CI excluding 0
                     in all three cells.
  B2 gap material  : gross gap at hidden D=100 >= 0.010 (half the
                     per-step upkeep; anchored to the Study-111
                     diagnostic where a +0.010-0.015 gross edge still
                     lost net to upkeep).
  Verdict "material Bayes gap" = B1 and B2. All other cells/variants
  (observable arm, D=2/5/10/25/1000, bayesD100) reported descriptively.

Usage: memory_bayes112.py <out.json>
       memory_bayes112.py --self-test <out.json>
"""
import json
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import memory_timescale_sweep as base

B1_CELLS = (50, 100, 250)
B2_MIN_GAP = 0.010


def bayes_scores(R_all, X_all, assumed_D, observable):
    """Vectorised exact forward filter over episodes. R_all/X_all:
    (E,T) int arrays. Returns (net, gross) per-episode post-burn means."""
    E, T = R_all.shape
    p = 1.0 / assumed_D
    q = 1.0 if observable else base.Q_HIDDEN
    b = np.full(E, 0.5)
    gross = np.zeros(E); net = np.zeros(E)
    for t in range(T):
        b = b * (1 - p) + (1 - b) * p
        x = X_all[:, t].astype(float)
        if q >= 1.0:
            b = x.copy()
        else:
            # posterior given X_t: emission q if state==cue else 1-q
            num = np.where(x > 0.5, b * q, b * (1 - q))
            den = num + np.where(x > 0.5, (1 - b) * (1 - q), (1 - b) * q)
            b = num / den
        if t >= base.BURN:
            a = (b >= 0.5).astype(int)
            rew = (a == R_all[:, t]).astype(float)
            gross += rew; net += rew - base.UPKEEP
    n = T - base.BURN
    return net / n, gross / n


def paired_stats(a_list, b_list):
    d = np.array(a_list) - np.array(b_list)
    md = float(d.mean()); se = float(d.std(ddof=1) / math.sqrt(len(d)))
    return {"mean_diff": md, "ci95": [md - 1.96 * se, md + 1.96 * se],
            "se": se}


def analyse():
    cells = {}
    for observable in (False, True):
        for D in base.D_GRID:
            seed_int = base.MASTER_SEED * 1000 + D * 10 + (1 if observable else 0)
            rng = random.Random(seed_int)
            R_list, X_list = [], []
            for _ in range(base.EPISODES):
                R, X = base.gen_episode(rng, D, observable)
                R_list.append(R); X_list.append(X)
            R_all = np.array(R_list); X_all = np.array(X_list)
            per = {"reactive": [], "fixed": []}
            per_g = {"reactive": [], "fixed": []}
            for e in range(base.EPISODES):
                res = base.run_policies(R_list[e], X_list[e])
                n = base.T_STEPS - base.BURN
                for pol in per:
                    per[pol].append(res[pol][0] / n)
                    per_g[pol].append(res[pol][1] / n)
            b_net, b_gross = bayes_scores(R_all, X_all, D, observable)
            b1_net, b1_gross = bayes_scores(R_all, X_all, 100, observable)
            cell = {
                "reactive_mean_net": float(np.mean(per["reactive"])),
                "fixed_mean_net": float(np.mean(per["fixed"])),
                "bayes_mean_net": float(b_net.mean()),
                "bayesD100_mean_net": float(b1_net.mean()),
                "bayes_fixed_net": paired_stats(b_net, per["fixed"]),
                "bayes_fixed_gross": paired_stats(b_gross, per_g["fixed"]),
                "bayes_reactive_net": paired_stats(b_net, per["reactive"]),
                "bayesD100_fixed_gross": paired_stats(b1_gross, per_g["fixed"]),
            }
            cells[f"{'obs' if observable else 'hid'}_D{D}"] = cell
    B1 = all(cells[f"hid_D{D}"]["bayes_fixed_gross"]["mean_diff"] > 0
             and cells[f"hid_D{D}"]["bayes_fixed_gross"]["ci95"][0] > 0
             for D in B1_CELLS)
    B2 = cells["hid_D100"]["bayes_fixed_gross"]["mean_diff"] >= B2_MIN_GAP
    return {
        "config": {"T": base.T_STEPS, "burn": base.BURN, "episodes": base.EPISODES,
                   "q_hidden": base.Q_HIDDEN, "alpha": base.ALPHA,
                   "upkeep": base.UPKEEP, "D_grid": base.D_GRID,
                   "master_seed": base.MASTER_SEED,
                   "base_module": "memory_timescale_sweep (Study 108, frozen)"},
        "cells": cells,
        "criteria": {"B1_gap_exists_D50_100_250": bool(B1),
                     "B2_gap_material_D100_ge_0p010": bool(B2),
                     "material_bayes_gap_verdict": bool(B1 and B2)},
    }


def self_test(out_path):
    # (a) persistent regime, 75% cues: Bayes gross >= fixed EMA gross
    R = [1] * 400
    X = [1 if (i % 4 != 3) else 0 for i in range(400)]
    res = base.run_policies(R, X)
    n = 400 - base.BURN
    fixed_gross = res["fixed"][1] / n
    _, b_gross = bayes_scores(np.array([R]), np.array([X]), 50, False)
    assert b_gross[0] >= fixed_gross - 1e-12, (b_gross[0], fixed_gross)
    # (b) exact observable cues: Bayes gross == reactive gross exactly
    R2 = [(i // 3) % 2 for i in range(400)]
    res2 = base.run_policies(R2, R2)
    react2 = res2["reactive"][1] / n
    _, b2_gross = bayes_scores(np.array([R2]), np.array([R2]), 3, True)
    assert abs(b2_gross[0] - react2) < 1e-12, (b2_gross[0], react2)
    # (c) posterior -> ~1 under constant cue 1 (hidden, D=50)
    R3 = np.zeros((1, 400), dtype=int); X3 = np.ones((1, 400), dtype=int)
    # recompute final belief with a tiny inline filter
    b = 0.5; p = 1 / 50; q = base.Q_HIDDEN
    for t in range(400):
        b = b * (1 - p) + (1 - b) * p
        num = b * q; b = num / (num + (1 - b) * (1 - q))
    assert b > 0.98, b  # steady state at p=0.02,q=0.75 is ~0.990
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS",
                   "persistent_fixed_gross": fixed_gross,
                   "persistent_bayes_gross": float(b_gross[0]),
                   "observable_bayes_eq_reactive": float(b2_gross[0]),
                   "posterior_const_cue1": float(b)}, fh)
    print("SELF-TEST PASS", fixed_gross, float(b_gross[0]), float(b2_gross[0]))


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse()
    import hashlib
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    res["base_script_sha256"] = hashlib.sha256(
        open(base.__file__, "rb").read()).hexdigest()
    with open(args[0], "w") as fh:
        json.dump(res, fh, indent=2)
    for k in sorted(res["cells"]):
        c = res["cells"][k]
        print(k, "react=%.4f" % c["reactive_mean_net"],
              "fixed=%.4f" % c["fixed_mean_net"],
              "bayes=%.4f" % c["bayes_mean_net"],
              "gap_gross=%.4f" % c["bayes_fixed_gross"]["mean_diff"])
    print("CRITERIA", res["criteria"])
    print("WROTE", args[0])


if __name__ == "__main__":
    main()
