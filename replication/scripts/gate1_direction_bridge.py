#!/usr/bin/env python3
"""Gate 1 direction Tier-B BRIDGE (counts only -- no direction outcome).

Registration: formula repo REAL_MEASUREMENT_GATE1_DIRECTION_BRIDGE.md
(committed with this script's SHA-256 BEFORE this run). On the
November 2026 EOIR archive (pinned, hash asserted in-workflow):
  * 2023 RMV completion cohort (adverse {X,E,Z,V} / favourable
    {R,T,U}), appeals IJ Case Appeal filed 0-90d after completion,
    arms respondent (FiledBy=A on adverse) / government (I on
    favourable) -- successor cohort machinery unchanged.
  * Tier-B population: filed on/before 2023-12-01 (>=3y potential
    follow-up at the 2026-12-01 snapshot).
  * Counts by arm for the Tier-B population: filed, corrected
    within <=3y of filing (strBIADecision in {REM,SUS,BCR} and
    decision date <= add_years(filed,3), successor D1 coding),
    decided-not-corrected within 3y, decided after 3y, undecided
    at snapshot. NO direction split (REM vs SUS/BCR subgroups are
    never tabulated here), no extremity, no judge quantities.
Usage: gate1_direction_bridge.py <archive.zip> <out.json>
       gate1_direction_bridge.py --self-test <out.json>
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
CORRECTION_CODES = {"REM", "SUS", "BCR"}
TIERB_FILED_MAX = "2023-12-01"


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


def add_years(iso, years):
    """Shift an ISO date by whole years (Feb 29 -> Feb 28), successor rule."""
    y, m, d = int(iso[0:4]) + years, int(iso[5:7]), int(iso[8:10])
    try:
        return date(y, m, d).isoformat()
    except ValueError:  # Feb 29 -> Feb 28
        return date(y, m, 28).isoformat()


def open_text(zf, name):
    return io.TextIOWrapper(zf.open(name, "r"), encoding="utf-8",
                            errors="surrogateescape", newline="")


def colmap(header):
    return {h.upper().strip(): i for i, h in enumerate(header)}


def bridge(zip_path):
    out = {"members": {}, "tierb_2023_counts": {}}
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

        # proceedings: 2023 RMV completions only (Tier-B cohort)
        proc = {}
        counts_all = {}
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
                if comp is None or not ("2023-01-01" <= comp <= "2023-12-31"):
                    continue
                dec = g("DEC_CODE").upper()
                if dec in ADVERSE:
                    proc[g("IDNPROCEEDING")] = (comp, 1)
                elif dec in FAVOURABLE:
                    proc[g("IDNPROCEEDING")] = (comp, 0)
        out["n_cohort_proceedings_2023_adv_fav"] = len(proc)

        counts = {"respondent": Counter(), "government": Counter()}
        counts_unfiltered = {"respondent": Counter(), "government": Counter()}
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
                counts_unfiltered[arm]["filed"] += 1
                if filed > TIERB_FILED_MAX:
                    continue
                dec_date = parse_iso(g("DATBIADECISION"))
                code = g("STRBIADECISION").upper()
                decided = bool(dec_date) and bool(code)
                c = counts[arm]
                c["filed"] += 1
                if not decided:
                    c["undecided_snapshot"] += 1
                    c["not_decided_by_3y"] += 1
                elif dec_date <= add_years(filed, 3):
                    c["decided_within3y"] += 1
                    if code in CORRECTION_CODES:
                        c["corrected_within3y"] += 1
                    else:
                        c["decided_notcorr_within3y"] += 1
                else:
                    c["decided_after3y"] += 1
                    c["not_decided_by_3y"] += 1
        tierb = {}
        for arm in ("respondent", "government"):
            c = counts[arm]
            tierb[arm] = {
                **dict(c),
                "corrected_within3y_share_of_filed": (
                    c["corrected_within3y"] / c["filed"]) if c["filed"] else None,
                "decided_within3y_share_of_filed": (
                    c["decided_within3y"] / c["filed"]) if c["filed"] else None,
                "filed_unfiltered_2023cohort": counts_unfiltered[arm]["filed"],
            }
        out["tierb_2023_counts"] = tierb
    return out


def self_test(out_path):
    import tempfile, os
    proc_hdr = "IDNPROCEEDING\tIDNCASE\tCOMP_DATE\tCASE_TYPE\tDEC_CODE\n"
    prows = [("1", "1", "2023-03-04", "RMV", "X"),
             ("2", "2", "2023-01-01", "RMV", "R"),
             ("3", "3", "2022-01-01", "RMV", "X"),
             ("4", "4", "2023-11-01", "RMV", "X")]
    proc = proc_hdr + "".join("\t".join(r) + "\n" for r in prows)
    ap_hdr = ("idnProceeding\tstrAppealCategory\tstrAppealType\tdatAppealFiled\t"
              "strFiledBy\tdatBIADecision\tstrBIADecision\n")
    arows = [
        # respondent, corrected within 3y (boundary: exactly +3y)
        ("1", "IJ", "Case Appeal", "2023-06-01", "A", "2026-06-01", "REM"),
        # respondent, decided after 3y
        ("1", "IJ", "Case Appeal", "2023-06-01", "A", "2026-06-02", "REM"),
        # respondent, undecided
        ("1", "IJ", "Case Appeal", "2023-06-01", "A", "", ""),
        # respondent on proceeding 4, filed after Tier-B max (delta 44d)
        # -> counted unfiltered, excluded from Tier-B counts
        ("4", "IJ", "Case Appeal", "2023-12-15", "A", "2024-01-01", "REM"),
        # government, decided-not-corrected within 3y
        ("2", "IJ", "Case Appeal", "2023-02-01", "I", "2023-05-01", "DIS"),
    ]
    ap = ap_hdr + "".join("\t".join(r) + "\n" for r in arows)
    fd, path = tempfile.mkstemp(suffix=".zip"); os.close(fd)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("x/B_TblProceeding.csv", proc)
        z.writestr("x/tblAppeal.csv", ap)
        z.writestr("x/Count.txt", "B_TblProceeding\t3 rows copied.\n")
    res = bridge(path)
    os.unlink(path)
    assert res["n_cohort_proceedings_2023_adv_fav"] == 3, res
    r = res["tierb_2023_counts"]["respondent"]
    assert r["filed"] == 3 and r["corrected_within3y"] == 1, r
    assert r["decided_after3y"] == 1 and r["undecided_snapshot"] == 1, r
    assert r["not_decided_by_3y"] == 2, r
    assert r["filed_unfiltered_2023cohort"] == 4, r
    g = res["tierb_2023_counts"]["government"]
    assert g["decided_notcorr_within3y"] == 1, g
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
