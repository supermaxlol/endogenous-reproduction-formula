#!/usr/bin/env python3
"""Study 109 (T6): two-timescale vs single-timescale memory (frozen).

Registration: formula repo PREREGISTRATION_MEMORY_TWORATE.md (committed
with this script's SHA-256 BEFORE this run). Extends Study 108: same
environment family, adds a dual-rate memory policy.

Environment per episode (T=2000 steps, burn-in 100 scored out):
  latent regime R_t in {0,1}, switch prob 1/D per step;
  hidden arm: cue X_t = R_t w.p. q=0.75 else flipped;
  observable arm: X_t = R_t exactly.
  reward_t = 1[a_t == R_t] - upkeep while memory active.
Policies (identical paired streams per episode):
  reactive  : a_t = X_t, no upkeep.
  single EMA: m_t = 0.9*m_{t-1} + 0.1*X_t; a_t = 1[m_t>=0.5];
              upkeep 0.02/step. (Identical to Study 108 fixed arm.)
  dual EMA  : m_fast (alpha=0.3), m_slow (alpha=0.02), both init at
              first cue; combined m = 0.5*m_fast + 0.5*m_slow;
              a_t = 1[m>=0.5]; upkeep 0.04/step (0.02 per store).
Grid: D in {2,5,10,25,50,100,250,1000} x {hidden, observable};
200 episodes/cell; master seed 20261217 (per-cell integer seeds,
same scheme as Study 108). Benefit = policy net - reactive net
(paired); dual-vs-single differences likewise paired with 95% CI
(normal approx on episode-level differences).

REGISTERED CRITERIA (computed exactly here):
  C1: hidden D in {50,100}: dual net benefit > single net benefit
      and paired 95% CI of (dual-single) excludes 0 (above).
  C2: hidden: dual benefit(D=2) < dual benefit(D=50) (stale tail).
  C3: observable D in {50,100}: dual net benefit <= 0.005 (point est).
VERDICT = C1 and C2 and C3. All cells/policies reported regardless.

Usage: memory_tworate_sweep.py <out.json>
       memory_tworate_sweep.py --self-test <out.json>
"""
import json
import math
import random
import sys

T_STEPS = 2000
BURN = 100
EPISODES = 200
Q_HIDDEN = 0.75
UPKEEP_SINGLE = 0.02
UPKEEP_DUAL = 0.04
ALPHA_SINGLE = 0.1
ALPHA_FAST = 0.3
ALPHA_SLOW = 0.02
D_GRID = [2, 5, 10, 25, 50, 100, 250, 1000]
MASTER_SEED = 20261217


def gen_episode(rng, D, observable):
    R = []
    r = rng.randint(0, 1)
    p_switch = 1.0 / D
    for _ in range(T_STEPS):
        if rng.random() < p_switch:
            r = 1 - r
        R.append(r)
    X = []
    for r_t in R:
        if observable:
            X.append(r_t)
        else:
            X.append(r_t if rng.random() < Q_HIDDEN else 1 - r_t)
    return R, X


def run_policies(R, X):
    """Return dict policy -> (net_sum, gross_sum) post burn-in."""
    T = len(R)
    out = {}
    net = gross = 0
    for t in range(BURN, T):
        rew = 1.0 if X[t] == R[t] else 0.0
        net += rew; gross += rew
    out["reactive"] = (net, gross)
    # single EMA
    m = float(X[0]); net = gross = 0
    for t in range(T):
        m = (1 - ALPHA_SINGLE) * m + ALPHA_SINGLE * X[t]
        if t >= BURN:
            a = 1 if m >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            gross += rew; net += rew - UPKEEP_SINGLE
    out["single"] = (net, gross)
    # dual EMA
    mf = float(X[0]); ms = float(X[0]); net = gross = 0
    for t in range(T):
        mf = (1 - ALPHA_FAST) * mf + ALPHA_FAST * X[t]
        ms = (1 - ALPHA_SLOW) * ms + ALPHA_SLOW * X[t]
        if t >= BURN:
            a = 1 if 0.5 * mf + 0.5 * ms >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            gross += rew; net += rew - UPKEEP_DUAL
    out["dual"] = (net, gross)
    return out


def _paired_ci(diffs):
    md = sum(diffs) / len(diffs)
    var = sum((x - md) ** 2 for x in diffs) / (len(diffs) - 1)
    se = math.sqrt(var / len(diffs))
    return md, [md - 1.96 * se, md + 1.96 * se]


def analyse():
    cells = {}
    for observable in (False, True):
        for D in D_GRID:
            seed_int = MASTER_SEED * 1000 + D * 10 + (1 if observable else 0)
            rng = random.Random(seed_int)
            scores = {"reactive": [], "single": [], "dual": []}
            gross = {"reactive": [], "single": [], "dual": []}
            for _ in range(EPISODES):
                R, X = gen_episode(rng, D, observable)
                res = run_policies(R, X)
                n = T_STEPS - BURN
                for pol in scores:
                    scores[pol].append(res[pol][0] / n)
                    gross[pol].append(res[pol][1] / n)
            cell = {"reactive_mean_net": sum(scores["reactive"]) / EPISODES}
            for pol in ("single", "dual"):
                diffs = [a - b for a, b in zip(scores[pol], scores["reactive"])]
                md, ci = _paired_ci(diffs)
                gdiffs = [a - b for a, b in zip(gross[pol], gross["reactive"])]
                cell[pol] = {"net_benefit": md, "net_benefit_ci95": ci,
                             "gross_benefit": sum(gdiffs) / len(gdiffs)}
            dd = [a - b for a, b in zip(scores["dual"], scores["single"])]
            md, ci = _paired_ci(dd)
            cell["dual_minus_single_net"] = md
            cell["dual_minus_single_ci95"] = ci
            cells[f"{'obs' if observable else 'hid'}_D{D}"] = cell
    def ben(obs, D, pol):
        return cells[f"{'obs' if obs else 'hid'}_D{D}"][pol]["net_benefit"]
    C1 = all(cells[f"hid_D{D}"]["dual_minus_single_net"] > 0 and
             cells[f"hid_D{D}"]["dual_minus_single_ci95"][0] > 0 for D in (50, 100))
    C2 = ben(False, 2, "dual") < ben(False, 50, "dual")
    C3 = all(ben(True, D, "dual") <= 0.005 for D in (50, 100))
    return {
        "config": {"T": T_STEPS, "burn": BURN, "episodes": EPISODES, "q_hidden": Q_HIDDEN,
                   "alpha_single": ALPHA_SINGLE, "alpha_fast": ALPHA_FAST,
                   "alpha_slow": ALPHA_SLOW, "upkeep_single": UPKEEP_SINGLE,
                   "upkeep_dual": UPKEEP_DUAL, "D_grid": D_GRID, "master_seed": MASTER_SEED},
        "cells": cells,
        "criteria": {"C1_dual_gt_single_D50_D100": bool(C1), "C2_stale_tail": bool(C2),
                     "C3_observable_redundancy": bool(C3),
                     "verdict_C1_and_C2_and_C3": bool(C1 and C2 and C3)},
    }


def self_test(out_path):
    # persistent regime, 75%-correct cues: dual gross must beat reactive
    R = [1] * 400
    X = [1 if (i % 4 != 3) else 0 for i in range(400)]
    res = run_policies(R, X)
    n = 400 - BURN
    react = res["reactive"][0] / n
    dual_gross = res["dual"][1] / n
    assert dual_gross > react, (react, dual_gross)
    # block-2 regimes, exact cues: dual (fast store lags a 2-step block;
    # slow store ~constant) must score below reactive gross
    R2 = [(i // 2) % 2 for i in range(400)]
    res2 = run_policies(R2, R2)
    react2 = res2["reactive"][0] / n
    dual2 = res2["dual"][1] / n
    assert dual2 < react2, (react2, dual2)
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "persistent_reactive": react,
                   "persistent_dual_gross": dual_gross,
                   "block2_reactive": react2, "block2_dual_gross": dual2}, fh)
    print("SELF-TEST PASS", react, dual_gross, react2, dual2)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse()
    with open(args[0], "w") as fh:
        json.dump(res, fh, indent=2)
    for k in sorted(res["cells"], key=lambda s: (s.split("_")[0], int(s.split("_D")[1]))):
        c = res["cells"][k]
        print(k, "react=%.4f" % c["reactive_mean_net"],
              "single=%.4f" % c["single"]["net_benefit"],
              "dual=%.4f" % c["dual"]["net_benefit"],
              "dual-single=%.4f" % c["dual_minus_single_net"])
    print("CRITERIA", res["criteria"])
    print("WROTE", args[0])


if __name__ == "__main__":
    main()
