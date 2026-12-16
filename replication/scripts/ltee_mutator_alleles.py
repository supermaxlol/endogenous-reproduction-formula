#!/usr/bin/env python3
"""Study 107 H7: mutator allele fate tracking (frozen, descriptive).

Data: barricklab/LTEE-Ecoli @ pinned commit; LTEE-clone-curated/*.gd
vs REL606 CDS annotation. Frozen analysis (registration amendment in
formula repo, committed with this script's SHA-256 BEFORE this run):
  * Common timepoints only (500..50000 as in H6; equal effort).
  * Mutator gene set frozen from H4: {mutS, mutL, mutH, mutY, mutM,
    uvrD, dnaQ}; gene hit = mutation position inside CDS span.
  * Allele key = (gene, type, pos, fields[5:7]) from the .gd line.
  * Per Mutator.Ever population: first-hit allele(s) = alleles in
    mutator genes present in any clone at the first common
    timepoint with a mutator-gene hit; track each such allele's
    presence (clones carrying / clones sampled) at later common
    timepoints; classify from the >=40000-generation clones:
    fixed-in-sampled (all carry), lost (none carry), polymorphic.
  * Gene-level persistence per population: fraction of clones with
    any mutator-gene hit at gens >=40000.
  * Additional mutator-gene alleles appearing after first-hit
    generation are counted per population (compensation candidates,
    descriptive only).
Mechanism reading (registered): allele/gene lost late + H6 slope
collapse => lineage replacement; allele fixed while epoch slope
declines (H6) => within-lineage compensation candidates.
Clone sampling is 2 clones/timepoint — classifications are coarse.
Usage: ltee_mutator_alleles.py <genomes_dir> <out.json>
       ltee_mutator_alleles.py --self-test <out.json>
"""
import json
import os
import re
import sys
from collections import defaultdict

MUTATOR_GENES = {"mutS", "mutL", "mutH", "mutY", "mutM", "uvrD", "dnaQ"}
MUTATOR_EVER_YES = {"Ara+3", "Ara+6", "Ara-1", "Ara-2", "Ara-3", "Ara-4"}
COMMON_GENS = [500, 1000, 1500, 2000, 5000, 10000, 15000, 20000, 30000, 40000, 50000]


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


def parse_events(path):
    """Return (n_mutations, mutator_alleles) where allele=(gene,type,pos,sig)."""
    events = []
    n = 0
    with open(path, errors="replace") as fh:
        for ln in fh:
            if ln.startswith("#"):
                continue
            p = ln.rstrip("\n").split("\t")
            if len(p) < 5:
                continue
            try:
                pos = int(p[4])
            except ValueError:
                continue
            n += 1
            events.append((p[0], pos, tuple(p[5:7])))
    return n, events


def mutator_alleles(events, genes):
    import bisect
    starts = [g[0] for g in genes]
    out = set()
    for typ, pos, sig in events:
        i = bisect.bisect_right(starts, pos) - 1
        for j in range(max(0, i - 3), min(len(genes), i + 4)):
            s, e, _fid, name, _ln = genes[j]
            if s <= pos <= e and name in MUTATOR_GENES:
                out.add((name, typ, pos, sig))
    return out


def classify(presence_late):
    """presence_late: list of (present_count,total) per late timepoint."""
    if not presence_late:
        return "no_late_clones"
    tot_p = sum(p for p, _ in presence_late)
    tot_n = sum(t for _, t in presence_late)
    if tot_n == 0:
        return "no_late_clones"
    if tot_p == tot_n:
        return "fixed_in_sampled"
    if tot_p == 0:
        return "lost_in_sampled"
    return "polymorphic"


def analyse_records(records):
    """records: list of dicts pop,gen,n_mut,alleles(set of tuples,str-able)."""
    by_pop = defaultdict(list)
    for r in records:
        by_pop[r["pop"]].append(r)
    out = {"populations": {}}
    for pop in sorted(by_pop):
        clones = sorted(by_pop[pop], key=lambda c: c["gen"])
        hit_gens = [c["gen"] for c in clones if c["alleles"]]
        first_hit = min(hit_gens) if hit_gens else None
        entry = {"mutator_ever_2013file": pop.replace(" ", "") in MUTATOR_EVER_YES,
                 "first_hit_gen_common": first_hit,
                 "allele_tracks": {}}
        if first_hit is not None:
            first_alleles = set()
            for c in clones:
                if c["gen"] == first_hit:
                    first_alleles |= c["alleles"]
            for allele in sorted(first_alleles, key=str):
                track = []
                late = []
                for g in COMMON_GENS:
                    at = [c for c in clones if c["gen"] == g]
                    if not at:
                        continue
                    k = sum(1 for c in at if allele in c["alleles"])
                    track.append({"gen": g, "present": k, "total": len(at)})
                    if g >= 40000:
                        late.append((k, len(at)))
                entry["allele_tracks"][str(allele)] = {
                    "track": track, "classification_ge40000": classify(late)}
            later_alleles = set()
            for c in clones:
                if c["gen"] > first_hit:
                    later_alleles |= c["alleles"]
            entry["n_distinct_mutator_alleles_after_first_hit"] = len(later_alleles - first_alleles)
            late_clones = [c for c in clones if c["gen"] >= 40000]
            entry["frac_clones_any_mutator_hit_ge40000"] = (
                sum(1 for c in late_clones if c["alleles"]) / len(late_clones)) if late_clones else None
        out["populations"][pop] = entry
    return out


def load_records(genomes_dir):
    genes = load_genes(os.path.join(genomes_dir, "reference", "REL606.csv"))
    curated = os.path.join(genomes_dir, "LTEE-clone-curated")
    pat = re.compile(r"(.+?)_(\d+)gen_")
    recs = []
    for name in sorted(os.listdir(curated)):
        m = pat.match(name)
        if not m or not name.endswith(".gd"):
            continue
        pop, gen = m.group(1), int(m.group(2))
        if pop.startswith("Anc") or gen not in COMMON_GENS:
            continue
        n, events = parse_events(os.path.join(curated, name))
        recs.append({"pop": pop, "gen": gen, "n_mut": n,
                     "alleles": mutator_alleles(events, genes)})
    return recs


def self_test(out_path):
    A = ("mutS", "SNP", 150, ("A",))
    recs = []
    for gen, has in [(500, False), (5000, True), (20000, True), (40000, True), (50000, True)]:
        recs.append({"pop": "Ara+3", "gen": gen, "n_mut": 10,
                     "alleles": {A} if has else set()})
    res = analyse_records(recs)
    track = res["populations"]["Ara+3"]["allele_tracks"][str(A)]
    assert track["classification_ge40000"] == "fixed_in_sampled", track
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "track": track}, fh, indent=2)
    print("SELF-TEST PASS", track["classification_ge40000"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    # JSON cannot key tuples: analyse_records keys are str(allele) already.
    recs = load_records(args[0])
    res = analyse_records(recs)
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    for pop, e in sorted(res["populations"].items()):
        print(pop, "first=", e["first_hit_gen_common"],
              "tracks=", {k: v["classification_ge40000"] for k, v in e["allele_tracks"].items()})
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
