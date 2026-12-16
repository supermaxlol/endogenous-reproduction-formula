#!/usr/bin/env python3
"""F9 source-switch replication (Study 103 A-P1 estimand on Schmidt 2016).

Registration: formula repo PREREGISTRATION_F9_PROTEOME.md (frozen
before this run). Root cause F9 (DIAGNOSTIC_ALL_FAILURES.md): the
103 source-switch improvement +0.034 was real but below its 0.05
floor; this is a fresh-substrate replication with the floor set at
the observed 103 effect (0.034) as minimum interesting size.

Frozen protocol (bridge-validated outcome-blind on 2026-12-15):
  * Substrate: Schmidt et al. 2016 Supplementary Tables xlsx,
    Table S6 ('Final table', 2,359 proteins), copies/cell block
    (22 conditions). File pinned by SHA-256 in-workflow.
  * Analysis set: first row per UniProt accession (dupe P63284 in
    bridge), then proteins with copies>0 in ALL 22 conditions
    (0 encodes not-quantified; bridge n=2,058 pre-dedupe).
  * Scale: log10(copies/cell) per protein-condition.
  * Primary units (source switch): the 11 carbon-source conditions
    [Glucose, Acetate, Fumarate, Glucosamine, Glycerol, Pyruvate,
    Xylose, Mannose, Galactose, Succinate, Fructose] (declared
    class by condition design only). Other 11 conditions enter
    only the competitor training pool and permutation draws.
  * Per held-out unit u: competitor = per-protein median over the
    21 training conditions; selective = per-protein mean over the
    10 other carbon conditions (= competitor + mean selective
    impairment, Study-103 algebra). delta_u = Pearson r(selective,
    held-out) - r(competitor, held-out) across proteins.
  * Family effect: equal-weighted mean delta over 11 units.
    Bootstrap by unit, 10,000 resamples, seed 20261229.
    Control: 2,000 permutations (seed 20261230): per unit, pseudo-
    selective pool = random 10 of 21 training conditions; family
    permutation effect recomputed; p=(1+#>=obs)/2001.
  * SUPPORT iff family delta >= 0.034 AND permutation p <= 0.01.
    Otherwise FAIL at registered size (estimate reported either way).
No outcome was examined before this freeze (bridge = counts only).

Usage: proteome_f9.py <supplementary_tables.xlsx> <out.json>
       proteome_f9.py --self-test <out.json>
"""
import hashlib
import json
import sys

import numpy as np

CARBON = ["Glucose", "Acetate", "Fumarate", "Glucosamine", "Glycerol",
          "Pyruvate", "Xylose", "Mannose", "Galactose", "Succinate",
          "Fructose"]
EXPECTED_CONDITIONS = ["Glucose", "LB", "Glycerol + AA", "Acetate",
                       "Fumarate", "Glucosamine", "Glycerol", "Pyruvate",
                       "Chemostat µ=0.5", "Chemostat µ=0.35",
                       "Chemostat µ=0.20", "Chemostat µ=0.12",
                       "Stationary phase 1 day", "Stationary phase 3 days",
                       "Osmotic-stress glucose", "42°C glucose",
                       "pH6 glucose", "Xylose", "Mannose", "Galactose",
                       "Succinate", "Fructose"]
BOOT_N, BOOT_SEED = 10000, 20261229
PERM_N, PERM_SEED = 2000, 20261230
FLOOR = 0.034


def pearson(a, b):
    a = np.asarray(a, dtype=float); b = np.asarray(b, dtype=float)
    a = a - a.mean(); b = b - b.mean()
    d = np.sqrt((a @ a) * (b @ b))
    return float((a @ b) / d) if d > 0 else float("nan")


def load_s6(path):
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb["Table S6"]
    rows = list(ws.iter_rows(values_only=True))
    group = rows[1]; hdr = rows[2]
    start = next(i for i, v in enumerate(group)
                 if v is not None and str(v).strip() == "Protein copies/cell")
    conds = [str(hdr[start + j]).strip() for j in range(22)]
    assert conds == EXPECTED_CONDITIONS, conds
    col_uni = next(i for i, v in enumerate(hdr) if v and "Uniprot" in str(v))
    col_ds = next(i for i, v in enumerate(hdr) if v and str(v).strip() == "Dataset")
    data = rows[3:]
    seen = set(); kept = []; n_dup = 0
    for r in data:
        if r is None or r[col_uni] is None:
            continue
        u = str(r[col_uni])
        if u in seen:
            n_dup += 1
            continue
        seen.add(u)
        kept.append(r)
    M = np.full((len(kept), 22), np.nan)
    for i, r in enumerate(kept):
        for j in range(22):
            v = r[start + j]
            if isinstance(v, (int, float)):
                M[i, j] = float(v)
    complete = np.all(np.isfinite(M) & (M > 0), axis=1)
    ds_counts = {}
    for i in np.where(complete)[0]:
        d = kept[i][col_ds]
        ds_counts[str(d)] = ds_counts.get(str(d), 0) + 1
    info = {"n_rows_sheet": int(len(data)), "n_after_dedupe": int(len(kept)),
            "n_duplicate_uniprot_dropped": int(n_dup),
            "n_complete_positive_all22": int(complete.sum()),
            "dataset_counts_in_analysis_set": ds_counts,
            "conditions": conds, "copies_block_start_col": int(start)}
    return M[complete], conds, info


def analyse_matrix(Xlog, conds):
    idx = {c: i for i, c in enumerate(conds)}
    carbon_idx = [idx[c] for c in CARBON]
    units = []
    for u in carbon_idx:
        train = [j for j in range(22) if j != u]
        comp = np.median(Xlog[:, train], axis=1)
        sel_pool = [j for j in carbon_idx if j != u]
        sel = Xlog[:, sel_pool].mean(axis=1)
        held = Xlog[:, u]
        rc, rs = pearson(comp, held), pearson(sel, held)
        units.append({"condition": conds[u], "r_competitor": rc,
                      "r_selective": rs, "delta": rs - rc})
    deltas = np.array([u["delta"] for u in units])
    fam = float(deltas.mean())
    rng = np.random.default_rng(BOOT_SEED)
    boots = rng.choice(deltas, size=(BOOT_N, len(deltas)), replace=True).mean(axis=1)
    rng_p = np.random.default_rng(PERM_SEED)
    perm_fam = []
    r_comp_u = [u["r_competitor"] for u in units]
    for _ in range(PERM_N):
        ds = []
        for ui, u in enumerate(carbon_idx):
            train = [j for j in range(22) if j != u]
            pool = rng_p.choice(train, size=10, replace=False)
            pseudo = Xlog[:, pool].mean(axis=1)
            ds.append(pearson(pseudo, Xlog[:, u]) - r_comp_u[ui])
        perm_fam.append(float(np.mean(ds)))
    perm_fam = np.array(perm_fam)
    p_perm = (1.0 + float((perm_fam >= fam).sum())) / (PERM_N + 1.0)
    return {
        "n_units": len(units), "units": units,
        "family_delta_mean": fam,
        "family_delta_median": float(np.median(deltas)),
        "n_units_positive": int((deltas > 0).sum()),
        "bootstrap_unit_ci95": [float(np.percentile(boots, 2.5)),
                                float(np.percentile(boots, 97.5))],
        "bootstrap_se": float(boots.std(ddof=1)),
        "permutation": {"n": PERM_N, "p_one_sided": p_perm,
                        "median": float(np.median(perm_fam)),
                        "p95": float(np.percentile(perm_fam, 95)),
                        "max": float(perm_fam.max())},
        "floor": FLOOR,
        "support": bool(fam >= FLOOR and p_perm <= 0.01),
    }


def self_test(out_path):
    import openpyxl
    rng = np.random.default_rng(7)
    n = 400
    base = rng.normal(2.5, 0.5, n)
    carbon_dev = rng.normal(0, 1.2, n)
    M = np.zeros((n, 22))
    for j, c in enumerate(EXPECTED_CONDITIONS):
        if c in CARBON:
            M[:, j] = base + carbon_dev + rng.normal(0, 0.05, n)
        else:
            M[:, j] = base + rng.normal(0, 0.8, n)
    wb = openpyxl.Workbook()
    ws = wb.active; ws.title = "Table S6"
    ws.cell(row=2, column=8, value="Protein copies/cell")  # col idx7
    headers = {1: "Uniprot Accession", 3: "Gene", 7: "Dataset"}
    for col, v in headers.items():
        ws.cell(row=3, column=col, value=v)
    for j, c in enumerate(EXPECTED_CONDITIONS):
        ws.cell(row=3, column=8 + j, value=c)
    vals = 10 ** M
    for i in range(n):
        r = 4 + i
        ws.cell(row=r, column=1, value=f"P{i:05d}")
        ws.cell(row=r, column=3, value=f"g{i}")
        ws.cell(row=r, column=7, value=2)
        for j in range(22):
            ws.cell(row=r, column=8 + j, value=float(vals[i, j]))
    # one duplicate UniProt row + one incomplete (zero) row
    r = 4 + n
    ws.cell(row=r, column=1, value="P00000"); ws.cell(row=r, column=7, value=2)
    for j in range(22):
        ws.cell(row=r, column=8 + j, value=100.0)
    r += 1
    ws.cell(row=r, column=1, value="P99999"); ws.cell(row=r, column=7, value=1)
    ws.cell(row=r, column=8, value=0.0)
    for j in range(1, 22):
        ws.cell(row=r, column=8 + j, value=100.0)
    path = out_path + ".xlsx"
    wb.save(path)
    Mx, conds, info = load_s6(path)
    assert info["n_duplicate_uniprot_dropped"] == 1, info
    assert info["n_complete_positive_all22"] == n, info
    res = analyse_matrix(np.log10(Mx), conds)
    assert res["family_delta_mean"] > 0.02, res["family_delta_mean"]
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "info": info,
                   "synthetic_family_delta": res["family_delta_mean"]}, fh, indent=2)
    print("SELF-TEST PASS delta=", res["family_delta_mean"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    Mx, conds, info = load_s6(args[0])
    res = analyse_matrix(np.log10(Mx), conds)
    out = {"load_info": info, "result": res,
           "script_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
    with open(args[1], "w") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps(out, indent=2)[:9000])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
