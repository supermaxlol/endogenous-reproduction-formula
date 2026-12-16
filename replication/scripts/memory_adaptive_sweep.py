#!/usr/bin/env python3
"""Study 110 (T7): adaptive-weight dual memory (frozen).

Registration: formula repo PREREGISTRATION_MEMORY_ADAPTIVE.md
(committed with this script's SHA-256 BEFORE this run). Follows
Study 109 (fixed equal-weight dual EMA lost to single EMA at
D>=25, gross and net). Hypothesis: weighting the fast/slow stores by
each store's recent cue-prediction accuracy puts weight on the slow
store exactly when regimes persist (slow store predicts noisy cues
better) and on the fast store when regimes switch fast.

Environment: identical to Studies 108/109 (T=2000, burn-in 100;
binary regime switch prob 1/D, D in {2,5,10,25,50,100,250,1000};
hidden cue accuracy 0.75; observable exact; reward = match - upkeep).
Policies (identical paired streams):
  reactive     : a_t = X_t, no upkeep.
  single       : EMA alpha=0.1, upkeep 0.02 (Study 108/109 arm).
  fixeddual    : fast alpha=0.3 + slow alpha=0.02, weights 0.5/0.5,
                 upkeep 0.04 (Study 109 arm, reference).
  adaptdual    : fast/slow stores as fixeddual; per-store accuracy
                 EMAs a_i (init 0.5; each step t>=1:
                 a_i <- 0.99*a_i + 0.01*1[store_i action at t-1 == X_t]);
                 w_slow = sigmoid((a_slow-a_fast)/0.02) recomputed
                 each step before acting; combined
                 m = (1-w_slow)*m_fast + w_slow*m_slow,
                 a_t = 1[m>=0.5]; upkeep 0.04/step.
200 episodes/cell; master seed 20261218 (per-cell integer seeds as
Studies 108/109). Benefits paired vs reactive; adaptdual-single and
adaptdual-fixeddual paired differences with 95% CI.

REGISTERED CRITERIA (computed exactly here):
  C1: hidden D in {100,250}: adaptdual net benefit > single net
      benefit AND paired 95% CI of (adaptdual-single) excludes 0 above.
  C2: hidden: adaptdual benefit(D=2) < adaptdual benefit(D=100).
  C3: observable D in {100,250}: adaptdual net benefit <= 0.005.
VERDICT = C1 and C2 and C3. All cells reported regardless.
Adaptdual-vs-fixeddual comparisons are descriptive (no criterion).

Usage: memory_adaptive_sweep.py <out.json>
       memory_adaptive_sweep.py --self-test <out.json>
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
ACC_DECAY = 0.99
TEMP = 0.02
D_GRID = [2, 5, 10, 25, 50, 100, 250, 1000]
MASTER_SEED = 20261218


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


def run_adaptive(R, X):
    """Adaptive dual only. Returns (net_sum, gross_sum, w_slow_series_tail_mean)."""
    T = len(R)
    mf = float(X[0]); ms = float(X[0])
    af = aslow = 0.5
    prev_f = prev_s = None
    net = gross = 0
    w_tail = []
    for t in range(T):
        mf = (1 - ALPHA_FAST) * mf + ALPHA_FAST * X[t]
        ms = (1 - ALPHA_SLOW) * ms + ALPHA_SLOW * X[t]
        fa = 1 if mf >= 0.5 else 0
        sa = 1 if ms >= 0.5 else 0
        if t >= 1 and prev_f is not None:
            af = ACC_DECAY * af + (1 - ACC_DECAY) * (1.0 if prev_f == X[t] else 0.0)
            aslow = ACC_DECAY * aslow + (1 - ACC_DECAY) * (1.0 if prev_s == X[t] else 0.0)
        prev_f, prev_s = fa, sa
        w_slow = 1.0 / (1.0 + math.exp(-max(-35.0, min(35.0, (aslow - af) / TEMP))))
        if t >= BURN:
            m = (1 - w_slow) * mf + w_slow * ms
            a = 1 if m >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            gross += rew; net += rew - UPKEEP_DUAL
            w_tail.append(w_slow)
    return net, gross, (sum(w_tail) / len(w_tail) if w_tail else None)


def run_policies(R, X):
    T = len(R)
    out = {}
    net = gross = 0
    for t in range(BURN, T):
        rew = 1.0 if X[t] == R[t] else 0.0
        net += rew; gross += rew
    out["reactive"] = (net, gross)
    m = float(X[0]); net = gross = 0
    for t in range(T):
        m = (1 - ALPHA_SINGLE) * m + ALPHA_SINGLE * X[t]
        if t >= BURN:
            a = 1 if m >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            gross += rew; net += rew - UPKEEP_SINGLE
    out["single"] = (net, gross)
    mf = float(X[0]); ms = float(X[0]); net = gross = 0
    for t in range(T):
        mf = (1 - ALPHA_FAST) * mf + ALPHA_FAST * X[t]
        ms = (1 - ALPHA_SLOW) * ms + ALPHA_SLOW * X[t]
        if t >= BURN:
            a = 1 if 0.5 * mf + 0.5 * ms >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            gross += rew; net += rew - UPKEEP_DUAL
    out["fixeddual"] = (net, gross)
    net, gross, w_tail = run_adaptive(R, X)
    out["adaptdual"] = (net, gross)
    out["_w_slow_tail"] = w_tail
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
            scores = {"reactive": [], "single": [], "fixeddual": [], "adaptdual": []}
            gross = {"reactive": [], "single": [], "fixeddual": [], "adaptdual": []}
            wtails = []
            for _ in range(EPISODES):
                R, X = gen_episode(rng, D, observable)
                res = run_policies(R, X)
                n = T_STEPS - BURN
                for pol in scores:
                    scores[pol].append(res[pol][0] / n)
                    gross[pol].append(res[pol][1] / n)
                wtails.append(res["_w_slow_tail"])
            cell = {"reactive_mean_net": sum(scores["reactive"]) / EPISODES,
                    "mean_w_slow_tail": sum(wtails) / len(wtails)}
            for pol in ("single", "fixeddual", "adaptdual"):
                diffs = [a - b for a, b in zip(scores[pol], scores["reactive"])]
                md, ci = _paired_ci(diffs)
                gdiffs = [a - b for a, b in zip(gross[pol], gross["reactive"])]
                cell[pol] = {"net_benefit": md, "net_benefit_ci95": ci,
                             "gross_benefit": sum(gdiffs) / len(gdiffs)}
            for other in ("single", "fixeddual"):
                dd = [a - b for a, b in zip(scores["adaptdual"], scores[other])]
                md, ci = _paired_ci(dd)
                cell[f"adapt_minus_{other}_net"] = md
                cell[f"adapt_minus_{other}_ci95"] = ci
            cells[f"{'obs' if observable else 'hid'}_D{D}"] = cell
    def ben(obs, D, pol="adaptdual"):
        return cells[f"{'obs' if obs else 'hid'}_D{D}"][pol]["net_benefit"]
    C1 = all(cells[f"hid_D{D}"]["adapt_minus_single_net"] > 0 and
             cells[f"hid_D{D}"]["adapt_minus_single_ci95"][0] > 0 for D in (100, 250))
    C2 = ben(False, 2) < ben(False, 100)
    C3 = all(ben(True, D) <= 0.005 for D in (100, 250))
    return {
        "config": {"T": T_STEPS, "burn": BURN, "episodes": EPISODES, "q_hidden": Q_HIDDEN,
                   "alpha_single": ALPHA_SINGLE, "alpha_fast": ALPHA_FAST,
                   "alpha_slow": ALPHA_SLOW, "acc_decay": ACC_DECAY, "temp": TEMP,
                   "upkeep_single": UPKEEP_SINGLE, "upkeep_dual": UPKEEP_DUAL,
                   "D_grid": D_GRID, "master_seed": MASTER_SEED},
        "cells": cells,
        "criteria": {"C1_adapt_gt_single_D100_D250": bool(C1), "C2_stale_tail": bool(C2),
                     "C3_observable_redundancy": bool(C3),
                     "verdict_C1_and_C2_and_C3": bool(C1 and C2 and C3)},
    }


def self_test(out_path):
    # (a) persistent regime, bursty noisy cues (period-8 pattern with
    #     double-zero bursts the fast store's action follows but the
    #     slow store's does not): slow store predicts next cue better
    #     -> w_slow tail > 0.5; adaptive gross > reactive.
    R = [1] * 400
    _pat = [1, 1, 0, 1, 0, 0, 1, 1]
    X = [_pat[i % 8] for i in range(400)]
    res = run_policies(R, X)
    n = 400 - BURN
    react = res["reactive"][0] / n
    adapt_gross = res["adaptdual"][1] / n
    assert adapt_gross > react, (react, adapt_gross)
    assert res["_w_slow_tail"] > 0.5, res["_w_slow_tail"]
    # (b) block-2 exact regimes: fast store tracks better -> w_slow tail < 0.5
    R2 = [(i // 2) % 2 for i in range(400)]
    res2 = run_policies(R2, R2)
    assert res2["_w_slow_tail"] < 0.5, res2["_w_slow_tail"]
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "persistent_reactive": react,
                   "persistent_adapt_gross": adapt_gross,
                   "persistent_w_slow_tail": res["_w_slow_tail"],
                   "block2_w_slow_tail": res2["_w_slow_tail"]}, fh)
    print("SELF-TEST PASS", react, adapt_gross, res["_w_slow_tail"], res2["_w_slow_tail"])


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
              "adapt=%.4f" % c["adaptdual"]["net_benefit"],
              "a-s=%.4f" % c["adapt_minus_single_net"],
              "w_slow=%.2f" % c["mean_w_slow_tail"])
    print("CRITERIA", res["criteria"])
    print("WROTE", args[0])


if __name__ == "__main__":
    main()
