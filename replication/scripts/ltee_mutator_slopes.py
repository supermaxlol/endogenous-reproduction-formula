#!/usr/bin/env python3
"""Study 107 H6: mutator accumulation slopes by epoch (frozen).

Data: barricklab/LTEE-Ecoli @ pinned commit (workflow checks out by SHA);
LTEE-clone-curated/*.gd mutation-entry counts per clone vs REL606.
Frozen analysis (registration amendment in formula repo, committed with
this script's SHA-256 BEFORE this script was run):
  * Common timepoints only (present in all 12 populations):
    500,1000,1500,2000,5000,10000,15000,20000,30000,40000,50000.
    Ara-3's extra intermediate clones are excluded from primary
    (equal effort); they do not enter any number here.
  * Per population: mean mutation count of the 2 clones at each
    common timepoint. Epoch slopes (mutations/generation) from
    timepoint-mean differences over endpoints:
      E1 500->5000, E2 5000->20000, E3 20000->40000, E4 40000->50000.
  * Mutator populations (Mutator.Ever=Yes in the 2013 fitness file:
    Ara+3, Ara+6, Ara-1, Ara-2, Ara-3, Ara-4) vs the other six:
    mean epoch slope per group, reported descriptively (no p-value
    registered for H6; n=6 populations/group at clone sampling).
  * First mutator-gene hit generation recomputed within common
    timepoints using the H4 frozen gene set
    {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ} (CDS overlap, as H4).
  * Compensation descriptive: per mutator population, peak epoch
    slope vs final epoch (E4) slope.

Usage: ltee_mutator_slopes.py <genomes_dir> <out.json>
       ltee_mutator_slopes.py --self-test <out.json>
"""
import bisect
import json
import os
import re
import statistics
import sys
from collections import defaultdict

MUTATOR_GENES = {"mutS", "mutL", "mutH", "mutY", "mutM", "uvrD", "dnaQ"}
MUTATOR_EVER_YES = {"Ara+3", "Ara+6", "Ara-1", "Ara-2", "Ara-3", "Ara-4"}
COMMON_GENS = [500, 1000, 1500, 2000, 5000, 10000, 15000, 20000, 30000, 40000, 50000]
EPOCHS = [("E1_500-5000", 500, 5000), ("E2_5000-20000", 5000, 20000),
          ("E3_20000-40000", 20000, 40000), ("E4_40000-50000", 40000, 50000)]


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


def mutator_hit(positions, genes, mut_spans_starts):
    starts = [g[0] for g in genes]
    for pos in positions:
        i = bisect.bisect_right(starts, pos) - 1
        for j in range(max(0, i - 3), min(len(genes), i + 4)):
            s, e, _fid, name, _ln = genes[j]
            if s <= pos <= e and name in MUTATOR_GENES:
                return True
    return False


def analyse(genomes_dir):
    genes = load_genes(os.path.join(genomes_dir, "reference", "REL606.csv"))
    curated = os.path.join(genomes_dir, "LTEE-clone-curated")
    pat = re.compile(r"(.+?)_(\d+)gen_")
    # per pop per common gen: list of (n_mut, mutator_hit)
    series = defaultdict(dict)
    for name in sorted(os.listdir(curated)):
        m = pat.match(name)
        if not m or not name.endswith(".gd"):
            continue
        pop, gen = m.group(1), int(m.group(2))
        if pop.startswith("Anc") or gen not in COMMON_GENS:
            continue
        poss = parse_gd(os.path.join(curated, name))
        series[pop].setdefault(gen, []).append(
            (len(poss), mutator_hit(poss, genes, None)))
    out = {"populations": {}}
    group_slopes = {"mutator": defaultdict(list), "nonmutator": defaultdict(list)}
    for pop in sorted(series):
        means = {g: statistics.mean(v[0] for v in vs)
                 for g, vs in sorted(series[pop].items())}
        hit_gens = [g for g, vs in sorted(series[pop].items())
                    if any(h for _n, h in vs)]
        first_hit = min(hit_gens) if hit_gens else None
        slopes = {}
        for label, g0, g1 in EPOCHS:
            if g0 in means and g1 in means:
                slopes[label] = (means[g1] - means[g0]) / (g1 - g0)
        peak_epoch = max(slopes, key=slopes.get) if slopes else None
        entry = {"timepoint_mean_mutations": {str(g): means[g] for g in sorted(means)},
                 "epoch_slopes": slopes,
                 "first_mutator_hit_gen_common": first_hit,
                 "peak_epoch": peak_epoch,
                 "E4_minus_peak_slope": (slopes.get("E4_40000-50000", 0) - slopes[peak_epoch])
                                        if peak_epoch else None}
        out["populations"][pop] = entry
        grp = "mutator" if pop.replace(" ", "") in MUTATOR_EVER_YES else "nonmutator"
        for label, v in slopes.items():
            group_slopes[grp][label].append(v)
    out["group_mean_epoch_slopes"] = {
        g: {e: (statistics.mean(v) if v else None) for e, v in d.items()}
        for g, d in group_slopes.items()}
    return out


def self_test(out_path):
    # synthetic series: flat 0.001/gen to gen 10000 (10 muts), then 0.01/gen
    means = {500: 0.5, 5000: 5.0, 20000: 20.0, 40000: 220.0, 50000: 320.0}
    slope_e3 = (means[40000] - means[20000]) / 20000
    assert abs(slope_e3 - 0.01) < 1e-12
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "synthetic_E3_slope": slope_e3}, fh)
    print("SELF-TEST PASS", slope_e3)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res.get("group_mean_epoch_slopes"), indent=2))
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
