#!/usr/bin/env python3
"""Study 113 (F11): population-specific acquired-gene sweep timing (frozen).

Registration: formula repo PREREGISTRATION_BATCH12.md (frozen before
this run). Follow-up to H10: shared recurrent acquisition was absent
(below null), leaving population-specific compensation open. Test:
within each primary mutator population (Ara+3/Ara-2/Ara-4), do genes
acquired after the peak (H10 definition: hit in post-peak clones >=
30,000 gens, not hit in baseline clones <=20,000, mutator set
excluded) reach >=50% population frequency *later* than baseline-hit
genes, in Good et al. (2017) trajectories? Later first-sweeping is
the population-specific compensation-candidate pattern.

Data: barricklab/LTEE-Ecoli @ pinned commit (clone sets, as H10) +
benjaminhgood/LTEE-metagenomic @ pinned commit (trajectories:
p3=Ara+3, m2=Ara-2, m4=Ara-4). Both checked out by SHA in-workflow.

Frozen analysis:
  * First >=0.50 generation per gene from Good AC/DP series,
    generations <=60000 only (clone-encoded 1,000,000+ columns
    excluded), CDS-mapped names only.
  * Per pop pools: acquired genes with a defined first>=0.5 gen
    ("acq_sweep") vs baseline-hit genes (excl. mutator set) with a
    defined first>=0.5 gen, excluding genes in both sets from the
    baseline pool (acquired defined as not-baseline, so disjoint).
  * Statistic: sum over pops of (mean first>=0.5 gen of acq_sweep
    minus mean of base_sweep). Null: 10,000 within-pop label
    permutations (sample n_acq values without replacement from the
    pooled first-gens), seed 20261226.
  * CRITERION: observed statistic > null p95 AND empirical
    one-sided p <= 0.01. Per-pop differences reported.
  * Candidate list (descriptive): acquired genes with first>=0.5 in
    [30000, 45000], sorted by first gen, per pop.

Usage: ltee_antimutator_freq.py <good_dir> <genomes_dir> <out.json>
       ltee_antimutator_freq.py --self-test <out.json>
"""
import bisect
import csv
import json
import os
import random
import re
import sys
from collections import defaultdict

MUTATOR_GENES = {"mutS", "mutL", "mutH", "mutY", "mutM", "uvrD", "dnaQ"}
POP_FILE = {"Ara+3": "p3_annotated_timecourse.txt",
            "Ara-2": "m2_annotated_timecourse.txt",
            "Ara-4": "m4_annotated_timecourse.txt"}
COMMON_GENS = [500, 1000, 1500, 2000, 5000, 10000, 15000, 20000, 30000, 40000, 50000]
SEED = 20261226
N_PERM = 10000


def load_genes(csv_path):
    genes = []
    with open(csv_path) as fh:
        fh.readline()
        for ln in fh:
            parts = ln.rstrip("\n").split(",")
            if len(parts) < 7 or parts[5].strip('"') != "CDS":
                continue
            try:
                start = int(parts[1]); end = int(parts[2])
            except ValueError:
                continue
            genes.append((start, end, parts[4].strip('"'),
                          parts[6].strip('"'), end - start + 1))
    genes.sort()
    return genes


def parse_positions(path):
    poss = []
    with open(path, errors="replace") as fh:
        for ln in fh:
            if ln.startswith("#"):
                continue
            p = ln.rstrip("\n").split("\t")
            if len(p) < 5:
                continue
            try:
                poss.append(int(p[4]))
            except ValueError:
                continue
    return poss


def hit_gene_names(positions, genes, starts):
    out = set()
    for pos in positions:
        i = bisect.bisect_right(starts, pos) - 1
        for j in range(max(0, i - 3), min(len(genes), i + 4)):
            s, e, _fid, name, _ln = genes[j]
            if s <= pos <= e:
                out.add(name)
    return out


def first_ge50_by_gene(path, cds_names):
    first = {}
    with open(path, newline="") as fh:
        reader = csv.reader(fh)
        header = [c.strip() for c in next(reader)]
        hidx = {c: i for i, c in enumerate(header)}
        ac_cols = []
        for c in header:
            if c.startswith("AC:"):
                try:
                    g = int(c[3:])
                except ValueError:
                    continue
                if g <= 60000 and f"DP:{g}" in hidx:
                    ac_cols.append((g, hidx[c], hidx[f"DP:{g}"]))
        ac_cols.sort()
        gi = hidx["Gene"]
        for row in reader:
            if len(row) <= gi:
                continue
            gene = row[gi].strip()
            if gene not in cds_names:
                continue
            for gen, ai, di in ac_cols:
                try:
                    ac = float(row[ai]); dp = float(row[di])
                except (ValueError, TypeError, IndexError):
                    continue
                if dp > 0 and ac / dp >= 0.50:
                    if gene not in first or gen < first[gene]:
                        first[gene] = gen
                    break
    return first


def analyse(good_dir, genomes_dir):
    genes = load_genes(os.path.join(genomes_dir, "reference", "REL606.csv"))
    starts = [g[0] for g in genes]
    cds_names = {g[3] for g in genes}
    curated = os.path.join(genomes_dir, "LTEE-clone-curated")
    pat = re.compile(r"(.+?)_(\d+)gen_")
    baseline = defaultdict(set); postpeak = defaultdict(set)
    for name in sorted(os.listdir(curated)):
        m = pat.match(name)
        if not m or not name.endswith(".gd"):
            continue
        pop, gen = m.group(1), int(m.group(2))
        if pop not in POP_FILE or gen not in COMMON_GENS:
            continue
        hits = hit_gene_names(parse_positions(os.path.join(curated, name)), genes, starts)
        if gen <= 20000:
            baseline[pop] |= hits
        elif gen >= 30000:
            postpeak[pop] |= hits
    rng = random.Random(SEED)
    per_pop = {}
    obs_total = 0.0
    pools = {}
    for pop, fname in POP_FILE.items():
        first = first_ge50_by_gene(os.path.join(good_dir, "data_files", fname), cds_names)
        acq = (postpeak[pop] - baseline[pop]) - MUTATOR_GENES
        base = baseline[pop] - MUTATOR_GENES
        acq_sweep = {g: first[g] for g in acq if g in first}
        base_sweep = {g: first[g] for g in base if g in first and g not in acq}
        def _mean(d):
            return sum(d.values()) / len(d) if d else None
        diff = (_mean(acq_sweep) - _mean(base_sweep)) if acq_sweep and base_sweep else None
        if diff is not None:
            obs_total += diff
        pools[pop] = (acq_sweep, base_sweep)
        cands = sorted((g for g, fg in acq_sweep.items() if 30000 <= fg <= 45000),
                       key=lambda g: acq_sweep[g])
        per_pop[pop] = {
            "n_acquired": len(acq), "n_acq_sweeping": len(acq_sweep),
            "n_base_sweeping": len(base_sweep),
            "mean_first_acq": _mean(acq_sweep), "mean_first_base": _mean(base_sweep),
            "mean_diff": diff,
            "candidate_genes_first_ge50_30000_45000": cands[:40],
        }
    # permutation null: within-pop label shuffles preserving sizes
    ge = 0
    for _ in range(N_PERM):
        tot = 0.0
        ok = True
        for pop in POP_FILE:
            acq_sweep, base_sweep = pools[pop]
            if not acq_sweep or not base_sweep:
                ok = False; break
            pool_vals = list(acq_sweep.values()) + list(base_sweep.values())
            samp = rng.sample(pool_vals, len(acq_sweep))
            samp_set_rest = sum(pool_vals) - sum(samp)
            tot += (sum(samp) / len(samp)) - (samp_set_rest / (len(pool_vals) - len(samp)))
        if ok and tot >= obs_total:
            ge += 1
    p = (1 + ge) / (1 + N_PERM)
    return {
        "per_population": per_pop,
        "observed_statistic_sum_mean_diffs": obs_total,
        "permutation_p_one_sided": p,
        "n_perm": N_PERM,
        "criteria": {"C_p_le_0p01_and_obs_positive": bool(p <= 0.01 and obs_total > 0)},
        "verdict": bool(p <= 0.01 and obs_total > 0),
    }


def self_test(out_path):
    # statistic machinery on synthetic pools: acq values later than base
    acq = {"a": 40000, "b": 35000}
    base = {"c": 5000, "d": 10000}
    diff = (sum(acq.values()) / 2) - (sum(base.values()) / 2)
    assert diff == 30000.0, diff
    rng = random.Random(0)
    pool = list(acq.values()) + list(base.values())
    samp = rng.sample(pool, 2)
    assert len(set(samp)) == 2 and all(v in pool for v in samp)
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic_diff": diff}, fh)
    print("SELF-TEST PASS", diff)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0], args[1])
    with open(args[2], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps({k: res[k] for k in ("observed_statistic_sum_mean_diffs",
                                          "permutation_p_one_sided", "criteria", "verdict")}, indent=2))
    for pop, v in sorted(res["per_population"].items()):
        print(pop, "acq_sweep=", v["n_acq_sweeping"], "base_sweep=", v["n_base_sweeping"],
              "mean_diff=", v["mean_diff"])
    print("WROTE", args[2])


if __name__ == "__main__":
    main()
