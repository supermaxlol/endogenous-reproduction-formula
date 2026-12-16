#!/usr/bin/env python3
"""Study 107 H8: mutator allele frequency trajectories (Good et al. 2017).

Data: benjaminhgood/LTEE-metagenomic @ pinned commit (workflow checks
out by SHA); data_files/{p3,p6,m1,m2,m3,m4}_annotated_timecourse.txt
(mutator populations only). Frozen analysis (registration amendment in
formula repo, committed with this script's SHA-256 BEFORE this run):
  * Rows: Gene in {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ}.
    Frequency at generation g = AC:g / DP:g (DP>0 else missing).
  * Candidate driver allele per population: mutator-gene row with the
    earliest generation at which frequency >= 0.50 (ties: highest
    frequency at that generation). Report its position/allele/annotation,
    first >=0.50 generation, max frequency, frequency at 60,000,
    and time-above-0.5 span.
  * Compensation candidates: other mutator-gene rows first reaching
    >=0.25 frequency AFTER the driver first reaches >=0.50
    (position, gene, first>=0.25 generation, max frequency).
  * Gene-level summary: # mutator-gene rows ever >=0.50, per population.
Descriptive only (no significance claim registered); population mapping
p3=Ara+3, p6=Ara+6, m1=Ara-1, m2=Ara-2, m3=Ara-3, m4=Ara-4 per the
repo's population_samples.csv (m=minus/Ara-, p=plus/Ara+).

Usage: ltee_mutator_trajectories.py <genomes_dir> <out.json>
       ltee_mutator_trajectories.py --self-test <out.json>
"""
import csv
import json
import os
import statistics
import sys

MUTATOR_GENES = {"mutS", "mutL", "mutH", "mutY", "mutM", "uvrD", "dnaQ"}
POP_FILES = {"Ara+3": "p3_annotated_timecourse.txt",
             "Ara+6": "p6_annotated_timecourse.txt",
             "Ara-1": "m1_annotated_timecourse.txt",
             "Ara-2": "m2_annotated_timecourse.txt",
             "Ara-3": "m3_annotated_timecourse.txt",
             "Ara-4": "m4_annotated_timecourse.txt"}


def freq_series(row, header_index):
    gens = []
    for col, idx in header_index.items():
        if col.startswith("AC:"):
            g = int(col[3:])
            dp_col = f"DP:{g}"
            if dp_col not in header_index:
                continue
            try:
                ac = float(row[idx]); dp = float(row[header_index[dp_col]])
            except (ValueError, TypeError, IndexError):
                continue
            if dp and dp > 0:
                gens.append((g, ac / dp))
    return sorted(gens)


def first_at_least(series, thr):
    for g, f in series:
        if f >= thr:
            return g
    return None


def analyse_file(path):
    with open(path, newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader)
        hidx = {c.strip(): i for i, c in enumerate(header)}
        rows = []
        for r in reader:
            if len(r) <= hidx.get("Gene", 1):
                continue
            if r[hidx["Gene"]].strip() not in MUTATOR_GENES:
                continue
            rows.append({
                "position": r[hidx["Position"]],
                "gene": r[hidx["Gene"]].strip(),
                "allele": r[hidx["Allele"]],
                "annotation": r[hidx["Annotation"]] if "Annotation" in hidx else "",
                "series": freq_series(r, hidx),
            })
    drivers = []
    for row in rows:
        g50 = first_at_least(row["series"], 0.50)
        if g50 is not None:
            f_at = dict(row["series"])
            drivers.append((g50, -max(f for _, f in row["series"]), row, f_at))
    drivers.sort(key=lambda t: (t[0], t[1]))
    out = {"n_mutator_gene_rows": len(rows)}
    if drivers:
        g50, _negf, drv, f_at = drivers[0]
        out["driver"] = {
            "position": drv["position"], "gene": drv["gene"],
            "allele": drv["allele"], "annotation": drv["annotation"],
            "first_ge_0p50_gen": g50,
            "max_freq": max(f for _, f in drv["series"]),
            "freq_at_60000": f_at.get(60000),
            "gens_ge_0p50": [g for g, f in drv["series"] if f >= 0.50],
            "freq_series_sample": drv["series"][::10],
        }
        comp = []
        for row in rows:
            if row is drv:
                continue
            g25 = first_at_least(row["series"], 0.25)
            if g25 is not None and g25 > g50:
                comp.append({"position": row["position"], "gene": row["gene"],
                             "allele": row["allele"],
                             "first_ge_0p25_gen": g25,
                             "max_freq": max(f for _, f in row["series"])})
        out["compensation_candidates_after_driver"] = comp
    else:
        out["driver"] = None
        out["compensation_candidates_after_driver"] = []
    out["n_rows_ever_ge_0p50"] = sum(
        1 for r in rows if first_at_least(r["series"], 0.50) is not None)
    return out


def analyse(genomes_dir):
    out = {"populations": {}}
    for pop, fname in POP_FILES.items():
        path = os.path.join(genomes_dir, "data_files", fname)
        out["populations"][pop] = analyse_file(path)
    return out


def self_test(out_path):
    series = [(g, 0.8 if g >= 10000 else 0.01) for g in range(0, 60001, 5000)]
    assert first_at_least(series, 0.5) == 10000
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "first_ge_0p5": 10000}, fh)
    print("SELF-TEST PASS")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    for pop, e in sorted(res["populations"].items()):
        drv = e.get("driver")
        print(pop, "driver=", drv and (drv["gene"], drv["position"], drv["first_ge_0p50_gen"], drv["freq_at_60000"]),
              "n>=0.5 rows=", e["n_rows_ever_ge_0p50"])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
