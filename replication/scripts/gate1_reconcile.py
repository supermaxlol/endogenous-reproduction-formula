#!/usr/bin/env python3
"""Gate 1 (EOIR contestability) primary-archive reconciliation — evidence only.

Reassembled-archive checks, with NO Family 1 outcome computed:
  * whole-zip SHA-256 (done by caller; recorded here from sys.argv)
  * central-directory member list (names, uncompressed/compressed sizes, CRC32)
  * Count.txt inside the archive, verbatim
  * for the six members used by the family: uncompressed SHA-256, CSV-record
    count (tab-delimited permissive read), header row
  * bridge-filter counts, exactly as registered in REAL_MEASUREMENT_GATE1_EOIR.md:
      proceedings: completion date 2015-01-01..2024-12-31, case types
        RMV/AOC/WHO/CFR/RFR/CSR -> September-archive bridge total 5,239,370
      appeals: filed date 2015-01-01..2025-12-31 -> 554,332
        (522,139 of those with a proceeding ID in the September archive)
Column names are auto-detected from each header (exact candidates first, then
substring rules); the detected columns are recorded in the JSON evidence.

Usage: gate1_reconcile.py <archive.zip> <out.json> [expected_sha256]
"""
import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from datetime import datetime

try:
    csv.field_size_limit(min(sys.maxsize, 2**31 - 1))
except OverflowError:
    csv.field_size_limit(2**31 - 1)

TARGETS = [
    "B_TblProceeding.csv",
    "tblAppeal.csv",
    "A_TblCase.csv",
    "tbl_RepsAssigned.csv",
    "B_TblProceedCharges.csv",
    "tbl_Court_Appln.csv",
    "tblLookUp_Appln.csv",
    "tbllookupCharges.csv",
    "tblLookupCaseType.csv",
]

PROC_TYPES = {"RMV", "AOC", "WHO", "CFR", "RFR", "CSR"}
PROC_RANGE = ("2015-01-01", "2024-12-31")
APPEAL_RANGE = ("2015-01-01", "2025-12-31")
SEPT_PROC_TOTAL = 5239370
SEPT_PROC_BY_TYPE = {"RMV": 4980170, "CFR": 183936, "WHO": 40971,
                     "RFR": 28945, "AOC": 5261, "CSR": 87}
SEPT_APPEAL_TOTAL = 554332
SEPT_APPEAL_WITH_PROC = 522139


def clean(v):
    if v is None:
        return ""
    return v.replace("\x00", "").strip()


def parse_date(s):
    s = clean(s)[:11]
    if not s:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d", "%m/%d/%y"):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            continue
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", s)
    return m.group(0) if m else None


def pick(header, exact, rules):
    upper = [h.upper().strip() for h in header]
    for name in exact:
        if name in upper:
            return upper.index(name), name
    for rule in rules:
        for i, h in enumerate(upper):
            if all(tok in h for tok in rule):
                return i, header[i]
    return None, None


def member_sha_and_lines(zf, name):
    h = hashlib.sha256()
    total = 0
    with zf.open(name) as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
            total += len(chunk)
    return h.hexdigest(), total


def open_text(zf, name):
    return io.TextIOWrapper(zf.open(name, "r"), encoding="utf-8",
                            errors="surrogateescape", newline="")


def count_records(zf, name):
    with open_text(zf, name) as fh:
        reader = csv.reader(fh, delimiter="\t", strict=False)
        header = next(reader, [])
        n = sum(1 for _ in reader)
    return header, n


def proceedings_bridge(zf, name):
    with open_text(zf, name) as fh:
        reader = csv.reader(fh, delimiter="\t", strict=False)
        header = next(reader, [])
        ci_date, date_name = pick(header, ["COMP_DATE", "COMPLETION_DATE"],
                                  [("COMP", "DATE")])
        ci_type, type_name = pick(header, ["CASE_TYPE", "CASETYPE"],
                                  [("CASE", "TYPE")])
        ci_pid, pid_name = pick(header,
                                ["IDNPROCEEDING", "IDNPROCEEDING_ID",
                                 "PROCEEDING_ID"],
                                [("PROCEED", "ID")])
        ci_case, case_name = pick(header, ["IDNCASE", "IDN_CASE", "CASE_ID"],
                                  [("CASE", "ID")])
        by_type = Counter()
        total = 0
        distinct_pid = set()
        case_ids = set()
        if ci_date is None or ci_type is None:
            return {"error": "COMP_DATE/CASE_TYPE column not detected",
                    "header": header}
        for row in reader:
            def get(i):
                return clean(row[i]) if i is not None and i < len(row) else ""
            d = parse_date(get(ci_date))
            t = get(ci_type).upper()
            if d is None or not (PROC_RANGE[0] <= d <= PROC_RANGE[1]):
                continue
            if t not in PROC_TYPES:
                continue
            total += 1
            by_type[t] += 1
            if ci_pid is not None:
                distinct_pid.add(get(ci_pid))
            if ci_case is not None:
                case_ids.add(get(ci_case))
        return {
            "columns": {"completion_date": date_name, "case_type": type_name,
                        "proceeding_id": pid_name, "case_id": case_name},
            "bridge_total": total,
            "by_type": dict(sorted(by_type.items())),
            "september_archive_total": SEPT_PROC_TOTAL,
            "september_archive_by_type": SEPT_PROC_BY_TYPE,
            "delta_vs_september_total": total - SEPT_PROC_TOTAL,
            "distinct_proceeding_ids_in_bridge": len(distinct_pid),
            "distinct_case_ids_in_bridge": len(case_ids),
        }


def appeals_bridge(zf, name):
    with open_text(zf, name) as fh:
        reader = csv.reader(fh, delimiter="\t", strict=False)
        header = next(reader, [])
        ci_date, date_name = pick(
            header,
            ["APPEAL_FILED_DATE", "DATE_FILED", "FILE_DATE", "APPEAL_DATE",
             "FILING_DATE", "DATEFILED"],
            [("FILE", "DATE"), ("FILED",)])
        ci_pid, pid_name = pick(header,
                                ["IDNPROCEEDING", "IDN_PROCEEDING",
                                 "PROCEEDING_ID"],
                                [("PROCEED",)])
        if ci_date is None:
            return {"error": "appeal filed-date column not detected",
                    "header": header}
        total = 0
        with_pid = 0
        if ci_pid is not None:
            widths = Counter()
        for row in reader:
            def get(i):
                return clean(row[i]) if i is not None and i < len(row) else ""
            d = parse_date(get(ci_date))
            if d is None or not (APPEAL_RANGE[0] <= d <= APPEAL_RANGE[1]):
                continue
            total += 1
            if ci_pid is not None and get(ci_pid):
                with_pid += 1
        return {
            "columns": {"filed_date": date_name, "proceeding_id": pid_name},
            "bridge_total": total,
            "with_proceeding_id": with_pid,
            "september_archive_total": SEPT_APPEAL_TOTAL,
            "september_archive_with_proceeding_id": SEPT_APPEAL_WITH_PROC,
            "delta_vs_september_total": total - SEPT_APPEAL_TOTAL,
            "delta_vs_september_with_proceeding_id":
                with_pid - SEPT_APPEAL_WITH_PROC,
        }


def main():
    zip_path, out_path = sys.argv[1], sys.argv[2]
    expected_sha = sys.argv[3] if len(sys.argv) > 3 else None
    evidence = {"archive": zip_path, "expected_sha256": expected_sha,
                "members": {}, "bridge": {}}

    with zipfile.ZipFile(zip_path) as zf:
        infos = zf.infolist()
        evidence["member_count"] = len(infos)
        evidence["member_listing"] = [
            {"name": i.filename, "uncompressed": i.file_size,
             "compressed": i.compress_size, "crc32": f"{i.CRC:08x}"}
            for i in infos
        ]
        by_base = {}
        for i in infos:
            by_base.setdefault(i.filename.rsplit("/", 1)[-1], i.filename)
        evidence["top_level_folders"] = sorted(
            {i.filename.split("/")[0] for i in infos if "/" in i.filename})

        count_name = by_base.get("Count.txt")
        if count_name:
            raw = zf.read(count_name)
            evidence["Count.txt"] = raw.decode("utf-8", "replace")

        readme_name = by_base.get("Readme.txt")
        if readme_name:
            txt = zf.read(readme_name).decode("utf-8", "replace")
            evidence["Readme_head"] = "\n".join(txt.splitlines()[:20])

        for base in TARGETS:
            full = by_base.get(base)
            if not full:
                evidence["members"][base] = {"error": "member not found"}
                continue
            print(f"[{base}] hashing...", flush=True)
            sha, usize = member_sha_and_lines(zf, full)
            print(f"[{base}] counting records...", flush=True)
            header, n = count_records(zf, full)
            evidence["members"][base] = {
                "member": full, "uncompressed_bytes": usize,
                "sha256": sha, "csv_records_excluding_header": n,
                "header": header,
            }
            # Incremental save: a later member must not lose earlier evidence.
            with open(out_path, "w", encoding="utf-8") as fh:
                json.dump(evidence, fh, indent=2, ensure_ascii=False)

        if "B_TblProceeding.csv" in by_base:
            print("[bridge] proceedings filter...", flush=True)
            evidence["bridge"]["proceedings"] = proceedings_bridge(
                zf, by_base["B_TblProceeding.csv"])
        if "tblAppeal.csv" in by_base:
            print("[bridge] appeals filter...", flush=True)
            evidence["bridge"]["appeals"] = appeals_bridge(
                zf, by_base["tblAppeal.csv"])

    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(evidence, fh, indent=2, ensure_ascii=False)
    print(json.dumps(evidence.get("bridge", {}), indent=2))
    print("WROTE", out_path)


if __name__ == "__main__":
    main()
