#!/usr/bin/env python3
"""T2 / Study 107 H10: antimutator compensation candidates (frozen, descriptive).

Background (H6-H8): in Ara+3, Ara-2 and Ara-4 the first-hit mutator
allele remains fixed in sampled clones / at population frequency while
the mutation-accumulation slope declines after its E2 peak
(within-lineage compensation signature). This study asks whether
post-peak clones show recurrent *second-site* gene hits beyond a
length-weighted null. Candidate generation only: no confirmatory
claim about any specific locus is registered.

Data: barricklab/LTEE-Ecoli @ pinned commit (workflow checks out by
SHA); LTEE-clone-curated/*.gd mutation positions vs REL606 CDS
annotation (gene hit = CDS overlap, as H3/H4/H7).

Frozen analysis (registration amendment in formula repo, committed
with this script's SHA-256 BEFORE this run):
  * Common timepoints only (equal effort): 500..50000 as in H6.
    Baseline window = gens <= 20000; post-peak window = gens >= 30000.
  * Per population: acquired set = (genes hit in post-peak clones)
    minus (genes hit in baseline clones) minus the H4 mutator gene
    set {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ} (second-site only).
  * PRIMARY populations: Ara+3, Ara-2, Ara-4 (fixed driver alleles
    with declining slopes, H7/H8). Statistic S_acq = sum_g C(k_g,2)
    over the 3 acquired sets. Null: 10,000 length-weighted samples
    without replacement from the CDS-name universe (mutator set
    excluded), preserving per-population acquired counts
    (Efraimidis-Spirakis, seed 20261217). Criterion: "excess
    recurrent acquisition" supported iff obs S > null p95;
    empirical p = P(null >= obs) reported either way.
  * SECONDARY (no verdict): same statistic/null (2,000 perms) on
    late-all sets (post-peak genes minus mutator set, baseline hits
    retained). Top recurrent acquired genes (k=3, then k=2 count)
    listed.
  * Ara+6, Ara-1, Ara-3 (turnover / late-onset comparators):
    per-population acquired/late counts reported descriptively only.

Usage: ltee_antimutator_candidates.py <genomes_dir> <out.json>
       ltee_antimutator_candidates.py --self-test <out.json>
"""
import bisect
import json
import os
import re
import sys
from collections import Counter, defaultdict

MUTATOR_GENES = {"mutS", "mutL", "mutH", "mutY", "mutM", "uvrD", "dnaQ"}
PRIMARY_POPS = ["Ara+3", "Ara-2", "Ara-4"]
COMPARATOR_POPS = ["Ara+6", "Ara-1", "Ara-3"]
COMMON_GENS = [500, 1000, 1500, 2000, 5000, 10000, 15000, 20000, 30000, 40000, 50000]
BASELINE_GENS = {g for g in COMMON_GENS if g <= 20000}
POSTPEAK_GENS = {g for g in COMMON_GENS if g >= 30000}
SEED = 20261217


def load_genes(csv_path):
    """CDS entries (start, end, fid, name, length), sorted by start (as H3/H4)."""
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


def s_stat(sets):
    k = Counter()
    for s in sets:
        for g in s:
            k[g] += 1
    return sum(v * (v - 1) // 2 for v in k.values()), k


def null_distribution(counts_per_pop, lengths, n_rep, seed):
    """Efraimidis-Spirakis weighted sampling without replacement (as H3/H9)."""
    import numpy as np
    rng = np.random.default_rng(seed)
    weights = np.array(lengths, dtype=np.float64)
    W = len(weights)
    out = []
    for _ in range(n_rep):
        counts = np.zeros(W, dtype=np.int64)
        for n_p in counts_per_pop:
            if n_p <= 0:
                continue
            keys = rng.random(W) ** (1.0 / weights)
            idx = np.argpartition(keys, -n_p)[-n_p:]
            counts[idx] += 1
        out.append(int((counts * (counts - 1) // 2).sum()))
    return out


def summarise(label, sets_by_pop, lengths, n_rep, seed):
    pops = sorted(sets_by_pop)
    obs, k = s_stat([sets_by_pop[p] for p in pops])
    null = null_distribution([len(sets_by_pop[p]) for p in pops], lengths, n_rep, seed)
    null_sorted = sorted(null)
    p95 = null_sorted[min(len(null_sorted) - 1, int(0.95 * len(null_sorted)))]
    return {
        "label": label,
        "populations": pops,
        "per_population_counts": {p: len(sets_by_pop[p]) for p in pops},
        "observed_S": obs,
        "null_mean": sum(null) / len(null),
        "null_p95": p95,
        "empirical_p_ge_obs": sum(1 for x in null if x >= obs) / len(null),
        "observed_gt_null_p95": obs > p95,
        "genes_in_all_primary_pops": sorted(g for g, v in k.items() if v == len(pops)),
        "n_genes_in_ge2_pops": sum(1 for v in k.values() if v >= 2),
    }


def analyse(genomes_dir):
    genes = load_genes(os.path.join(genomes_dir, "reference", "REL606.csv"))
    starts = [g[0] for g in genes]
    # universe: distinct CDS names minus mutator set; length = max CDS length for the name
    len_by_name = {}
    for _s, _e, _f, name, ln in genes:
        len_by_name[name] = max(ln, len_by_name.get(name, 0))
    universe = sorted(n for n in len_by_name if n not in MUTATOR_GENES)
    lengths = [len_by_name[n] for n in universe]
    curated = os.path.join(genomes_dir, "LTEE-clone-curated")
    pat = re.compile(r"(.+?)_(\d+)gen_")
    baseline = defaultdict(set); postpeak = defaultdict(set)
    n_clones = defaultdict(Counter)
    for name in sorted(os.listdir(curated)):
        m = pat.match(name)
        if not m or not name.endswith(".gd"):
            continue
        pop, gen = m.group(1), int(m.group(2))
        if pop.startswith("Anc") or gen not in COMMON_GENS:
            continue
        hits = hit_gene_names(parse_positions(os.path.join(curated, name)), genes, starts)
        if gen in BASELINE_GENS:
            baseline[pop] |= hits; n_clones[pop]["baseline"] += 1
        elif gen in POSTPEAK_GENS:
            postpeak[pop] |= hits; n_clones[pop]["postpeak"] += 1
    acq, late = {}, {}
    per_pop = {}
    for pop in PRIMARY_POPS + COMPARATOR_POPS:
        acq[pop] = (postpeak[pop] - baseline[pop]) - MUTATOR_GENES
        late[pop] = postpeak[pop] - MUTATOR_GENES
        per_pop[pop] = {
            "n_baseline_clones": n_clones[pop]["baseline"],
            "n_postpeak_clones": n_clones[pop]["postpeak"],
            "n_baseline_genes": len(baseline[pop]),
            "n_acquired_genes": len(acq[pop]),
            "n_late_genes_excl_mutator_set": len(late[pop]),
        }
    return {
        "n_universe_genes": len(universe),
        "per_population": per_pop,
        "primary_acquired": summarise(
            "acquired", {p: acq[p] for p in PRIMARY_POPS}, lengths, 10000, SEED),
        "secondary_lateall": summarise(
            "lateall", {p: late[p] for p in PRIMARY_POPS}, lengths, 2000, SEED + 1),
    }


def self_test(out_path):
    sets = [{"a", "b"}, {"a", "c"}, {"a", "d"}]
    obs, k = s_stat(sets)
    assert obs == 3 and k["a"] == 3, (obs, k)  # C(3,2)=3 from gene a alone
    import random as _random
    rng = _random.Random(0)
    lengths = [100.0, 200.0, 300.0, 400.0]
    keys = [rng.random() ** (1.0 / w) for w in lengths]
    top2 = sorted(range(4), key=lambda i: keys[i])[-2:]
    assert len(set(top2)) == 2
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic_S": obs}, fh)
    print("SELF-TEST PASS", obs)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    for key in ("primary_acquired", "secondary_lateall"):
        r = res[key]
        print(key, "obs=", r["observed_S"], "null_mean=", round(r["null_mean"], 1),
              "p95=", r["null_p95"], "p=", r["empirical_p_ge_obs"],
              "gt_p95=", r["observed_gt_null_p95"])
        print("  counts=", r["per_population_counts"], "all-pops genes=", r["genes_in_all_primary_pops"][:20])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
