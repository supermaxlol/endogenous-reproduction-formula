#!/usr/bin/env python3
"""Study 112 (F10): citrate potentiation by permutation test (frozen).

Registration: formula repo PREREGISTRATION_BATCH12.md (frozen before
this run). Follow-up to H2: H2's BIC comparison was inconclusive
(mixed +1.2/-5.7/+10.5) because 17 mutant events cannot carry a
3-parameter step model past penalisation. This study implements the
mean-generation Monte Carlo logic (as in Blount et al.'s own tests)
independently, from the same pinned Table 1 counts H2 used
(imported from ltee_citrate_potentiation.py: TABLE, TOTALS).

Frozen analysis:
  * Per experiment e: screened pool = generation of each replicate
    (expanded by reps per generation); mutant generations = expanded
    by mutant counts. Statistic per experiment: sum of mutant
    generations. Combined statistic: sum over experiments.
  * Null: per experiment, draw k_e generations without replacement
    from that experiment's screened pool; combined null sum likewise.
    200,000 draws, seed 20261225. p = (1 + #{null >= obs}) / (1 + N)
    for the combined statistic and per experiment (same draws).
  * CRITERION: combined p <= 0.01 (one-sided, later mutant
    generations than screened pool predicts = potentiation).
    Per-experiment p reported descriptively.

Usage: ltee_citrate_permutation.py <out.json>
       ltee_citrate_permutation.py --self-test <out.json>
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ltee_citrate_potentiation as h2

N_DRAWS = 200000
SEED = 20261225


def pools_and_mutants(table):
    pools = {"exp1": [], "exp2": [], "exp3": []}
    mutants = {"exp1": [], "exp2": [], "exp3": []}
    for row in table:
        gen = row[0]
        for ei, key in enumerate(("exp1", "exp2", "exp3"), start=1):
            cell = row[ei]
            if cell is None:
                continue
            reps, muts = cell
            pools[key].extend([gen] * reps)
            mutants[key].extend([gen] * muts)
    return pools, mutants


def permutation_test(pools, mutants, n_draws, seed):
    rng = random.Random(seed)
    obs = {k: sum(v) for k, v in mutants.items()}
    obs_total = sum(obs.values())
    ge_total = {k: 0 for k in mutants}
    ge_combined = 0
    keys = sorted(mutants)
    for _ in range(n_draws):
        tot = 0
        for k in keys:
            s = sum(rng.sample(pools[k], len(mutants[k])))
            tot += s
            if s >= obs[k]:
                ge_total[k] += 1
        if tot >= obs_total:
            ge_combined += 1
    return {
        "observed_sum_by_exp": obs,
        "observed_sum_combined": obs_total,
        "n_mutants_by_exp": {k: len(mutants[k]) for k in keys},
        "p_by_exp": {k: (1 + ge_total[k]) / (1 + n_draws) for k in keys},
        "p_combined": (1 + ge_combined) / (1 + n_draws),
        "n_draws": n_draws,
    }


def analyse():
    pools, mutants = pools_and_mutants(h2.TABLE)
    # cross-check against H2 totals (frozen pin)
    for k, (reps, muts) in h2.TOTALS.items():
        assert len(pools[k]) == reps and len(mutants[k]) == muts, (k, len(pools[k]), len(mutants[k]))
    res = permutation_test(pools, mutants, N_DRAWS, SEED)
    res["criteria"] = {"C_combined_p_le_0p01": bool(res["p_combined"] <= 0.01)}
    res["verdict"] = bool(res["p_combined"] <= 0.01)
    return res


def self_test(out_path):
    # synthetic: pool 90x gen0 + 10x gen100; both mutants at gen100
    # P(null sum >= 200) = C(10,2)/C(100,2) ~= 0.009 < 0.05
    pools = {"exp1": [0] * 90 + [100] * 10}
    mutants = {"exp1": [100, 100]}
    res = permutation_test(pools, mutants, 2000, 1)
    assert res["p_combined"] < 0.05, res
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic_p": res["p_combined"]}, fh)
    print("SELF-TEST PASS", res["p_combined"])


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
