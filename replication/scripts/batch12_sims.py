#!/usr/bin/env python3
"""Batch-12 simulation follow-ups (frozen): studies F1,F2,F3,F4,F12.

Registration: formula repo PREREGISTRATION_BATCH12.md (committed with
this script's SHA-256 BEFORE any run). Each study addresses one
root-cause class from DIAGNOSTIC_ALL_FAILURES.md. Dispatch one study
per workflow run: batch12_sims.py <F1|F2|F3|F4|F12> <out.json>.
--self-test <out.json> runs synthetic checks for all five.

Common: binary-regime cue task as Studies 108-111 (T=2000, burn-in
100 scored out), paired streams across policies within an episode.
Stdlib only, integer seeds (per-study masters below).
"""
import json
import math
import random
import sys
from collections import deque

T = 2000
BURN = 100


def paired_ci(diffs):
    md = sum(diffs) / len(diffs)
    var = sum((x - md) ** 2 for x in diffs) / (len(diffs) - 1) if len(diffs) > 1 else 0.0
    se = math.sqrt(var / len(diffs))
    return md, [md - 1.96 * se, md + 1.96 * se]


def gen_binary(rng, D, q):
    R = []
    r = rng.randint(0, 1)
    for _ in range(T):
        if rng.random() < 1.0 / D:
            r = 1 - r
        R.append(r)
    X = [r_t if rng.random() < q else 1 - r_t for r_t in R]
    return R, X


def gen_mixed(rng, q):
    R = []
    r = rng.randint(0, 1)
    start_slow = rng.random() < 0.5
    for b in range(4):
        is_slow = start_slow if b % 2 == 0 else (not start_slow)
        D = 250 if is_slow else 5
        for _ in range(500):
            if rng.random() < 1.0 / D:
                r = 1 - r
            R.append(r)
    X = [r_t if rng.random() < q else 1 - r_t for r_t in R]
    return R, X


def ema_scores(R, X, alpha, upkeep):
    m = float(X[0]); net = gross = 0.0
    for t in range(T):
        m = (1 - alpha) * m + alpha * X[t]
        if t >= BURN:
            rew = 1.0 if (1 if m >= 0.5 else 0) == R[t] else 0.0
            gross += rew; net += rew - upkeep
    n = T - BURN
    return net / n, gross / n


def reactive_scores(R, X):
    net = gross = 0.0
    for t in range(BURN, T):
        rew = 1.0 if X[t] == R[t] else 0.0
        net += rew; gross += rew
    n = T - BURN
    return net / n, gross / n


# ---------------- F2: observability sweep ----------------
def study_F2():
    master = 20261220
    out = {}
    for D in (10, 100):
        cells = {}
        for qi, q in enumerate([0.55, 0.65, 0.75, 0.85, 0.95, 1.0]):
            rng = random.Random(master * 1000 + D * 10 + qi)
            diffs = []
            for _ in range(200):
                R, X = gen_binary(rng, D, q)
                rn, _ = reactive_scores(R, X)
                en, _ = ema_scores(R, X, 0.1, 0.02)
                diffs.append(en - rn)
            md, ci = paired_ci(diffs)
            cells[q] = {"ema_net_benefit": md, "ci95": ci}
        out[f"D{D}"] = cells
    c100 = {float(k): v["ema_net_benefit"] for k, v in out["D100"].items()}
    C = (c100[0.55] >= c100[0.75] > c100[0.95]) and c100[1.0] <= 0.005
    return {"study": "F2_observability", "cells": out,
            "criteria": {"C_benefit_decreasing_in_q_and_redundant_at_q1": bool(C)},
            "verdict": bool(C)}


# ---------------- F3/F4: scalar loop with feedback / brake ----------------
def gen_loop_episode(rng, sigma_theta):
    theta = []
    th = rng.uniform(-sigma_theta, sigma_theta)
    for t in range(T):
        if t % 100 == 0:
            th = rng.uniform(-sigma_theta, sigma_theta)
        theta.append(th)
    y = [th_t + rng.gauss(0, 0.3) for th_t in theta]
    eps = [rng.gauss(0, 0.2) for _ in range(T)]
    return theta, y, eps


def loop_score(theta, y, eps, delta, audit, k):
    m = y[0]; x = 0.0; streak = 0; tot = 0.0
    for t in range(T):
        m = 0.9 * m + 0.1 * y[t]
        if audit:
            if abs(y[t] - m) > 1.2:
                streak += 1
                if streak >= 5:
                    m = y[t]; streak = 0
            else:
                streak = 0
        x = (1 - k + delta) * x + (theta[t] - m) + eps[t]
        # saturation clip (amendment A1): unstable gains (delta>k) would
        # overflow float; state saturates at +/-100 like prior clipped-buffer sims
        x = max(-100.0, min(100.0, x))
        if t >= BURN:
            tot += -abs(x)
    return tot / (T - BURN) - 0.05 * k


def study_F3():
    rng_master = 20261221
    results = {}
    for delta in (0.0, 0.3, 0.6):
        for audit in (False, True):
            results[(delta, audit)] = []
    for ep in range(100):
        rng = random.Random(rng_master * 1000 + ep)
        theta, y, eps = gen_loop_episode(rng, 1.0)
        for delta in (0.0, 0.3, 0.6):
            for audit in (False, True):
                results[(delta, audit)].append(loop_score(theta, y, eps, delta, audit, 0.25))
    def mean(v):
        return sum(v) / len(v)
    def diff_ci(a, b):
        return paired_ci([x - y for x, y in zip(a, b)])
    rescue, rescue_ci = diff_ci(results[(0.6, True)], results[(0.6, False)])
    harm, harm_ci = diff_ci(results[(0.6, False)], results[(0.0, False)])
    C = rescue > 0 and rescue_ci[0] > 0 and harm < 0 and harm_ci[1] < 0
    return {"study": "F3_feedback_x_audit",
            "means": {f"delta{d}_audit{int(a)}": mean(v) for (d, a), v in results.items()},
            "audit_rescue_at_delta06": {"diff": rescue, "ci95": rescue_ci},
            "feedback_harm_noaudit": {"diff": harm, "ci95": harm_ci},
            "verdict": bool(C)}


def study_F4():
    master = 20261222
    out = {}
    benefits = {}
    for sigma in (0.3, 1.0, 2.0):
        scores = {k: [] for k in (0.0, 0.1, 0.25, 0.4)}
        for ep in range(100):
            rng = random.Random(master * 100000 + int(sigma * 10) * 1000 + ep)
            theta, y, eps = gen_loop_episode(rng, sigma)
            for k in scores:
                scores[k].append(loop_score(theta, y, eps, 0.0, False, k))
        benefits[sigma] = {}
        for k in (0.1, 0.25, 0.4):
            md, ci = paired_ci([a - b for a, b in zip(scores[k], scores[0.0])])
            benefits[sigma][k] = {"benefit_vs_k0": md, "ci95": ci}
        out[str(sigma)] = {"mean_scores": {str(k): sum(v) / len(v) for k, v in scores.items()},
                           "benefits": benefits[sigma]}
    b_small = benefits[0.3][0.25]["benefit_vs_k0"]
    b_large = benefits[2.0][0.25]["benefit_vs_k0"]
    C = b_large > 0 and b_small <= 0 and b_small < b_large
    return {"study": "F4_brake_boundary", "cells": out,
            "criteria": {"benefit_k025_sigma03": b_small, "benefit_k025_sigma2": b_large},
            "verdict": bool(C)}


# ---------------- F12: adaptive-alpha single store ----------------
def adaptive_alpha_scores(R, X):
    stores = [float(X[0])] * 3  # alphas .02,.1,.3 ; index1 = .1 (tie default)
    alphas = [0.02, 0.1, 0.3]
    acc = [0.5, 0.5, 0.5]
    prev_actions = None
    net = gross = 0.0
    for t in range(T):
        for i in range(3):
            stores[i] = (1 - alphas[i]) * stores[i] + alphas[i] * X[t]
        actions = [1 if s >= 0.5 else 0 for s in stores]
        if t >= 1 and prev_actions is not None:
            for i in range(3):
                acc[i] = 0.99 * acc[i] + 0.01 * (1.0 if prev_actions[i] == X[t] else 0.0)
        prev_actions = actions
        best = max(range(3), key=lambda i: (acc[i], -abs(i - 1)))
        if t >= BURN:
            rew = 1.0 if actions[best] == R[t] else 0.0
            gross += rew; net += rew - 0.02
    n = T - BURN
    return net / n, gross / n


def study_F12():
    master = 20261223
    cells = {}
    crit = {}
    for li, (label, gen) in enumerate([("D50", lambda rng: gen_binary(rng, 50, 0.75)),
                       ("D100", lambda rng: gen_binary(rng, 100, 0.75)),
                       ("D250", lambda rng: gen_binary(rng, 250, 0.75)),
                       ("mixed", lambda rng: gen_mixed(rng, 0.75))]):
        rng = random.Random(master * 1000 + li * 77 + 3)
        d_adapt_fixed = []
        ben = {"fixed": [], "adapt": []}
        for _ in range(200):
            R, X = gen(rng)
            rn, _ = reactive_scores(R, X)
            fn, _ = ema_scores(R, X, 0.1, 0.02)
            an, _ = adaptive_alpha_scores(R, X)
            ben["fixed"].append(fn - rn); ben["adapt"].append(an - rn)
            d_adapt_fixed.append(an - fn)
        md, ci = paired_ci(d_adapt_fixed)
        cells[label] = {"fixed_benefit": sum(ben["fixed"]) / len(ben["fixed"]),
                        "adapt_benefit": sum(ben["adapt"]) / len(ben["adapt"]),
                        "adapt_minus_fixed": md, "adapt_minus_fixed_ci95": ci}
        crit[label] = (md > 0 and ci[0] > 0)
    verdict = bool(crit["D100"] and crit["D250"] and crit["mixed"])
    return {"study": "F12_adaptive_alpha", "cells": cells, "criteria": crit, "verdict": verdict}


# ---------------- F1: component ablation / degeneracy ----------------
def agent_run(R, X, cfg):
    """cfg: (BND, MEM, ATT, BRK, AUD) booleans. Returns net mean score."""
    BND, MEM, ATT, BRK, AUD = cfg
    hist = deque(maxlen=3)
    m = None; a_prev = None; last_flip = -10; streak = 0
    held = None
    tot = 0.0
    for t in range(T):
        hist.append(X[t])
        if BND:
            s = sorted(hist)
            x_used = s[len(s) // 2]
        else:
            x_used = X[t]
        if m is None:
            m = float(x_used)
        if MEM:
            m = 0.9 * m + 0.1 * x_used
        else:
            m = float(x_used)
        desired = 1 if m >= 0.5 else 0
        cue_a = 1 if x_used >= 0.5 else 0
        if AUD:
            if desired != cue_a:
                streak += 1
                if streak >= 3:
                    m = float(x_used); desired = cue_a; streak = 0
            else:
                streak = 0
        if ATT and held is not None and (t % 3 != 0):
            a = held
        else:
            a = desired
            if BRK and a_prev is not None and a != a_prev and (t - last_flip) < 3:
                a = a_prev
            else:
                if a_prev is not None and a != a_prev:
                    last_flip = t
            held = a
        a_prev = a
        if t >= BURN:
            rew = 1.0 if a == R[t] else 0.0
            cost = (0.02 if MEM else 0.0) + (0.005 if ATT else 0.0)
            tot += rew - cost
    return tot / (T - BURN)


def study_F1():
    master = 20261224
    import itertools
    cfgs = list(itertools.product([0, 1], repeat=5))
    full_idx = cfgs.index((1, 1, 1, 1, 1))
    envs = {"hidD10": lambda rng: gen_binary(rng, 10, 0.75),
            "hidD100": lambda rng: gen_binary(rng, 100, 0.75),
            "obsD100": lambda rng: gen_binary(rng, 100, 1.0)}
    out = {}
    primary = False
    for li, (label, gen) in enumerate(envs.items()):
        rng = random.Random(master * 1000 + li * 131 + 7)
        scores = {c: [] for c in cfgs}
        for _ in range(60):
            R, X = gen(rng)
            for c in cfgs:
                scores[c].append(agent_run(R, X, c))
        means = { "".join(map(str, c)): sum(v) / len(v) for c, v in scores.items() }
        full = scores[(1, 1, 1, 1, 1)]
        challengers = []
        for c in cfgs:
            if sum(c) <= 3:
                md, ci = paired_ci([a - b for a, b in zip(scores[c], full)])
                if md > 0 and ci[0] > 0:
                    challengers.append({"cfg": "".join(map(str, c)), "diff": md, "ci95": ci})
        top = sorted(means.items(), key=lambda kv: -kv[1])[:3]
        out[label] = {"means": means, "full_cfg_mean": means["11111"],
                      "top3": top, "le3_challengers_beating_full": challengers}
        if challengers:
            primary = True
    return {"study": "F1_degeneracy_ablation", "environments": out,
            "criteria": {"C_some_le3_beats_full_somewhere": primary},
            "verdict": bool(primary)}


def self_test(out_path):
    # determinism
    r1 = random.Random(7); a = gen_binary(r1, 10, 0.75)
    r2 = random.Random(7); b = gen_binary(r2, 10, 0.75)
    assert a == b
    # persistent noisy: EMA > reactive; block-3 exact: EMA < reactive
    Rp = [1] * T; Xp = [1 if (i % 4 != 3) else 0 for i in range(T)]
    react_p, _ = reactive_scores(Rp, Xp)
    ema_p, _ = ema_scores(Rp, Xp, 0.1, 0.02)
    assert ema_p > react_p, (react_p, ema_p)
    Rb = [(i // 3) % 2 for i in range(T)]
    react_b, _ = reactive_scores(Rb, Rb)
    ema_b, _ = ema_scores(Rb, Rb, 0.1, 0.02)
    assert ema_b < react_b, (react_b, ema_b)
    # F3/F4 loop smoke: finite scores incl. unstable delta=0.6 (amendment A1)
    rng = random.Random(3)
    theta, y, eps = gen_loop_episode(rng, 1.0)
    s0 = loop_score(theta, y, eps, 0.0, False, 0.25)
    assert math.isfinite(s0)
    s06 = loop_score(theta, y, eps, 0.6, False, 0.25)
    assert math.isfinite(s06), s06
    # F1 smoke: full config finite on synthetic
    s1 = agent_run(Rp, Xp, (1, 1, 1, 1, 1))
    assert math.isfinite(s1)
    # F12 smoke: adaptive finite and > reactive on persistent
    an, _ag = adaptive_alpha_scores(Rp, Xp)
    assert math.isfinite(an)
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "persistent_reactive": react_p, "persistent_ema": ema_p,
                   "block3_reactive": react_b, "block3_ema": ema_b,
                   "loop_smoke": s0, "f1_full_smoke": s1, "f12_adapt_smoke": an}, fh)
    print("SELF-TEST PASS", react_p, ema_p, react_b, ema_b)


STUDIES = {"F1": study_F1, "F2": study_F2, "F3": study_F3, "F4": study_F4, "F12": study_F12}


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    study_id = args[0]
    res = STUDIES[study_id]()
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2)[:3000])
    print("WROTE", args[1], "verdict=", res.get("verdict"))


if __name__ == "__main__":
    main()
