#!/usr/bin/env python3
"""Study 107 H4: mutator dynamics in the LTEE genome archive (frozen).

Data: barricklab/LTEE-Ecoli @ pinned commit (workflow checks out by SHA);
LTEE-clone-curated/*.gd mutation entries vs REL606 reference annotation
(reference/REL606.csv CDS spans). Frozen analysis (registration amendment
in formula repo, committed with this script's SHA-256 BEFORE this run):

  * Mutator gene set (frozen): {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ}.
  * Per clone: n_mut = number of .gd entries; mutator_hit = any mutation
    position inside any mutator-gene CDS span.
  * Per population: first_hit_gen = minimum clone generation with a hit.
    Concordance check (validation, not outcome): populations flagged
    Mutator.Ever=Yes in the Wiser 2013 fitness file are expected to show
    mutator-gene hits (gene set is not fitted to this — names frozen above
    from canonical MMR/GO/helicase/proofreading biology).
  * Accumulation rates: clones with gen>0; rate = n_mut / generation.
    Per mutator population: mean rate pre-hit (gen < first_hit_gen) vs
    post-hit (gen >= first_hit_gen). Pooled (mutator pops): total
    mutations / total clone-generations pre vs post, rate ratio.
  * Control: non-mutator populations (no hit ever): same split at their
    median clone generation, rate ratio reported descriptively.
  * Compensation descriptive: per mutator pop, mean rate in latest
    clones (gen >= 40000) vs immediate post-hit window
    (first_hit_gen <= gen < first_hit_gen+10000).

Usage: ltee_mutator_dynamics.py <genomes_dir> <out.json>
       ltee_mutator_dynamics.py --self-test <out.json>
"""
import bisect
import json
import os
import re
import sys
from collections import defaultdict

MUTATOR_GENES = {"mutS", "mutL", "mutH", "mutY", "mutM", "uvrD", "dnaQ"}
# Mutator.Ever flags from Wiser 2013 Concatenated file (bridge-checked):
MUTATOR_EVER_YES = {"Ara+3", "Ara+6", "Ara-1", "Ara-2", "Ara-3", "Ara-4"}


def load_genes(csv_path):
    genes = []
    with open(csv_path) as fh:
        header = fh.readline()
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


def parse_gd(path):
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


def hits_for_positions(positions, genes):
    starts = [g[0] for g in genes]
    hits = set()
    for pos in positions:
        i = bisect.bisect_right(starts, pos) - 1
        for j in range(max(0, i - 3), min(len(genes), i + 4)):
            s, e, fid, name, _ln = genes[j]
            if s <= pos <= e:
                hits.add((fid, name))
    return hits


def clone_records(genomes_dir):
    genes = load_genes(os.path.join(genomes_dir, "reference", "REL606.csv"))
    mut_positions = [(s, e) for s, e, _fid, name, _ln in genes if name in MUTATOR_GENES]
    curated = os.path.join(genomes_dir, "LTEE-clone-curated")
    pat = re.compile(r"(.+?)_(\d+)gen_")
    recs = []
    for name in sorted(os.listdir(curated)):
        if not name.endswith(".gd"):
            continue
        m = pat.match(name)
        if not m:
            continue
        pop, gen = m.group(1), int(m.group(2))
        if pop.startswith("Anc"):
            continue
        poss = parse_gd(os.path.join(curated, name))
        hits = hits_for_positions(poss, genes)
        mut_hits = sorted({n for _fid, n in hits if n in MUTATOR_GENES})
        recs.append({"pop": pop, "gen": gen, "n_mut": len(poss),
                     "mutator_hit": bool(mut_hits), "mutator_genes": mut_hits})
    return recs


def rate(clones):
    """mutations per generation, pooled over clones (gen>0)."""
    tot_m = sum(c["n_mut"] for c in clones)
    tot_g = sum(c["gen"] for c in clones)
    return (tot_m / tot_g) if tot_g else None


def analyse(genomes_dir):
    recs = clone_records(genomes_dir)
    by_pop = defaultdict(list)
    for r in recs:
        by_pop[r["pop"]].append(r)
    out = {"populations": {}, "pooled_mutator": {}, "concordance": {}}
    pooled_pre = []; pooled_post = []
    for pop in sorted(by_pop):
        clones = sorted(by_pop[pop], key=lambda c: c["gen"])
        hit_gens = [c["gen"] for c in clones if c["mutator_hit"]]
        first_hit = min(hit_gens) if hit_gens else None
        entry = {"n_clones": len(clones), "first_mutator_hit_gen": first_hit,
                 "mutator_genes_hit": sorted({g for c in clones for g in c["mutator_genes"]}),
                 "mutator_ever_2013file": pop.replace(" ", "") in MUTATOR_EVER_YES}
        scored = [c for c in clones if c["gen"] > 0]
        if first_hit is not None:
            pre = [c for c in scored if c["gen"] < first_hit]
            post = [c for c in scored if c["gen"] >= first_hit]
            entry["rate_pre"] = rate(pre)
            entry["rate_post"] = rate(post)
            entry["rate_ratio_post_pre"] = (rate(post) / rate(pre)) if pre and rate(pre) else None
            pooled_pre.extend(pre); pooled_post.extend(post)
            late = [c for c in scored if c["gen"] >= 40000]
            entry["rate_ge40000"] = rate(late)
        else:
            med_gen = sorted(c["gen"] for c in scored)[len(scored) // 2] if scored else None
            pre = [c for c in scored if c["gen"] < med_gen]
            post = [c for c in scored if c["gen"] >= med_gen]
            entry["rate_pre_median_split"] = rate(pre)
            entry["rate_post_median_split"] = rate(post)
            entry["rate_ratio_post_pre"] = (rate(post) / rate(pre)) if pre and rate(pre) else None
        out["populations"][pop] = entry
    out["pooled_mutator"] = {
        "rate_pre": rate(pooled_pre), "rate_post": rate(pooled_post),
        "rate_ratio_post_pre": (rate(pooled_post) / rate(pooled_pre)) if pooled_pre and rate(pooled_pre) else None,
        "n_pre_clones": len(pooled_pre), "n_post_clones": len(pooled_post)}
    yes = [p for p in out["populations"] if out["populations"][p]["mutator_ever_2013file"]]
    no = [p for p in out["populations"] if not out["populations"][p]["mutator_ever_2013file"]]
    out["concordance"] = {
        "mutator_ever_yes_pops_with_gene_hit": sum(1 for p in yes if out["populations"][p]["first_mutator_hit_gen"] is not None),
        "n_yes": len(yes),
        "nonmutator_pops_with_gene_hit": sum(1 for p in no if out["populations"][p]["first_mutator_hit_gen"] is not None),
        "n_no": len(no)}
    return out


def self_test(out_path):
    genes = [(100, 199, "g1", "mutS", 100), (300, 399, "g2", "thrA", 100)]
    hits = hits_for_positions([150, 350], genes)
    assert hits == {("g1", "mutS"), ("g2", "thrA")}, hits
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "hits": sorted(hits)}, fh)
    print("SELF-TEST PASS", hits)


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
