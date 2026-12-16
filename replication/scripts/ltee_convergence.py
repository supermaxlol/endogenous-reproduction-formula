#!/usr/bin/env python3
"""Study 107 H3: parallel-evolution (convergence) statistics, LTEE genomes.

Frozen design (registration amendment in formula repo, committed with
this script's SHA-256 BEFORE this script was run):
  * Data: barricklab/LTEE-Ecoli @ pinned commit, LTEE-clone-curated/*.gd
    (GenomeDiff mutation positions vs REL606) + reference/REL606.csv CDS
    annotation (feat_type=CDS rows: feat_id, gene, start, end).
  * PRIMARY population set: clones at each population's maximum sampled
    generation (50,000 for all 12 populations, 2 clones/pop in the pinned
    repo) — equal sampling effort across populations. Gene hit for a
    population = a CDS gene overlapping >=1 mutation position
    (SNP/INS/DEL/MOB position column) in any of its primary clones.
  * Statistic: S = sum_g C(k_g, 2), k_g = #populations hitting gene g.
  * PRIMARY null: per-population weighted sampling without replacement
    from the CDS universe, weights = CDS length (target size),
    independent across populations; 10,000 Monte Carlo replicates
    (seed 20261215); p = fraction S_null >= S_obs.
  * SENSITIVITY (reported, no verdict): uniform null (weights=1);
    and union sets over clones with TIME>=20000 (Ara-3 has 44 such
    clones vs 8/pop elsewhere — effort imbalance disclosed).
  * Top parallel genes (k>=4 populations) listed descriptively.
No fitness or outcome modelling; gene-hit overlap only.

Usage: ltee_convergence.py <genomes_repo_dir> <out.json>
       ltee_convergence.py --self-test <out.json>
"""
import bisect
import itertools
import json
import os
import re
import sys
from collections import Counter, defaultdict


def load_genes(csv_path):
    genes = []  # (start, end, feat_id, gene_name, length)
    with open(csv_path) as fh:
        header = fh.readline()
        for ln in fh:
            parts = ln.rstrip("\n").split(",")
            # seq_id,start,end,strand,feat_id,feat_type,gene,desc (desc may contain commas -> maxsplit)
            if len(parts) < 7:
                continue
            if parts[5].strip('"') != "CDS":
                continue
            try:
                start = int(parts[1]); end = int(parts[2])
            except ValueError:
                continue
            genes.append((start, end, parts[4].strip('"'), parts[6].strip('"'), end - start + 1))
    genes.sort()
    return genes


def gene_hits_for_positions(positions, genes):
    starts = [g[0] for g in genes]
    hits = set()
    for pos in positions:
        i = bisect.bisect_right(starts, pos) - 1
        for j in range(max(0, i - 3), min(len(genes), i + 4)):
            s, e, fid, _name, _ln = genes[j]
            if s <= pos <= e:
                hits.add(fid)
    return hits


def parse_gd_positions(path):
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


def clone_inventory(curated_dir):
    inv = defaultdict(list)  # pop -> [(gen, path)]
    pat = re.compile(r"(.+?)_(\d+)gen_")
    for name in os.listdir(curated_dir):
        if not name.endswith(".gd"):
            continue
        m = pat.match(name)
        if not m:
            continue
        pop, gen = m.group(1), int(m.group(2))
        if pop.startswith("Anc"):
            continue
        inv[pop].append((gen, os.path.join(curated_dir, name)))
    return inv


def pop_gene_sets(curated_dir, genes, mode):
    inv = clone_inventory(curated_dir)
    sets = {}
    for pop, clones in inv.items():
        if mode == "latest":
            mx = max(g for g, _ in clones)
            chosen = [p for g, p in clones if g == mx]
        elif mode == "ge20000":
            chosen = [p for g, p in clones if g >= 20000]
        else:
            raise ValueError(mode)
        hits = set()
        npos = 0
        for path in chosen:
            poss = parse_gd_positions(path)
            npos += len(poss)
            hits |= gene_hits_for_positions(poss, genes)
        sets[pop] = {"genes": hits, "n_clones": len(chosen),
                     "n_mutations": npos}
    return sets


def statistic(pop_sets):
    k = Counter()
    for s in pop_sets.values():
        for g in s["genes"]:
            k[g] += 1
    S = sum(v * (v - 1) // 2 for v in k.values())
    return S, k


def null_distribution(pop_sets, genes, weighted=True, n_rep=10000, seed=20261215):
    import numpy as np
    rng = np.random.default_rng(seed)
    gene_ids = [g[2] for g in genes]
    W = len(gene_ids)
    lengths = np.array([g[4] for g in genes], dtype=np.float64)
    weights = lengths if weighted else np.ones(W)
    pops = sorted(pop_sets)
    ns = [len(pop_sets[p]["genes"]) for p in pops]
    null_S = []
    for _ in range(n_rep):
        counts = np.zeros(W, dtype=np.int64)
        for n_p in ns:
            if n_p <= 0:
                continue
            if weighted:
                keys = rng.random(W) ** (1.0 / weights)
                idx = np.argpartition(keys, -n_p)[-n_p:]
            else:
                idx = rng.choice(W, size=n_p, replace=False)
            counts[idx] += 1
        null_S.append(int((counts * (counts - 1) // 2).sum()))
    return null_S


def analyse(genomes_dir):
    genes = load_genes(os.path.join(genomes_dir, "reference", "REL606.csv"))
    curated = os.path.join(genomes_dir, "LTEE-clone-curated")
    out = {"n_cds_genes": len(genes), "genome_diffs": {}}
    gene_name = {g[2]: g[3] for g in genes}
    for mode in ("latest", "ge20000"):
        pop_sets = pop_gene_sets(curated, genes, mode)
        S, k = statistic(pop_sets)
        top = sorted(((kk, gg) for gg, kk in k.items() if kk >= 3), reverse=True)
        entry = {
            "populations": {p: {"n_genes_hit": len(s["genes"]),
                                "n_clones": s["n_clones"],
                                "n_mutations": s["n_mutations"]}
                            for p, s in sorted(pop_sets.items())},
            "S_pairs": int(S),
            "genes_hit_ge3_pops": [
                {"gene": gene_name.get(g, g), "feat_id": g, "k_pops": kk}
                for kk, g in top],
            "n_genes_k_ge2": int(sum(1 for v in k.values() if v >= 2)),
            "n_genes_k_ge3": int(sum(1 for v in k.values() if v >= 3)),
            "n_genes_k_ge4": int(sum(1 for v in k.values() if v >= 4)),
        }
        for label, weighted in (("length_weighted_null", True), ("uniform_null", False)):
            null_S = null_distribution(pop_sets, genes, weighted=weighted)
            entry[label] = {
                "p_ge_observed": sum(1 for x in null_S if x >= S) / len(null_S),
                "null_mean": float(sum(null_S) / len(null_S)),
                "null_p95": float(sorted(null_S)[int(0.95 * len(null_S))]),
                "n_rep": len(null_S)}
        out["genome_diffs"][mode] = entry
    out["primary"] = "latest-clone sets, length-weighted null, S=sum C(k,2)"
    return out


def self_test(out_path):
    # synthetic: 3 pops, shared gene 'g1' in 2 pops -> S>=1; null sanity small universe
    genes = [(100, 199, "g1", "gene1", 100), (300, 399, "g2", "gene2", 100),
             (500, 599, "g3", "gene3", 100), (700, 799, "g4", "gene4", 100)]
    hits = gene_hits_for_positions([150, 350, 99999], genes)
    assert hits == {"g1", "g2"}, hits
    pop_sets = {"A": {"genes": {"g1", "g2"}}, "B": {"genes": {"g1", "g3"}},
                "C": {"genes": {"g4"}}}
    S, k = statistic(pop_sets)
    assert S == 1 and k["g1"] == 2
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "hits": sorted(hits), "S": S}, fh)
    print("SELF-TEST PASS", hits, S)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps({k: res.get(k) for k in ("n_cds_genes", "primary")}, indent=2))
    for mode, e in res["genome_diffs"].items():
        print(mode, "S=", e["S_pairs"], "length-weighted p=", e["length_weighted_null"]["p_ge_observed"],
              "uniform p=", e["uniform_null"]["p_ge_observed"])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
