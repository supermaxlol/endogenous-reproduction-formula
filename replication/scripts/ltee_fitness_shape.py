#!/usr/bin/env python3
"""Study 107 H1: fitness-trajectory shape (power law vs saturation).

Data: Wiser, Ribeck & Lenski (2013) Concatenated.LTEE.data.all.csv
(Dryad 0hc2m, file 21092; committed copy data/ltee_fitness_2013.csv,
SHA-256 recorded in evidence by the workflow). Fitness column is the
deposited relative fitness vs ancestor per competition replicate.

Frozen analysis (registration amendment in formula repo, committed
with this script's SHA-256 BEFORE this script was run):
  * Aggregate to per-population mean fitness at each generation
    (rows with Fitness present; Complete/Mutator flags not filtered
    except grand-mean uses Complete=Yes populations only, equally
    weighted per population-generation).
  * Fit window: generations <= 20,000. Validation: generations > 20,000.
  * Models (fit on fit-window population-generation means):
      power:  w(t) = 1 + a * t^b        (a>=0 by LS given b; b grid)
      exp:    w(t) = A + B * exp(-t/tau) (linear in A,B given tau; tau grid)
      linear: w(t) = 1 + a * t
  * Primary: grand-mean out-of-sample RMSE (validation generations),
    power vs exp. Secondary: per-population win count, in-sample BIC.
  * No parameter is tuned on validation generations.

Usage: ltee_fitness_shape.py <csv> <out.json>
       ltee_fitness_shape.py --self-test <out.json>
"""
import csv
import json
import math
import sys
from collections import defaultdict

FIT_MAX = 20000


def load_means(path):
    pop_gen = defaultdict(list)
    complete = {}
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            complete[r["Population"]] = r["Complete"]
            if not r["Fitness"]:
                continue
            try:
                gen = int(float(r["Generation"]))
                w = float(r["Fitness"])
            except ValueError:
                continue
            pop_gen[(r["Population"], gen)].append(w)
    pops = {}
    for (pop, gen), ws in pop_gen.items():
        pops.setdefault(pop, []).append((gen, sum(ws) / len(ws)))
    for pop in pops:
        pops[pop].sort()
    # grand mean over Complete=Yes populations, per generation (equal pop weights)
    gens = sorted({g for pop, pts in pops.items() if complete.get(pop) == "Yes" for g, _ in pts})
    grand = []
    for g in gens:
        vals = [dict(pts)[g] for pop, pts in pops.items()
                if complete.get(pop) == "Yes" and g in dict(pts)]
        if vals:
            grand.append((g, sum(vals) / len(vals)))
    return pops, grand, complete


def fit_power(pts):
    best = None
    for bi in range(1, 301):
        b = bi * 0.01
        num = sum((w - 1.0) * (t ** b) for t, w in pts if t > 0)
        den = sum((t ** b) ** 2 for t, w in pts if t > 0)
        a = num / den if den else 0.0
        if a < 0:
            a = 0.0
        sse = sum((w - (1.0 + a * (t ** b))) ** 2 for t, w in pts)
        if best is None or sse < best[0]:
            best = (sse, a, b)
    sse, a, b = best
    return {"sse_fit": sse, "a": a, "b": b, "k": 2,
            "predict": lambda t, a=a, b=b: 1.0 + a * (t ** b)}


def fit_exp(pts):
    best = None
    taus = [100 * (1.05 ** i) for i in range(160)]  # up to ~2.9e5
    for tau in taus:
        xs = [math.exp(-t / tau) for t, _ in pts]
        n = len(pts)
        mx = sum(xs) / n; my = sum(w for _, w in pts) / n
        num = sum((x - mx) * (w - my) for x, (_, w) in zip(xs, pts))
        den = sum((x - mx) ** 2 for x in xs)
        B = num / den if den else 0.0
        A = my - B * mx
        sse = sum((w - (A + B * x)) ** 2 for x, (_, w) in zip(xs, pts))
        if best is None or sse < best[0]:
            best = (sse, A, B, tau)
    sse, A, B, tau = best
    return {"sse_fit": sse, "A": A, "B": B, "tau": tau, "k": 3,
            "predict": lambda t, A=A, B=B, tau=tau: A + B * math.exp(-t / tau)}


def fit_linear(pts):
    num = sum((w - 1.0) * t for t, w in pts if t > 0)
    den = sum(t * t for t, w in pts if t > 0)
    a = num / den if den else 0.0
    sse = sum((w - (1.0 + a * t)) ** 2 for t, w in pts)
    return {"sse_fit": sse, "a": a, "k": 1,
            "predict": lambda t, a=a: 1.0 + a * t}


def rmse(model, pts):
    if not pts:
        return None
    return math.sqrt(sum((w - model["predict"](t)) ** 2 for t, w in pts) / len(pts))


def bic(model, n):
    sse = max(model["sse_fit"], 1e-300)
    return n * math.log(sse / n) + model["k"] * math.log(n)


def evaluate(pts):
    fit_pts = [(t, w) for t, w in pts if t <= FIT_MAX]
    val_pts = [(t, w) for t, w in pts if t > FIT_MAX]
    out = {"n_fit_points": len(fit_pts), "n_val_points": len(val_pts)}
    models = {"power": fit_power(fit_pts), "exp": fit_exp(fit_pts),
              "linear": fit_linear(fit_pts)}
    for name, m in models.items():
        info = {k: v for k, v in m.items() if k != "predict"}
        info["bic_fit"] = bic(m, len(fit_pts))
        info["rmse_val"] = rmse(m, val_pts)
        out[name] = info
    out["winner_val_rmse"] = min(
        (k for k in models if out[k]["rmse_val"] is not None),
        key=lambda k: out[k]["rmse_val"], default=None)
    return out


def analyse(path):
    pops, grand, complete = load_means(path)
    per_pop = {}
    for pop in sorted(pops):
        if any(t > FIT_MAX for t, _ in pops[pop]):
            per_pop[pop] = evaluate(pops[pop])
    grand_res = evaluate(grand)
    wins = {}
    for pop, r in per_pop.items():
        wins[r["winner_val_rmse"]] = wins.get(r["winner_val_rmse"], 0) + 1
    return {"per_population": per_pop, "grand_mean": grand_res,
            "per_population_winner_counts": wins,
            "complete_populations": sorted(p for p, c in complete.items() if c == "Yes"),
            "primary_criterion": "grand-mean validation RMSE: power < exp"}


def self_test(out_path):
    pts = [(t, 1.0 + 0.002 * (t ** 0.5)) for t in range(0, 50001, 5000)]
    r = evaluate(pts)
    assert r["winner_val_rmse"] == "power", r
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic": r}, fh, indent=2)
    print("SELF-TEST PASS", r["winner_val_rmse"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2)[:8000])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
