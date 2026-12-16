#!/usr/bin/env python3
"""Spotlight named-class completion (Study 106 open item 3a) — descriptive.

Uses Mori et al. 2021 Datasets EV8/EV9 mass fractions (SHA-256 pinned to
the programme's Study-103 pins, verified by caller/workflow) with sample
classes from EV2 (EV8 samples Lib-01..30, class = Description column) and
EV3 (EV9 samples, class = Group column, forward-filled). EV8 and EV9 are
analysed separately (file/batch confounded across files, per Study 106);
no cross-file distances are interpreted.

Frozen analysis:
  * Distance: L1 = sum |mass_i - mass_j| over proteins (Study 106 units;
    mass changed = L1/2).
  * EV9: mean pairwise L1 within Group classes vs between classes;
    label-permutation null (2000 shuffles, seed 20261215), one-sided
    p = fraction of permutations with within-mean <= observed.
  * EV8: within-Description-class pairs listed with their percentile
    rank among all pairwise L1 distances (few replicated classes;
    descriptive only, no permutation p).
Usage: mori_spotlight_classes.py <supp_dir> <out.json>
       mori_spotlight_classes.py --self-test <out.json>
"""
import itertools
import json
import math
import random
import statistics
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
EV8_FILE = "MSB-17-e9536-s012.xlsx"
EV9_FILE = "MSB-17-e9536-s007.xlsx"
EV2_FILE = "MSB-17-e9536-s014.xlsx"
EV3_FILE = "MSB-17-e9536-s011.xlsx"


def sheet_rows(path, sheetname):
    z = zipfile.ZipFile(path)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        ss = ["".join(t.text or "" for t in si.iter(NS + "t")) for si in root]
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    relmap = {r.get("Id"): r.get("Target") for r in rels}
    target = None
    for s in wb.iter(NS + "sheet"):
        if s.get("name") == sheetname:
            rid = s.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
            target = relmap[rid]
    if not target.startswith("xl/"):
        target = "xl/" + target.lstrip("/")
    root = ET.fromstring(z.read(target))
    rows = []
    for r in root.iter(NS + "row"):
        vals = {}
        for c in r:
            ref = c.get("r")
            col = "".join(ch for ch in ref if ch.isalpha())
            t = c.get("t")
            v = c.find(NS + "v")
            txt = "" if v is None else v.text
            if t == "s" and txt != "":
                txt = ss[int(txt)]
            vals[col] = txt
        rows.append(vals)
    return rows


def col_index(letters):
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def parse_matrix(path, sheetname):
    rows = sheet_rows(path, sheetname)
    header = rows[0]
    # sample columns: D..
    sample_idx = sorted((col_index(c), c) for c in header if col_index(c) >= 3)
    sample_ids = [header[c] for _, c in sample_idx]
    cols = [[] for _ in sample_ids]
    for r in rows[1:]:
        for j, (_, c) in enumerate(sample_idx):
            try:
                cols[j].append(float(r.get(c, 0) or 0))
            except ValueError:
                cols[j].append(0.0)
    return sample_ids, cols  # cols[sample][protein]


def pairwise(cols):
    n = len(cols)
    dists = {}
    for i, j in itertools.combinations(range(n), 2):
        d = sum(abs(a - b) for a, b in zip(cols[i], cols[j]))
        dists[(i, j)] = d
    return dists


def analyse(supp_dir):
    import os
    ev8_ids, ev8_cols = parse_matrix(os.path.join(supp_dir, EV8_FILE),
                                     "EV8-AbsoluteMassFractions-1")
    ev9_ids, ev9_cols = parse_matrix(os.path.join(supp_dir, EV9_FILE),
                                     "EV9-AbsoluteMassFractions-2")
    ev2 = sheet_rows(os.path.join(supp_dir, EV2_FILE), "EV2-Samples-1")
    ev2_desc = {r["A"]: r.get("C", "") for r in ev2[1:] if r.get("A")}
    ev3 = sheet_rows(os.path.join(supp_dir, EV3_FILE), "EV3-Samples-2")
    ev3_group = {}
    grp = ""
    for r in ev3[1:]:
        if r.get("B"):
            grp = r["B"]
        if r.get("A"):
            ev3_group[r["A"]] = grp

    out = {"ev8": {}, "ev9": {}}

    # EV9 group analysis
    classes9 = [ev3_group.get(s, "UNMAPPED") for s in ev9_ids]
    d9 = pairwise(ev9_cols)
    within = [d for (i, j), d in d9.items() if classes9[i] == classes9[j]]
    between = [d for (i, j), d in d9.items() if classes9[i] != classes9[j]]
    def mean_within(labels):
        w = [d for (i, j), d in d9.items() if labels[i] == labels[j]]
        return statistics.mean(w) if w else float("nan")
    obs = mean_within(classes9)
    rng = random.Random(20261215)
    labels = list(classes9)
    n_le = 0
    n_perm = 2000
    for _ in range(n_perm):
        rng.shuffle(labels)
        if mean_within(labels) <= obs:
            n_le += 1
    per_group = {}
    for c in sorted(set(classes9)):
        idx = [i for i, x in enumerate(classes9) if x == c]
        wd = [d9[(i, j)] for i, j in itertools.combinations(idx, 2)]
        per_group[c] = {"n_samples": len(idx),
                        "median_within_L1": statistics.median(wd) if wd else None}
    out["ev9"] = {
        "n_samples": len(ev9_ids),
        "groups": per_group,
        "mean_within_L1": obs,
        "median_within_L1": statistics.median(within),
        "median_between_L1": statistics.median(between),
        "permutation_p_within_le_obs": n_le / n_perm,
        "n_permutations": n_perm,
        "column_sums_minmax": [min(sum(c) for c in ev9_cols), max(sum(c) for c in ev9_cols)],
    }

    # EV8 description-class pairs (descriptive)
    classes8 = [ev2_desc.get(s, "UNMAPPED") for s in ev8_ids]
    d8 = pairwise(ev8_cols)
    all_d = sorted(d8.values())
    def pct_rank(x):
        return sum(1 for v in all_d if v <= x) / len(all_d)
    pairs = []
    for (i, j), d in d8.items():
        if classes8[i] == classes8[j]:
            pairs.append({"samples": [ev8_ids[i], ev8_ids[j]],
                          "class": classes8[i], "L1": d,
                          "percentile_among_all_pairs": pct_rank(d)})
    out["ev8"] = {
        "n_samples": len(ev8_ids),
        "within_class_pairs": pairs,
        "median_all_pairs_L1": statistics.median(all_d),
        "column_sums_minmax": [min(sum(c) for c in ev8_cols), max(sum(c) for c in ev8_cols)],
        "unmapped_samples": [s for s, c in zip(ev8_ids, classes8) if c == "UNMAPPED"],
    }
    return out


def self_test(out_path):
    # two classes, tight within / far between -> permutation should separate
    cols = [[0.5, 0.5, 0.0], [0.51, 0.49, 0.0], [0.0, 0.0, 1.0], [0.01, 0.0, 0.99]]
    labels = ["A", "A", "B", "B"]
    d = pairwise(cols)
    within = [v for (i, j), v in d.items() if labels[i] == labels[j]]
    between = [v for (i, j), v in d.items() if labels[i] != labels[j]]
    assert statistics.mean(within) < statistics.mean(between)
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "within_mean": statistics.mean(within),
                   "between_mean": statistics.mean(between)}, fh)
    print("SELF-TEST PASS")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2)[:6000])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
