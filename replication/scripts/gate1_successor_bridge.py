#!/usr/bin/env python3
"""Gate 1 successor BRIDGE stage (counts only — no correction outcome).

On the November 2026 EOIR archive:
  * member listing + Count.txt (verbatim)
  * proceedings: RMV completions by year 2020-2024, adverse {X,E,Z,V} /
    favourable {R,T,U} subset counts by year (population sizes only)
  * appeals filed 0-90d after completion, by arm (respondent FiledBy=A on
    adverse proceedings; government FiledBy=I on favourable), category IJ,
    type Case Appeal: filed counts and decided (datBIADecision AND
    strBIADecision present) / undecided counts by completion year.
No correction rates, no extremity, no judge-level quantities are computed.
Usage: gate1_successor_bridge.py <archive.zip> <out.json>
       gate1_successor_bridge.py --self-test <out.json>
"""
import csv
import io
import json
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import date

csv.field_size_limit(min(sys.maxsize, 2**31 - 1))
ADVERSE = {"X", "E", "Z", "V"}
FAVOURABLE = {"R", "T", "U"}


def clean(v):
    return "" if v is None else v.replace("\x00", "").strip()


def parse_iso(s):
    s = clean(s)
    if len(s) >= 10 and s[4] == "-" and s[7] == "-":
        iso = s[:10]
        try:
            date(int(iso[0:4]), int(iso[5:7]), int(iso[8:10]))
            return iso
        except ValueError:
            return None
    return None


def open_text(zf, name):
    return io.TextIOWrapper(zf.open(name, "r"), encoding="utf-8",
                            errors="surrogateescape", newline="")


def colmap(header):
    return {h.upper().strip(): i for i, h in enumerate(header)}


def bridge(zip_path):
    out = {"members": {}, "proceedings_by_year": {}, "appeals_cohort": {}}
    with zipfile.ZipFile(zip_path) as zf:
        infos = zf.infolist()
        out["member_count"] = len(infos)
        out["top_level_folders"] = sorted(
            {i.filename.split("/")[0] for i in infos if "/" in i.filename})
        by_base = {}
        for i in infos:
            by_base.setdefault(i.filename.rsplit("/", 1)[-1], i.filename)
        if "Count.txt" in by_base:
            out["Count.txt"] = zf.read(by_base["Count.txt"]).decode("utf-8", "replace")

        # proceedings
        proc = {}  # pid -> (comp_iso, y) for RMV 2020-2024 adverse/favourable
        by_year = defaultdict(Counter)
        with open_text(zf, by_base["B_TblProceeding.csv"]) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r); ci = colmap(header)
            for row in r:
                def g(c, row=row):
                    i = ci.get(c)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                if g("CASE_TYPE").upper() != "RMV":
                    continue
                comp = parse_iso(g("COMP_DATE"))
                if comp is None or not ("2020-01-01" <= comp <= "2024-12-31"):
                    continue
                yr = comp[:4]
                by_year[yr]["rmv_total"] += 1
                dec = g("DEC_CODE").upper()
                if dec in ADVERSE:
                    by_year[yr]["adverse"] += 1
                    proc[g("IDNPROCEEDING")] = (comp, 1)
                elif dec in FAVOURABLE:
                    by_year[yr]["favourable"] += 1
                    proc[g("IDNPROCEEDING")] = (comp, 0)
        out["proceedings_by_year"] = {y: dict(c) for y, c in sorted(by_year.items())}
        out["n_cohort_proceedings_2020_2024_adv_fav"] = len(proc)

        # appeals cohort counts (no correction coding beyond decided presence)
        counts = {}
        with open_text(zf, by_base["tblAppeal.csv"]) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r); ci = colmap(header)
            for row in r:
                def g(c, row=row):
                    i = ci.get(c)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                if g("STRAPPEALCATEGORY").upper() != "IJ":
                    continue
                if " ".join(g("STRAPPEALTYPE").upper().split()) != "CASE APPEAL":
                    continue
                fb = g("STRFILEDBY").upper()
                if fb not in ("A", "I"):
                    continue
                got = proc.get(g("IDNPROCEEDING"))
                if got is None:
                    continue
                comp, y = got
                arm = "respondent" if fb == "A" else "government"
                if arm == "respondent" and y != 1:
                    continue
                if arm == "government" and y != 0:
                    continue
                filed = parse_iso(g("DATAPPEALFILED"))
                if filed is None:
                    continue
                delta = (date.fromisoformat(filed) - date.fromisoformat(comp)).days
                if not (0 <= delta <= 90):
                    continue
                decided = bool(g("DATBIADECISION")) and bool(g("STRBIADECISION"))
                key = f"{arm}|{comp[:4]}"
                c = counts.setdefault(key, Counter())
                c["filed"] += 1
                c["decided" if decided else "undecided"] += 1
        out["appeals_cohort"] = {
            k: {**dict(v),
                "decided_share": (v["decided"] / v["filed"]) if v["filed"] else None}
            for k, v in sorted(counts.items())}
    return out


def self_test(out_path):
    import tempfile, os
    proc_hdr = "IDNPROCEEDING\tIDNCASE\tCOMP_DATE\tCASE_TYPE\tDEC_CODE\n"
    prows = [("1", "1", "2021-03-04", "RMV", "X"),
             ("2", "2", "2022-01-01", "RMV", "R"),
             ("3", "3", "2019-01-01", "RMV", "X")]
    proc = proc_hdr + "".join("\t".join(r) + "\n" for r in prows)
    ap_hdr = "idnProceeding\tstrAppealCategory\tstrAppealType\tdatAppealFiled\tstrFiledBy\tdatBIADecision\tstrBIADecision\n"
    arows = [("1", "IJ", "Case Appeal", "2021-04-01", "A", "2021-09-01", "REM"),
             ("2", "IJ", "Case Appeal", "2022-02-01", "I", "", "")]
    ap = ap_hdr + "".join("\t".join(r) + "\n" for r in arows)
    fd, path = tempfile.mkstemp(suffix=".zip"); os.close(fd)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("x/B_TblProceeding.csv", proc)
        z.writestr("x/tblAppeal.csv", ap)
        z.writestr("x/Count.txt", "B_TblProceeding\t3 rows copied.\n")
    res = bridge(path)
    os.unlink(path)
    assert res["n_cohort_proceedings_2020_2024_adv_fav"] == 2, res
    assert res["appeals_cohort"]["respondent|2021"]["decided"] == 1
    assert res["appeals_cohort"]["government|2022"]["undecided"] == 1
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "bridge": res}, fh, indent=2)
    print("SELF-TEST PASS")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = bridge(args[0])
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps(res, indent=2)[:8000])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
