#!/usr/bin/env python3
"""Study 18 nested recursive layers. See PREREGISTRATION_18.md (hashed before run)."""
import itertools, json
import numpy as np
from scipy import stats

R, A, H = 600, 64, 200
rng = np.random.default_rng(20270801)
noise = rng.normal(0, 0.8, (R, H, A))
perm = rng.permutation(A)
fresh = rng.normal(0, 0.5, (R, A))

colony_of = np.arange(A) // 8
body_of_colony = np.arange(8) // 4
body_of = body_of_colony[colony_of]
colony_shuf = np.empty(A, dtype=int)
colony_shuf[perm] = np.arange(A) // 8
body_shuf = body_of_colony[colony_shuf]

mu = np.where((np.arange(H) // 50) % 2 == 0, 0.6, -0.6)
target = (mu[None, :, None]
          + np.where(body_of == 0, 0.35, -0.35)[None, None, :]
          + (0.35 * np.sin(2 * np.pi * colony_of / 8))[None, None, :]
          + (0.15 * np.cos(2 * np.pi * np.arange(A) / 8))[None, None, :]).copy()
target[:, 150:170, body_of == 0] += 1.0

def incidence(groups, n_groups):
    M = np.zeros((A, n_groups))
    M[np.arange(A), groups] = 1.0
    return M / M.sum(axis=0, keepdims=True)

def run(weights, shuffled=False, flat=False, turnover=False):
    """weights: (colony, body, market) feedback weights."""
    wc, wb, wm = weights
    col = colony_shuf if shuffled else colony_of
    bod = body_shuf if shuffled else body_of
    Mc = incidence(col, 8)                       # cells -> colonies
    Mb = np.zeros((8, 2)); Mb[np.arange(8), body_of_colony] = 0.25  # colonies -> bodies
    e = np.zeros((R, A)); C = np.zeros((R, 8)); B = np.zeros((R, 2)); M = np.zeros(R)
    err = np.zeros(R); cnt = 0
    shock = np.zeros(R); scnt = 0
    rec = np.zeros(R); rcnt = 0
    for t in range(H):
        if turnover and t == 110:
            e = fresh.copy()  # cell states replaced; layer states retained
        obs = target[0, t][None, :] + noise[:, t, :]
        e = e + 0.25 * (obs - e)
        if flat:
            neigh = 0.5 * (np.roll(e, 1, axis=1) + np.roll(e, -1, axis=1))
            e = e + 0.34 * (neigh - e)
        else:
            if wc: e = e + wc * (C[:, col] - e)
            if wb: e = e + wb * (B[:, bod] - e)
            if wm: e = e + wm * (M[:, None] - e)
            # layer transitions T: slow aggregation of children
            C = C + 0.20 * (e @ Mc - C)
            B = B + 0.12 * (C @ Mb - B)
            M = M + 0.07 * (B.mean(axis=1) - M)
        ae = np.abs(e - target[0, t][None, :]).mean(axis=1)
        if t >= 20: err += ae; cnt += 1
        if 150 <= t < 170: shock += ae; scnt += 1
        if 110 <= t < 135: rec += ae; rcnt += 1
    return {"error": err / cnt, "shock_error": shock / scnt, "recovery_error": rec / rcnt}

def rescale(w):
    s = sum(w); return tuple(0.34 * x / s for x in w)

arms = {
    "full":         run((0.18, 0.10, 0.06)),
    "flat":         run((0, 0, 0), flat=True),
    "isolated":     run((0, 0, 0)),
    "shuffled":     run((0.18, 0.10, 0.06), shuffled=True),
    "no_colony":    run(rescale((0, 0.10, 0.06))),
    "no_body":      run(rescale((0.18, 0, 0.06))),
    "no_market":    run(rescale((0.18, 0.10, 0))),
    "colony_only":  run((0.34, 0, 0)),
    "body_only":    run((0, 0.34, 0)),
    "market_only":  run((0, 0, 0.34)),
    "full_turn":    run((0.18, 0.10, 0.06), turnover=True),
    "flat_turn":    run((0, 0, 0), flat=True, turnover=True),
    "shuffled_turn": run((0.18, 0.10, 0.06), shuffled=True, turnover=True),
}

def paired(a, b):
    d = np.asarray(a, float) - np.asarray(b, float)
    p = float(stats.ttest_1samp(d, 0, alternative="greater").pvalue) if np.std(d) > 0 else (0.0 if np.mean(d) > 0 else 1.0)
    se = np.std(d, ddof=1) / np.sqrt(len(d))
    return {"mean_diff": float(np.mean(d)),
            "ci95": [float(np.mean(d) - 1.96 * se), float(np.mean(d) + 1.96 * se)], "p": p}

def bh(pvals, q=0.05):
    p = np.asarray(pvals, float); order = np.argsort(p); ranked = p[order]
    thresh = q * (np.arange(1, len(p) + 1)) / len(p); passed = np.zeros(len(p), bool)
    below = ranked <= thresh
    if below.any():
        kk = np.max(np.where(below)[0]); passed[order[:kk + 1]] = True
    return passed.tolist()

E = {k: v["error"] for k, v in arms.items()}
prim = {}
legs = {"vs_flat": paired(E["flat"], E["full"]), "vs_isolated": paired(E["isolated"], E["full"])}
prim["P1_stacking"] = {**legs, "mean_diff": min(v["mean_diff"] for v in legs.values()),
                       "p": max(v["p"] for v in legs.values())}
prim["P2_locality"] = paired(E["shuffled"], E["full"])
legs = {f"no_{l}": paired(E[f"no_{l}"], E["full"]) for l in ("colony", "body", "market")}
prim["P3_ablation"] = {**legs, "mean_diff": min(v["mean_diff"] for v in legs.values()),
                       "p": max(v["p"] for v in legs.values())}
legs = {f"{l}_only": paired(E[f"{l}_only"], E["full"]) for l in ("colony", "body", "market")}
prim["P4_single_layer"] = {**legs, "mean_diff": min(v["mean_diff"] for v in legs.values()),
                           "p": max(v["p"] for v in legs.values())}
legs = {"vs_flat_turn": paired(arms["flat_turn"]["recovery_error"], arms["full_turn"]["recovery_error"]),
        "vs_shuffled_turn": paired(arms["shuffled_turn"]["recovery_error"], arms["full_turn"]["recovery_error"])}
prim["P5_turnover"] = {**legs, "mean_diff": min(v["mean_diff"] for v in legs.values()),
                       "p": max(v["p"] for v in legs.values())}
for v in prim.values():
    v["p_bonferroni"] = min(1.0, v["p"] * 5)
    v["confirmed"] = bool(v["p_bonferroni"] < 0.05 and v["mean_diff"] > 0)

summary = {k: {m: float(np.mean(v[m])) for m in v} for k, v in arms.items()}
main_arms = [k for k in arms if not k.endswith("_turn")]
sec_names, sec_p = [], []
for a, b in itertools.combinations(main_arms, 2):
    sec_names.append(f"{a} vs {b} error"); sec_p.append(paired(E[a], E[b])["p"])
for other in ("flat", "shuffled"):
    sec_names.append(f"full vs {other} shock_error")
    sec_p.append(paired(arms[other]["shock_error"], arms["full"]["shock_error"])["p"])
passed = bh(sec_p)
out = {"n": R, "cells": A, "horizon": H, "summary": summary, "primary": prim,
       "secondary": {"n": len(sec_names), "bh_pass": int(sum(passed)),
                     "passed": [n for n, p in zip(sec_names, passed) if p]}}
json.dump(out, open("results18.json", "w"), indent=1)
print(json.dumps(summary, indent=1)); print(json.dumps(prim, indent=1))
print("secondary BH", out["secondary"]["bh_pass"], "/", out["secondary"]["n"])
