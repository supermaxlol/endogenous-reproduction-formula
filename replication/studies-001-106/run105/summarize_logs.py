#!/usr/bin/env python3
"""Print extraction-log tables for the results document (no outcomes)."""
import hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
sub = json.load(open(os.path.join(HERE, "extraction_log.json")))
print("SUB")
tot_a = tot_t = 0
for r in sorted(sub, key=lambda x: x["quarter"]):
    tot_a += r["archive_bytes"]; tot_t += r["bytes_transferred"]
    print(r["quarter"], r["archive_bytes"], r["bytes_transferred"],
          r["extracted_bytes"], r["rows_incl_header"] - 1, r["sha256"])
print("totals", tot_a, tot_t)
num_path = os.path.join(HERE, "num_extraction_log.json")
if os.path.exists(num_path):
    num = json.load(open(num_path))
    print("NUM")
    tot_t = tot_s = tot_k = 0
    for r in sorted(num, key=lambda x: x["quarter"]):
        tot_t += r["bytes_transferred"]; tot_s += r["rows_scanned"]; tot_k += r["rows_kept"]
        print(r["quarter"], r["compressed_member_bytes"], r["uncompressed_member_bytes"],
              r["bytes_transferred"], r["rows_scanned"], r["rows_kept"],
              r["target_adsh"], r["target_adsh_found"],
              r["sha256_full_decompressed_stream"], r["seconds"])
    print("totals transferred/scanned/kept", tot_t, tot_s, tot_k)
kept = os.path.join(HERE, "data", "num_linked_rows.tsv")
if os.path.exists(kept):
    h = hashlib.sha256(open(kept, "rb").read()).hexdigest()
    print("num_linked_rows.tsv bytes", os.path.getsize(kept), "sha256", h)
