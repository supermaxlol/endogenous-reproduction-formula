#!/usr/bin/env python3
"""Post-remand linkage BRIDGE (counts/dictionary only; no modelling).

Purpose (follow-up to REAL_MEASUREMENT_GATE1_DIRECTION_EXPLORATORY.md):
the remand-vs-sustain direction coding was degenerate (Tier-A), and
any future confirmatory direction estimand would need new frozen
dictionary work BEFORE next-edition outcomes are touched — e.g.
remand -> relief on remand. This bridge sizes that linkage on the
November 2026 archive: can a within-3y remand (REM/BCR) be linked
via IDNCASE to a later IJ proceeding, and what are the subsequent
proceeding DEC_CODE classes? COUNTS ONLY: no extremity feature, no
correlations, no verdict. Linkability/base-rate sizing for a
possible future registration on a fresh edition; this bridge's
counts must not be quoted as effect evidence.

Frozen bridge protocol:
  * Cohort/appeals: successor module load_cohorts unchanged
    (2020-22 completions, November archive pin asserted in-workflow).
  * Remand set: appeals within3 & correction==1 & dec_code in
    {REM,BCR} (the Tier-A remand-type coding), per arm.
  * Linkage: stream full B_TblProceeding (RMV rows, any completion
    date); keep rows whose IDNCASE matches a remand case; linked
    proceeding = earliest with COMP_DATE strictly after the BIA
    decision date (DATBIADECISION).
  * Reported per arm: remands, distinct cases, linked (any / <=1y /
    <=3y of BIA decision), gap-day quartiles, subsequent DEC_CODE
    class counts (successor ADVERSE/FAVOURABLE sets vs other),
    subsequent DEC_CODE counter, same-judge / same-court shares.
  * Dictionary: DEC_CODE counter over all RMV proceeding rows.

Usage: eoir_postremand_bridge.py <nov.zip> <out.json>
       eoir_postremand_bridge.py --self-test <out.json>
"""
import csv
import hashlib
import io
import json
import os
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate1_successor_holdout as succ

csv.field_size_limit(min(sys.maxsize, 2**31 - 1))
REMAND_CODES = {"REM", "BCR"}


def load_case_proceedings(zip_path, case_set):
    kept = defaultdict(list)
    dec_counter = Counter()
    n_rmv = 0
    comp_min = comp_max = None
    with zipfile.ZipFile(zip_path) as zf:
        by_base = {i.filename.rsplit("/", 1)[-1]: i.filename
                   for i in zf.infolist()}
        with succ.open_text(zf, by_base["B_TblProceeding.csv"]) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            ci = succ.colmap(next(r))
            for row in r:
                def g(c, row=row):
                    i = ci.get(c)
                    return succ.clean(row[i]) if i is not None and i < len(row) else ""
                if g("CASE_TYPE").upper() != "RMV":
                    continue
                n_rmv += 1
                dec = g("DEC_CODE").upper()
                dec_counter[dec] += 1
                comp = succ.parse_iso(g("COMP_DATE"))
                if comp is not None:
                    comp_min = comp if comp_min is None else min(comp_min, comp)
                    comp_max = comp if comp_max is None else max(comp_max, comp)
                case = g("IDNCASE")
                if case in case_set and comp is not None:
                    kept[case].append({
                        "pid": g("IDNPROCEEDING"), "comp": comp, "dec": dec,
                        "judge": g("IJ_CODE"), "court": g("BASE_CITY_CODE")})
    for case in kept:
        kept[case].sort(key=lambda p: (p["comp"], p["pid"]))
    return kept, {"n_rmv_proceeding_rows": n_rmv,
                  "comp_date_min": comp_min, "comp_date_max": comp_max,
                  "dec_code_counter_all_rmv": dict(dec_counter)}


def pctiles(vals):
    if not vals:
        return None
    s = sorted(vals)
    def q(p):
        return s[min(len(s) - 1, max(0, int(round(p * (len(s) - 1)))))]
    return {"p25": q(0.25), "median": q(0.5), "p75": q(0.75)}


def bridge(zip_path):
    procs, appeals, info = succ.load_cohorts(zip_path)
    remands = [a for a in appeals if a["within3"] and a["correction"] == 1
               and a["dec_code"] in REMAND_CODES]
    case_set = {procs[a["proc_idx"]]["case"] for a in remands}
    kept, dictinfo = load_case_proceedings(zip_path, case_set)
    out_arms = {}
    for arm in ("respondent", "government"):
        rows = []
        for a in remands:
            if a["arm"] != arm:
                continue
            orig = procs[a["proc_idx"]]
            cand = [p for p in kept.get(orig["case"], [])
                    if p["comp"] > a["dec_date"]]
            linked = cand[0] if cand else None
            rec = {"linked": linked is not None}
            if linked:
                gap = (date.fromisoformat(linked["comp"])
                       - date.fromisoformat(a["dec_date"])).days
                rec.update({
                    "gap_days": gap,
                    "le_1y": linked["comp"] <= succ.add_years(a["dec_date"], 1),
                    "le_3y": linked["comp"] <= succ.add_years(a["dec_date"], 3),
                    "sub_dec": linked["dec"],
                    "sub_class": ("adverse" if linked["dec"] in succ.ADVERSE
                                  else "favourable" if linked["dec"] in succ.FAVOURABLE
                                  else "other"),
                    "same_judge": linked["judge"] == orig["judge"],
                    "same_court": linked["court"] == orig["court"],
                    "n_candidates": len(cand),
                })
            rows.append(rec)
        linked_rows = [r for r in rows if r["linked"]]
        out_arms[arm] = {
            "n_remands": len(rows),
            "n_distinct_cases": len({procs[a["proc_idx"]]["case"] for a in remands if a["arm"] == arm}),
            "n_linked_any": len(linked_rows),
            "n_linked_le_1y": sum(1 for r in linked_rows if r["le_1y"]),
            "n_linked_le_3y": sum(1 for r in linked_rows if r["le_3y"]),
            "gap_days_quartiles": pctiles([r["gap_days"] for r in linked_rows]),
            "subsequent_class_counts": dict(Counter(r["sub_class"] for r in linked_rows)),
            "subsequent_dec_code_counter": dict(Counter(r["sub_dec"] for r in linked_rows)),
            "n_same_judge": sum(1 for r in linked_rows if r["same_judge"]),
            "n_same_court": sum(1 for r in linked_rows if r["same_court"]),
            "candidates_per_remand_counter": dict(Counter(r.get("n_candidates", 0) for r in rows)),
        }
    return {"bridge": "post-remand linkage counts only; no modelling",
            "load_info": info, "dictionary": dictinfo,
            "n_remand_cases": len(case_set), "arms": out_arms}


def _tsv(rows):
    buf = io.StringIO()
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    for r in rows:
        w.writerow(r)
    return buf.getvalue()


def self_test(out_path):
    proc_hdr = ["IDNPROCEEDING", "IDNCASE", "COMP_DATE", "CASE_TYPE",
                "DEC_CODE", "IJ_CODE", "BASE_CITY_CODE", "CUSTODY",
                "ABSENTIA", "NAT", "LANG"]
    def prow(pid, case, comp, dec, judge, court):
        return [pid, case, comp, "RMV", dec, judge, court, "N", "N", "GT", "ES"]
    proc_rows = [proc_hdr,
                 prow("P1", "C1", "2021-03-01", "X", "J1", "ATL"),
                 prow("P2", "C1", "2022-06-01", "R", "J2", "ATL"),
                 prow("P3", "C2", "2021-04-01", "X", "J1", "BAL"),
                 prow("P4", "C2", "2021-09-01", "X", "J1", "BAL"),
                 prow("P5", "C3", "2021-05-01", "X", "J1", "BAL")]
    rep_hdr = ["STRATTYTYPE", "STRATTYLEVEL", "IDNCASE", "E_28_DATE"]
    app_hdr = ["STRAPPEALCATEGORY", "STRAPPEALTYPE", "STRFILEDBY",
               "IDNPROCEEDING", "DATAPPEALFILED", "STRBIADECISION",
               "DATBIADECISION"]
    def arow(pid, filed, code, decd):
        return ["IJ", "CASE APPEAL", "A", pid, filed, code, decd]
    app_rows = [app_hdr,
                arow("P1", "2021-03-20", "REM", "2022-01-15"),
                arow("P3", "2021-04-20", "REM", "2021-08-01"),
                arow("P5", "2021-05-20", "BCR", "2021-07-01")]
    zpath = out_path + ".zip"
    with zipfile.ZipFile(zpath, "w") as zf:
        zf.writestr("B_TblProceeding.csv", _tsv(proc_rows))
        zf.writestr("tbl_RepsAssigned.csv", _tsv([rep_hdr]))
        zf.writestr("tblAppeal.csv", _tsv(app_rows))
    res = bridge(zpath)
    r = res["arms"]["respondent"]
    assert r["n_remands"] == 3 and r["n_linked_any"] == 2, r
    assert r["subsequent_class_counts"] == {"favourable": 1, "adverse": 1}, r
    assert r["n_same_judge"] == 1 and r["n_same_court"] == 2, r
    assert res["arms"]["government"]["n_remands"] == 0
    assert res["dictionary"]["n_rmv_proceeding_rows"] == 5
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "respondent": r}, fh, indent=2)
    print("SELF-TEST PASS", r["n_linked_any"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = bridge(args[0])
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    res["successor_script_sha256"] = hashlib.sha256(
        open(succ.__file__, "rb").read()).hexdigest()
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False, default=str)
    print(json.dumps(res, indent=2, default=str)[:9000])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
