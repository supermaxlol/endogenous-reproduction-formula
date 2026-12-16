#!/usr/bin/env python3
"""T1 (Study 108): memory payoff vs environmental timescale (frozen).

Question (registration: formula repo PREREGISTRATION_MEMORY_TIMESCALE.md,
committed with this script's SHA-256 BEFORE this run): is memory benefit
an inverted-U in regime duration relative to retention time?
  * too fast switching  -> remembered state is stale (harmful);
  * present fully observable -> memory redundant (benefit ~<0);
  * intermediate, hidden -> memory helps (past forecasts present);
  * switchable upkeep >= fixed memory where memory is stale.

Environment per episode (T=2000 steps, burn-in 100):
  latent regime R_t in {0,1}, switch prob 1/D per step (mean duration D);
  hidden arm: cue X_t = R_t w.p. q=0.75 else flipped;
  observable arm: X_t = R_t exactly.
  reward_t = 1[a_t == R_t] - upkeep (0.02 if memory active that step).
Policies (same R,X streams per episode, paired):
  reactive      : a_t = X_t, no upkeep.
  fixed EMA     : m_t = 0.9*m_{t-1} + 0.1*X_t (m init = first cue);
                  a_t = 1[m_t >= 0.5]; upkeep charged every step.
  switchable    : EMA as fixed, plus hysteresis gate on the disagreement
                  rate between EMA-action and cue-action over the last
                  50 steps: disable (act on cue, no upkeep) when rate
                  > 0.35; re-enable when rate < 0.20. Gate evaluated
                  every step from step 50 using available history.
Grid: D in {2,5,10,25,50,100,250,1000} x {hidden, observable};
200 episodes/cell; master seed 20261216 (per-cell integer seeds).
Metrics per cell/policy: mean net score (post burn-in), mean gross
score (reward before upkeep), memory-active fraction (switchable).
Benefit = policy net - reactive net (paired episodes); 95% CI from
episode-level differences (normal approx, SE of mean diff).

REGISTERED CRITERIA (verdict in results doc, computed exactly here):
  C1 middle benefit : hidden, D in {50,100}: fixed benefit > 0 and
                      95% CI excludes 0.
  C2 stale left tail: hidden D=2: fixed benefit <= 0.01 AND
                      benefit(2) < benefit(50).
  C3 observable redundancy: observable D in {50,100}:
                      fixed benefit <= 0.005 (point estimate).
  C4 (reported)     : hidden D=2: switchable benefit > fixed benefit.
Inverted-U verdict = C1 and C2 and C3.

Usage: memory_timescale_sweep.py <out.json>
       memory_timescale_sweep.py --self-test <out.json>
"""
import json
import math
import random
import sys

T_STEPS = 2000
BURN = 100
EPISODES = 200
Q_HIDDEN = 0.75
ALPHA = 0.1
UPKEEP = 0.02
D_GRID = [2, 5, 10, 25, 50, 100, 250, 1000]
MASTER_SEED = 20261216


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
    """Return dict policy -> (net_sum_postburn, gross_sum_postburn, active_count)."""
    T = len(R)
    out = {}
    # reactive
    net = gross = 0
    for t in range(BURN, T):
        a = X[t]
        rew = 1.0 if a == R[t] else 0.0
        net += rew; gross += rew
    out["reactive"] = (net, gross, 0)
    # fixed EMA
    m = float(X[0])
    net = gross = 0
    for t in range(T):
        m = (1 - ALPHA) * m + ALPHA * X[t]
        if t >= BURN:
            a = 1 if m >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            gross += rew; net += rew - UPKEEP
    out["fixed"] = (net, gross, T - BURN)
    # switchable EMA with hysteresis gate
    m = float(X[0])
    enabled = True
    dis = []  # disagreement indicators (EMA action vs cue action), last 50
    net = gross = active = 0
    for t in range(T):
        m = (1 - ALPHA) * m + ALPHA * X[t]
        ema_a = 1 if m >= 0.5 else 0
        dis.append(1 if ema_a != X[t] else 0)
        if t >= 50:
            window = dis[-50:]
            rate = sum(window) / len(window)
            if enabled and rate > 0.35:
                enabled = False
            elif (not enabled) and rate < 0.20:
                enabled = True
        if t >= BURN:
            if enabled:
                a = ema_a; active += 1
                rew = 1.0 if a == R[t] else 0.0
                gross += rew; net += rew - UPKEEP
            else:
                a = X[t]
                rew = 1.0 if a == R[t] else 0.0
                gross += rew; net += rew
    out["switchable"] = (net, gross, active)
    return out


def analyse():
    cells = {}
    for observable in (False, True):
        for D in D_GRID:
            seed_int = MASTER_SEED * 1000 + D * 10 + (1 if observable else 0)
            rng = random.Random(seed_int)
            per_policy = {"reactive": [], "fixed": [], "switchable": []}
            per_policy_gross = {"reactive": [], "fixed": [], "switchable": []}
            active_frac = []
            for _ in range(EPISODES):
                R, X = gen_episode(rng, D, observable)
                res = run_policies(R, X)
                n = T_STEPS - BURN
                for pol in per_policy:
                    net, gross, act = res[pol]
                    per_policy[pol].append(net / n)
                    per_policy_gross[pol].append(gross / n)
                active_frac.append(res["switchable"][2] / n)
            cell = {}
            react = per_policy["reactive"]
            for pol in ("fixed", "switchable"):
                diffs = [a - b for a, b in zip(per_policy[pol], react)]
                md = sum(diffs) / len(diffs)
                var = sum((x - md) ** 2 for x in diffs) / (len(diffs) - 1)
                se = math.sqrt(var / len(diffs))
                gdiffs = [a - b for a, b in zip(per_policy_gross[pol], per_policy_gross["reactive"])]
                cell[pol] = {
                    "net_benefit": md,
                    "net_benefit_ci95": [md - 1.96 * se, md + 1.96 * se],
                    "gross_benefit": sum(gdiffs) / len(gdiffs),
                    "mean_net_score": sum(per_policy[pol]) / len(per_policy[pol]),
                }
            cell["reactive_mean_net"] = sum(react) / len(react)
            cell["switchable_active_fraction"] = sum(active_frac) / len(active_frac)
            cells[f"{'obs' if observable else 'hid'}_D{D}"] = cell
    def ben(obs, D, pol="fixed"):
        return cells[f"{'obs' if obs else 'hid'}_D{D}"][pol]["net_benefit"]
    def ci_excl0(obs, D, pol="fixed"):
        lo, hi = cells[f"{'obs' if obs else 'hid'}_D{D}"][pol]["net_benefit_ci95"]
        return lo > 0 or hi < 0
    C1 = all(ben(False, D) > 0 and cells[f"hid_D{D}"]["fixed"]["net_benefit_ci95"][0] > 0
             for D in (50, 100))
    C2 = ben(False, 2) <= 0.01 and ben(False, 2) < ben(False, 50)
    C3 = all(ben(True, D) <= 0.005 for D in (50, 100))
    C4 = ben(False, 2, "switchable") > ben(False, 2, "fixed")
    return {
        "config": {"T": T_STEPS, "burn": BURN, "episodes": EPISODES, "q_hidden": Q_HIDDEN,
                   "alpha": ALPHA, "upkeep": UPKEEP, "D_grid": D_GRID,
                   "master_seed": MASTER_SEED},
        "cells": cells,
        "criteria": {"C1_middle_benefit": C1, "C2_stale_left_tail": C2,
                     "C3_observable_redundancy": C3, "C4_switchable_gt_fixed_D2": C4,
                     "inverted_U_verdict": bool(C1 and C2 and C3)},
    }


def self_test(out_path):
    # persistent regime, noisy cue: EMA must beat reactive after burn-in window
    R = [1] * 400
    X = [1 if (i % 4 != 3) else 0 for i in range(400)]  # 75% correct cues
    res = run_policies(R, X)
    n = 400 - BURN
    react = res["reactive"][0] / n
    fixed_gross = res["fixed"][1] / n
    assert fixed_gross > react, (react, fixed_gross)
    # regime blocks of 3 steps, exact cues: EMA (retention ~10) must lag
    # switches and score worse than reactive gross. (Period-2 alternation
    # is NOT used: a 0.1-EMA phase-locks to it at steady state.)
    R2 = [(i // 3) % 2 for i in range(400)]
    res2 = run_policies(R2, R2)
    react2 = res2["reactive"][0] / n
    fixed2 = res2["fixed"][1] / n
    assert fixed2 < react2, (react2, fixed2)
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS",
                   "persistent_reactive": react, "persistent_fixed_gross": fixed_gross,
                   "alternating_reactive": react2, "alternating_fixed_gross": fixed2}, fh)
    print("SELF-TEST PASS", react, fixed_gross, react2, fixed2)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse()
    with open(args[0], "w") as fh:
        json.dump(res, fh, indent=2)
    for k in sorted(res["cells"]):
        c = res["cells"][k]
        print(k, "react=%.4f" % c["reactive_mean_net"],
              "fixed_ben=%.4f" % c["fixed"]["net_benefit"],
              "switch_ben=%.4f" % c["switchable"]["net_benefit"],
              "sw_active=%.2f" % c["switchable_active_fraction"])
    print("CRITERIA", res["criteria"])
    print("WROTE", args[0])


if __name__ == "__main__":
    main()
