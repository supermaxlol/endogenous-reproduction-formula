#!/usr/bin/env python3
"""Gate 1 holdout prep: marginal value inventories ONLY (no joins, no outcomes).

Downloads are the caller's job; this script reads the September archive zip
and records, for the mixed-in coding fields, the distinct values and counts
needed to freeze cohort/outcome coding before any estimand is computed:
  proceedings (RMV, completed 2015-2019): DEC_CODE, DEC_TYPE, ABSENTIA,
    CUSTODY, APPEAL_RSVD counts; nunique IJ_CODE/BASE_CITY_CODE/NAT/LANG
  appeals (all): strAppealCategory, strAppealType, strFiledBy,
    strBIADecision counts; decided share (datBIADecision present)
  representatives: STRATTYTYPE x STRATTYLEVEL counts
No proceeding-appeal join is performed and no correction rate is computed.
Usage: gate1_prep_dictionary.py <sept_archive.zip> <out.json>
"""
import csv
import io
import json
import sys
import zipfile
from collections import Counter

csv.field_size_limit(min(sys.maxsize, 2**31 - 1))


def open_text(zf, name):
    return io.TextIOWrapper(zf.open(name, "r"), encoding="utf-8",
                            errors="surrogateescape", newline="")


def clean(v):
    return "" if v is None else v.replace("\x00", "").strip()


def colmap(header):
    return {h.upper().strip(): i for i, h in enumerate(header)}


def main():
    zip_path, out_path = sys.argv[1], sys.argv[2]
    out = {}
    with zipfile.ZipFile(zip_path) as zf:
        by_base = {i.filename.rsplit("/", 1)[-1]: i.filename
                   for i in zf.infolist()}

        # --- Proceedings: RMV completed 2015-2019 ---
        name = by_base["B_TblProceeding.csv"]
        with open_text(zf, name) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r)
            ci = colmap(header)
            cnt = {k: Counter() for k in
                   ["DEC_CODE", "DEC_TYPE", "ABSENTIA", "CUSTODY", "APPEAL_RSVD"]}
            uniq = {k: set() for k in
                    ["IJ_CODE", "BASE_CITY_CODE", "NAT", "LANG"]}
            n_total = n_rmv_2015_19 = 0
            for row in r:
                n_total += 1

                def g(col, row=row):
                    i = ci.get(col)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                if g("CASE_TYPE").upper() != "RMV":
                    continue
                d = g("COMP_DATE")[:10]
                if not ("2015-01-01" <= d <= "2019-12-31"):
                    continue
                n_rmv_2015_19 += 1
                for k in cnt:
                    cnt[k][g(k)] += 1
                for k in uniq:
                    uniq[k].add(g(k))
            out["proceedings_RMV_completed_2015_2019"] = {
                "n_total_rows": n_total, "n_cohort": n_rmv_2015_19,
                "value_counts": {k: dict(v.most_common()) for k, v in cnt.items()},
                "nunique": {k: len(v) for k, v in uniq.items()},
                "header": header}

        # --- Appeals: marginals only ---
        name = by_base["tblAppeal.csv"]
        with open_text(zf, name) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r)
            ci = colmap(header)
            cnt = {k: Counter() for k in
                   ["STRAPPEALCATEGORY", "STRAPPEALTYPE", "STRFILEDBY",
                    "STRBIADecISION".upper(), "STRBIADecISIONTYPE".upper()]}
            # header names are mixed-case in file; map by upper()
            keys = ["STRAPPEALCATEGORY", "STRAPPEALTYPE", "STRFILEDBY",
                    "STRBIADECISION", "STRBIADECISIONTYPE"]
            cnt = {k: Counter() for k in keys}
            decided = 0
            n = 0
            for row in r:
                n += 1

                def g(col, row=row):
                    i = ci.get(col)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                for k in keys:
                    cnt[k][g(k)] += 1
                if g("DATBIADecISION".upper()):
                    decided += 1
            out["appeals_all"] = {
                "n": n, "n_datBIADecision_present": decided,
                "value_counts": {k: dict(v.most_common(60)) for k, v in cnt.items()},
                "header": header}

        # --- Representatives: type x level ---
        name = by_base["tbl_RepsAssigned.csv"]
        with open_text(zf, name) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r)
            ci = colmap(header)
            pair = Counter()
            n = 0
            for row in r:
                n += 1

                def g(col, row=row):
                    i = ci.get(col)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                pair[(g("STRATTYTYPE"), g("STRATTYLEVEL"))] += 1
            out["representatives"] = {
                "n": n,
                "type_x_level": {f"{a}|{b}": c for (a, b), c in pair.most_common()},
                "header": header}

    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)
    print(json.dumps(out, indent=2)[:8000])
    print("WROTE", out_path)


if __name__ == "__main__":
    main()
