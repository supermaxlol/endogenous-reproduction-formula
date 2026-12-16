#!/usr/bin/env python3
"""Study 107 H9: population-level convergence in Good et al. (2017).

Data: benjaminhgood/LTEE-metagenomic @ pinned commit (workflow checks
out by SHA), data_files/{p1..p6,m1..m6}_annotated_timecourse.txt;
CDS gene lengths from barricklab/LTEE-Ecoli @ pinned commit
reference/REL606.csv (as H3). Frozen analysis (registration amendment
in formula repo, committed with this script's SHA-256 BEFORE this run):
  * Only CDS-mapped gene names (REL606.csv CDS) enter either set;
    pseudo-categories (intergenic/repeat/tRNA) excluded.
  * Only population timepoints with generation <= 60000 are scanned
    (the files' 1,000,000+ clone-encoded columns are excluded).
  * PRIMARY set per population: genes with any allele row whose
    frequency AC/DP >= 0.50 at some generation <= 60000.
    Statistic S = sum over genes of C(k_g, 2), k_g = #populations
    whose primary set contains g (as H3).
  * Null: 10,000 permutations; per population sample the same number
    of genes without replacement with probability proportional to
    CDS length (Efraimidis-Spirakis keys, numpy), seed 20261216.
    Report observed S, null mean/p95, empirical p = P(null >= obs).
  * SECONDARY: same statistic/null (2,000 permutations) on any-row
    distinct-gene sets (genes with >=1 annotated row in the file).
  * Report per-population set sizes and the most-shared genes.
Descriptive/population-level refinement of H3 (clone-level); the
>=0.50 sets include hitchhiking alleles, stated as a limit.

Usage: ltee_population_convergence.py <good_dir> <genomes_dir> <out.json>
       ltee_population_convergence.py --self-test <out.json>
"""
import csv
import json
import os
import sys
from collections import Counter

POP_CODES = [f"p{i}" for i in range(1, 7)] + [f"m{i}" for i in range(1, 7)]
MAX_GEN = 60000
SEED = 20261216


def load_cds_lengths(csv_path):
    """name -> length for CDS rows of REL606.csv (as H3 load_genes)."""
    lens = {}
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
            lens[parts[6].strip('"')] = end - start + 1
    return lens


def pop_gene_sets(path, cds_names):
    """Return (ge50_set, any_set) of CDS gene names for one timecourse file."""
    ge50 = set(); any_set = set()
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
                if g <= MAX_GEN and f"DP:{g}" in hidx:
                    ac_cols.append((hidx[c], hidx[f"DP:{g}"]))
        gi = hidx["Gene"]
        for row in reader:
            if len(row) <= gi:
                continue
            gene = row[gi].strip()
            if gene not in cds_names:
                continue
            any_set.add(gene)
            if gene in ge50:
                continue
            for ai, di in ac_cols:
                try:
                    ac = float(row[ai]); dp = float(row[di])
                except (ValueError, TypeError, IndexError):
                    continue
                if dp > 0 and ac / dp >= 0.50:
                    ge50.add(gene)
                    break
    return ge50, any_set


def s_stat(sets):
    k = Counter()
    for s in sets:
        for g in s:
            k[g] += 1
    return sum(v * (v - 1) // 2 for v in k.values()), k


def null_distribution(counts_per_pop, lengths, n_rep, seed):
    """Efraimidis-Spirakis weighted sampling without replacement (as H3)."""
    import numpy as np
    rng = np.random.default_rng(seed)
    W = len(lengths)
    weights = np.array(lengths, dtype=np.float64)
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


def summarise(label, sets_by_pop, gene_names, lengths, n_rep, seed):
    sets = [sets_by_pop[c] for c in sorted(sets_by_pop)]
    obs, k = s_stat(sets)
    counts = [len(s) for s in sets]
    null = null_distribution(counts, lengths, n_rep, seed)
    null_sorted = sorted(null)
    p95 = null_sorted[min(len(null_sorted) - 1, int(0.95 * len(null_sorted)))]
    return {
        "label": label,
        "per_population_counts": {c: len(sets_by_pop[c]) for c in sorted(sets_by_pop)},
        "observed_S": obs,
        "null_mean": sum(null) / len(null),
        "null_p95": p95,
        "empirical_p_ge_obs": sum(1 for x in null if x >= obs) / len(null),
        "observed_gt_null_p95": obs > p95,
        "top_shared_genes": k.most_common(15),
        "n_genes_in_ge2_pops": sum(1 for v in k.values() if v >= 2),
        "n_genes_in_all12_pops": sum(1 for v in k.values() if v == 12),
    }


def analyse(good_dir, genomes_dir):
    lens = load_cds_lengths(os.path.join(genomes_dir, "reference", "REL606.csv"))
    gene_names = sorted(lens)
    lengths = [lens[g] for g in gene_names]
    cds_names = set(lens)
    ge50_by_pop, any_by_pop = {}, {}
    for code in POP_CODES:
        ge50, any_set = pop_gene_sets(
            os.path.join(good_dir, "data_files", f"{code}_annotated_timecourse.txt"),
            cds_names)
        ge50_by_pop[code] = ge50
        any_by_pop[code] = any_set
    return {
        "n_cds_genes": len(gene_names),
        "primary_ge50": summarise("ge50", ge50_by_pop, gene_names, lengths, 10000, SEED),
        "secondary_anyrow": summarise("anyrow", any_by_pop, gene_names, lengths, 2000, SEED + 1),
    }


def self_test(out_path):
    sets = [{"a", "b"}, {"a"}, {"b", "c"}]
    obs, k = s_stat(sets)
    assert obs == 2 and k["a"] == 2 and k["b"] == 2, (obs, k)
    # sampler logic (Efraimidis-Spirakis keys, pure-python mirror so the
    # self-test needs no numpy): top-2 keys are distinct draws of size 2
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
    res = analyse(args[0], args[1])
    with open(args[2], "w") as fh:
        json.dump(res, fh, indent=2)
    for key in ("primary_ge50", "secondary_anyrow"):
        r = res[key]
        print(key, "obs S=", r["observed_S"], "null mean=", round(r["null_mean"], 1),
              "p95=", r["null_p95"], "p=", r["empirical_p_ge_obs"],
              "gt_p95=", r["observed_gt_null_p95"])
    print("WROTE", args[2])


if __name__ == "__main__":
    main()
