#!/usr/bin/env python3
"""Study 107 H2: citrate potentiation model comparison (frozen).

Data: Blount, Borland & Lenski (2008) PNAS 105:7899-7906, Table 1
(PMC2430337), transcribed in-line below and cross-checked against the
paper's totals (Exp1 72 replicates/4 mutants; Exp2 340/5; Exp3 2800/8).
Frozen analysis (registration doc in formula repo, committed with this
script's SHA-256 BEFORE this script was run on the real table):

  * Exp1 (72 replay populations, binary Cit+ evolved yes/no per replicate):
    constant-probability binomial model vs step model
    (p_pre for ancestor generation < G*, p_post for >= G*),
    breakpoint G* scanned over observed generations; BIC comparison
    (step: 3 params incl. breakpoint; constant: 1). Fisher exact
    (one-sided, enrichment after breakpoint) at the scan-selected
    breakpoint AND at the paper-highlighted 20,000-generation split;
    scan selection is reported, not hidden.
  * Exp2/Exp3 (mutant counts per replicate-exposure): Poisson rate
    models, constant rate vs step at the same scanned breakpoint
    (rates per experiment free), BIC comparison. Supportive only:
    exposure units differ by design (plates/cultures vs replay pops).
  * Combined: sum of per-experiment log-likelihoods (separate rates),
    shared breakpoint scan; BIC with shared breakpoint counted once.

Usage: ltee_citrate_potentiation.py <out.json>
       ltee_citrate_potentiation.py --self-test <out.json>
"""
import json
import math
import sys

# generation, (reps, mutants) per experiment; None = not assayed
TABLE = [
    (0,     (6, 0),    (10, 0),  (200, 0)),
    (5000,  None,      None,     (200, 0)),
    (10000, (6, 0),    (30, 0),  (200, 0)),
    (15000, None,      None,     (200, 0)),
    (20000, (6, 0),    (30, 0),  (200, 2)),
    (25000, (6, 0),    (30, 0),  (200, 0)),
    (27000, None,      None,     (200, 2)),
    (27500, (6, 0),    (30, 0),  None),
    (28000, None,      None,     (200, 0)),
    (29000, (6, 0),    (30, 0),  (200, 0)),
    (30000, (6, 0),    (30, 0),  (200, 0)),
    (30500, (6, 1),    (30, 0),  None),
    (31000, (6, 0),    (30, 0),  (200, 1)),
    (31500, (6, 1),    (30, 0),  (200, 1)),
    (32000, (6, 0),    (30, 4),  (200, 2)),
    (32500, (6, 2),    (30, 1),  (200, 0)),
]
EXP_IDX = {"exp1": 1, "exp2": 2, "exp3": 3}
TOTALS = {"exp1": (72, 4), "exp2": (340, 5), "exp3": (2800, 8)}


def binom_loglik(k, n, p):
    if n == 0:
        return 0.0
    p = min(max(p, 1e-300), 1 - 1e-16)
    return k * math.log(p) + (n - k) * math.log(1 - p)


def binom_fit(rows):
    """rows: list of (gen, reps, mutants). Returns (loglik, p_hat)."""
    n = sum(r for _, r, _ in rows)
    k = sum(m for _, _, m in rows)
    p = k / n if n else 0.0
    return binom_loglik(k, n, p), p


def pois_loglik(k, exposure, lam):
    mu = lam * exposure
    if mu <= 0:
        return 0.0 if k == 0 else -1e300
    return k * math.log(mu) - mu - math.lgamma(k + 1)


def pois_fit(rows):
    n = sum(r for _, r, _ in rows)
    k = sum(m for _, _, m in rows)
    lam = k / n if n else 0.0
    return sum(pois_loglik(m, r, lam) for _, r, m in rows), lam


def fisher_ge(a_post_k, a_post_n, b_pre_k, b_pre_n):
    """One-sided Fisher enrichment p: mutants concentrated post-breakpoint."""
    N = a_post_n + b_pre_n
    K = a_post_k + b_pre_k
    n_post = a_post_n
    def hyper_tail(k_obs):
        tot = 0.0
        for k in range(k_obs, min(K, n_post) + 1):
            tot += math.comb(K, k) * math.comb(N - K, n_post - k) / math.comb(N, n_post)
        return tot
    return hyper_tail(a_post_k)


def analyse_exp(exp, rows):
    gens = sorted({g for g, _, _ in rows})
    if exp == "exp1":
        ll_const, p_const = binom_fit(rows)
        fit_fn = lambda sub: binom_fit(sub)
        k_const = 1
    else:
        ll_const, p_const = pois_fit(rows)
        fit_fn = lambda sub: pois_fit(sub)
        k_const = 1
    best = None
    for gstar in gens:
        pre = [r for r in rows if r[0] < gstar]
        post = [r for r in rows if r[0] >= gstar]
        if not pre or not post:
            continue
        ll_pre, p_pre = fit_fn(pre)
        ll_post, p_post = fit_fn(post)
        ll_step = ll_pre + ll_post
        if best is None or ll_step > best["loglik"]:
            best = {"breakpoint_gen": gstar, "loglik": ll_step,
                    "p_pre": p_pre, "p_post": p_post,
                    "n_pre": sum(r for _, r, _ in pre), "k_pre": sum(m for _, _, m in pre),
                    "n_post": sum(r for _, r, _ in post), "k_post": sum(m for _, _, m in post)}
    N = sum(r for _, r, _ in rows)
    bic_const = k_const * math.log(N) - 2 * ll_const
    bic_step = (k_const + 2) * math.log(N) - 2 * best["loglik"] if best else float("nan")
    # Fisher at paper-highlighted 20000 and at best breakpoint (exp1 binary only)
    fish = {}
    if exp == "exp1":
        for label, gstar in (("at_20000", 20000), ("at_best", best["breakpoint_gen"] if best else None)):
            if gstar is None:
                continue
            pre = [r for r in rows if r[0] < gstar]
            post = [r for r in rows if r[0] >= gstar]
            fish[label] = fisher_ge(sum(m for _, _, m in post), sum(r for _, r, _ in post),
                                    sum(m for _, _, m in pre), sum(r for _, r, _ in pre))
    return {"n_replicates": N, "k_mutants": sum(m for _, _, m in rows),
            "constant": {"loglik": ll_const, "rate": p_const, "bic": bic_const},
            "step_best": best, "bic_step": bic_step,
            "bic_step_minus_const": (bic_step - bic_const) if best else None,
            "fisher": fish}


def analyse():
    out = {"experiments": {}}
    for exp, idx in EXP_IDX.items():
        rows = [(g,)+tuple(t[idx-1]) for g, *t in [(r[0], r[1], r[2], r[3]) for r in TABLE] if t[idx-1] is not None]
        # rebuild rows cleanly:
        rows = []
        for r in TABLE:
            cell = r[idx]
            if cell is not None:
                rows.append((r[0], cell[0], cell[1]))
        tot = (sum(r for _, r, _ in rows), sum(m for _, _, m in rows))
        assert tot == TOTALS[exp], (exp, tot, TOTALS[exp])
        out["experiments"][exp] = analyse_exp(exp, rows)
    # combined: shared breakpoint scan, per-experiment rates free
    gens = sorted({r[0] for r in TABLE})
    best = None
    ll_const_total = sum(out["experiments"][e]["constant"]["loglik"] for e in EXP_IDX)
    for gstar in gens:
        ll = 0.0; ok = True
        for exp, idx in EXP_IDX.items():
            rows = [(r[0], r[idx][0], r[idx][1]) for r in TABLE if r[idx] is not None]
            for sub in ([x for x in rows if x[0] < gstar], [x for x in rows if x[0] >= gstar]):
                if not sub:
                    ok = False; break
                if exp == "exp1":
                    ll += binom_fit(sub)[0]
                else:
                    ll += pois_fit(sub)[0]
            if not ok:
                break
        if ok and (best is None or ll > best[1]):
            best = (gstar, ll)
    Ntot = sum(TOTALS[e][0] for e in EXP_IDX)
    out["combined"] = {
        "constant_loglik": ll_const_total,
        "best_shared_breakpoint": best[0] if best else None,
        "step_loglik": best[1] if best else None,
        "bic_constant": 3 * math.log(Ntot) - 2 * ll_const_total,
        "bic_step": 7 * math.log(Ntot) - 2 * best[1] if best else None,
        "bic_step_minus_const": (7 * math.log(Ntot) - 2 * best[1]) - (3 * math.log(Ntot) - 2 * ll_const_total) if best else None,
        "note": "step params: breakpoint(1) + pre/post rates per experiment (6) = 7; constant: 1 rate per experiment (3). BIC at total-replicate N is a heuristic across mixed units; per-experiment BICs are primary.",
    }
    return out


def self_test(out_path):
    rows = [(g, 10, 0) for g in range(0, 30000, 5000)] + [(g, 10, 3) for g in range(30000, 35000, 5000)]
    r = analyse_exp("exp1", rows)
    assert abs(r["step_best"]["breakpoint_gen"] - 30000) < 1
    assert r["bic_step_minus_const"] < 0
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic": r}, fh, indent=2)
    print("SELF-TEST PASS", r["step_best"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse()
    with open(args[0], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2))
    print("WROTE", args[0])


if __name__ == "__main__":
    main()
