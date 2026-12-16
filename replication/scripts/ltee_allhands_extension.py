#!/usr/bin/env python3
"""Study 107 H5: AllHands 40-60k extension test (frozen).

Question: do trajectory models fit on generations <=20,000 (Wiser
2013 ancestor-relative fitness, per-population fits as in H1)
predict the 40,000 -> 50,000/60,000 growth ratios measured in the
Lenski et al. (2016) AllHands common-competitor assays?

AllHands estimator (authors' Dryad R script, All.Hands.Revised.
Submission.txt): rows with any zero/missing count dropped;
Gen.R = log2((R3*2e9)/(R0*2e3)), Gen.W likewise; fitness vs the
40,000-generation common competitor clone (REL10948 lineage):
Arabinose=Positive rows: Fitness = Gen.W/Gen.R (evolved=White.Pop);
Negative: Fitness = Gen.R/Gen.W (evolved=Red.Pop).
Aggregate: median fitness per (population, generation) over rows.

PRIMARY (frozen): per population, observed growth ratio
  R_obs(t) = median_rel40(pop,t) / median_rel40(pop,40000), t=50k,60k
vs model-predicted ratio pred(t)/pred(40000) from per-population
fits on 2013 generations <=20,000 (power / exp / linear as in H1).
Primary metric: RMSE over the 9x2=18 population-time ratio points;
criterion: power RMSE < exp RMSE.
SECONDARY: chained absolute fitness What = rel40 * W_C40 with
W_C40 = 2013 Ara-5 mean fitness at 40,000 generations; RMSE of
absolute predictions at 40/50/60k. Sanity: Ara-5 at 40,000 vs its
Ara+ derivative competitor should be ~1.

Usage: ltee_allhands_extension.py <2013csv> <allhands_csv> <out.json>
       ltee_allhands_extension.py --self-test <out.json>
"""
import csv
import json
import math
import sys
from collections import defaultdict

FIT_MAX = 20000


def fit_power(pts):
    best = None
    for bi in range(1, 301):
        b = bi * 0.01
        num = sum((w - 1.0) * (t ** b) for t, w in pts if t > 0)
        den = sum((t ** b) ** 2 for t, w in pts if t > 0)
        a = max(num / den, 0.0) if den else 0.0
        sse = sum((w - (1.0 + a * (t ** b))) ** 2 for t, w in pts)
        if best is None or sse < best[0]:
            best = (sse, a, b)
    sse, a, b = best
    return {"a": a, "b": b, "predict": lambda t, a=a, b=b: 1.0 + a * (t ** b)}


def fit_exp(pts):
    best = None
    for i in range(160):
        tau = 100 * (1.05 ** i)
        xs = [math.exp(-t / tau) for t, _ in pts]
        n = len(pts)
        mx = sum(xs) / n; my = sum(w for _, w in pts) / n
        den = sum((x - mx) ** 2 for x in xs)
        B = sum((x - mx) * (w - my) for x, (_, w) in zip(xs, pts)) / den if den else 0.0
        A = my - B * mx
        sse = sum((w - (A + B * x)) ** 2 for x, (_, w) in zip(xs, pts))
        if best is None or sse < best[0]:
            best = (sse, A, B, tau)
    sse, A, B, tau = best
    return {"A": A, "B": B, "tau": tau,
            "predict": lambda t, A=A, B=B, tau=tau: A + B * math.exp(-t / tau)}


def fit_linear(pts):
    num = sum((w - 1.0) * t for t, w in pts if t > 0)
    den = sum(t * t for t, w in pts if t > 0)
    a = num / den if den else 0.0
    return {"a": a, "predict": lambda t, a=a: 1.0 + a * t}


def pop_means_2013(path):
    pop_gen = defaultdict(list)
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            if not r["Fitness"]:
                continue
            try:
                gen = int(float(r["Generation"])); w = float(r["Fitness"])
            except ValueError:
                continue
            pop_gen[(r["Population"], gen)].append(w)
    pops = defaultdict(list)
    for (pop, gen), ws in pop_gen.items():
        pops[pop].append((gen, sum(ws) / len(ws)))
    for pop in pops:
        pops[pop].sort()
    return prefs(pops)


def prefs(pops):
    return pops


def allhands_medians(path):
    """Authors' estimator; returns {(pop,gen): median fitness} and row counts."""
    vals = defaultdict(list)
    n_drop = 0
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            try:
                R0 = float(r["R.0"]); W0 = float(r["W.0"])
                R3 = float(r["R.3"]); W3 = float(r["W.3"])
            except (ValueError, TypeError):
                n_drop += 1; continue
            if min(R0, W0, R3, W3) <= 0:
                n_drop += 1; continue
            genR = math.log2((R3 * 2e9) / (R0 * 2e3))
            genW = math.log2((W3 * 2e9) / (W0 * 2e3))
            if genR == 0 or genW == 0:
                n_drop += 1; continue
            if r["Arabinose"] == "Positive":
                fit = genW / genR; pop = r["White.Pop"]
            else:
                fit = genR / genW; pop = r["Red.Pop"]
            vals[(pop, int(float(r["Generation"])))].append(fit)
    med = {}
    for k, vs in vals.items():
        s = sorted(vs)
        med[k] = s[len(s) // 2] if len(s) % 2 else 0.5 * (s[len(s) // 2 - 1] + s[len(s) // 2])
    return med, {"n_rows_used": sum(len(v) for v in vals.values()), "n_dropped": n_drop,
                 "n_pop_gen_cells": len(med)}


def analyse(path2013, pathAH):
    pops = pop_means_2013(path2013)
    med, diag = allhands_medians(pathAH)
    # W_C40: 2013 Ara-5 mean fitness at 40000
    ara5_40 = dict(pops.get("Ara - 5", [])).get(40000)
    per_pop = {}
    sq = {"power": [], "exp": [], "linear": []}
    sq_abs = {"power": [], "exp": [], "linear": []}
    for pop in sorted({p for p, _ in med}):
        pts = [(t, w) for t, w in pops.get(pop, []) if t <= FIT_MAX]
        if len(pts) < 3 or (pop, 40000) not in med:
            continue
        models = {"power": fit_power(pts), "exp": fit_exp(pts), "linear": fit_linear(pts)}
        entry = {"models": {k: {kk: vv for kk, vv in m.items() if kk != "predict"}
                            for k, m in models.items()},
                 "ratios": {}}
        for name, m in models.items():
            pred40 = m["predict"](40000)
            entry["ratios"][name] = {}
            for t in (40000, 50000, 60000):
                if (pop, t) not in med:
                    continue
                obs_ratio = med[(pop, t)] / med[(pop, 40000)]
                pred_ratio = m["predict"](t) / pred40 if pred40 else None
                entry["ratios"][name][str(t)] = {"obs_ratio": obs_ratio,
                                                  "pred_ratio": pred_ratio}
                if t > 40000 and pred_ratio is not None:
                    sq[name].append((obs_ratio - pred_ratio) ** 2)
                if ara5_40:
                    obs_abs = med[(pop, t)] * ara5_40
                    sq_abs[name].append((obs_abs - m["predict"](t)) ** 2)
        per_pop[pop] = entry
    def rmse(v):
        return math.sqrt(sum(v) / len(v)) if v else None
    return {
        "diagnostics": diag,
        "W_C40_from_2013_Ara-5_at_40000": ara5_40,
        "sanity_Ara-5_vs_competitor_at_40000_median_rel40": med.get(("Ara - 5", 40000)),
        "primary_ratio_RMSE": {k: rmse(v) for k, v in sq.items()},
        "secondary_chained_absolute_RMSE": {k: rmse(v) for k, v in sq_abs.items()},
        "primary_power_lt_exp": (rmse(sq["power"]) is not None and rmse(sq["exp"]) is not None
                                 and rmse(sq["power"]) < rmse(sq["exp"])),
        "per_population": per_pop,
    }


def self_test(out_path):
    pts = [(t, 1.0 + 0.002 * (t ** 0.5)) for t in range(0, 60001, 5000)]
    fit_pts = [(t, w) for t, w in pts if t <= FIT_MAX]
    m = fit_power(fit_pts)
    err = abs(m["predict"](60000) / m["predict"](40000) - pts[-1][1] / dict(pts)[40000])
    assert err < 0.02, err
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic_ratio_err": err}, fh)
    print("SELF-TEST PASS", err)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0], args[1])
    with open(args[2], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps({k: res[k] for k in ("diagnostics", "W_C40_from_2013_Ara-5_at_40000",
                                          "sanity_Ara-5_vs_competitor_at_40000_median_rel40",
                                          "primary_ratio_RMSE", "secondary_chained_absolute_RMSE",
                                          "primary_power_lt_exp")}, indent=2))
    print("WROTE", args[2])


if __name__ == "__main__":
    main()
