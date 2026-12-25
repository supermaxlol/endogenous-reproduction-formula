#!/usr/bin/env python3
"""Range-stream num.txt members (retest 113), retaining only the rows for the
original and first-amendment accession numbers in the quarter each was filed,
including the placebo-window amendments. Parallel chunk fetch, incremental
decompression with line filtering; full members are never stored.
Adapted from Study 105's stream_num.py."""
import hashlib, json, os, sys, time, zlib
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
from extract_members import HEADERS, member_range, range_get

CHUNK = 8 * 1024 * 1024
WORKERS = 8
KEPT_COLS = ["adsh", "tag", "version", "ddate", "qtrs", "uom",
             "segments", "coreg", "value"]
PLACEBO_COHORT = [f"{y}q{q}" for y in range(2012, 2019) for q in range(1, 5)]


def fetch_chunk(args):
    url, start, end = args
    for i in range(6):
        try:
            s = requests.Session()
            data, status, _ = range_get(s, url, start, end)
            assert len(data) == end - start + 1
            return start, data
        except Exception:
            if i == 5:
                raise
            time.sleep(5 * (i + 1))


def targets():
    coh = pd.read_csv(os.path.join(HERE, "cohort113.csv"), dtype=str)
    by_q = {}
    linked = coh[coh["y_amend"] == "1"]
    for r in linked.itertuples():
        by_q.setdefault(r.quarter, set()).add(r.adsh)
        by_q.setdefault(r.amend_quarter, set()).add(r.amend_adsh)
    pl = coh[(coh["y_amend_placebo"] == "1") & (coh["quarter"].isin(PLACEBO_COHORT))]
    for r in pl.itertuples():
        by_q.setdefault(r.quarter, set()).add(r.adsh)
        by_q.setdefault(r.pl_amend_quarter, set()).add(r.pl_amend_adsh)
    by_q.pop("nan", None)
    return {k: v for k, v in by_q.items() if isinstance(k, str) and k != "nan"}


def main():
    targets_by_q = targets()
    quarters = sys.argv[1:] or sorted(targets_by_q)
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    kept_path = os.path.join(HERE, "data", "num_linked_rows.tsv")
    log_path = os.path.join(HERE, "num_extraction_log.json")
    log = json.load(open(log_path)) if os.path.exists(log_path) else []
    done = {r["quarter"] for r in log}
    session = requests.Session()
    mode = "a" if os.path.exists(kept_path) and done else "w"
    with open(kept_path, mode) as out:
        if mode == "w":
            out.write("\t".join(["quarter"] + KEPT_COLS) + "\n")
        for q in quarters:
            if q in done:
                print(q, "already done, skipped", flush=True)
                continue
            t0 = time.time()
            tset = targets_by_q.get(q, set())
            url, total, transferred, e, start, end = member_range(session, q, "num.txt")
            assert e["method"] == 8, f"method {e['method']}"
            ranges = [(url, s, min(s + CHUNK - 1, end))
                      for s in range(start, end + 1, CHUNK)]
            chunks = {}
            with ThreadPoolExecutor(max_workers=WORKERS) as ex:
                for s, data in ex.map(fetch_chunk, ranges):
                    chunks[s] = data
                    transferred += len(data)
            assert sum(len(c) for c in chunks.values()) == e["csize"]
            decomp = zlib.decompressobj(-15)
            sha = hashlib.sha256()
            crc = 0
            usize_seen = 0
            header = None
            col_idx = None
            scanned = 0
            kept = 0
            found = set()
            carry = b""

            def process(raw_bytes):
                nonlocal header, col_idx, scanned, kept, carry, crc, usize_seen
                sha.update(raw_bytes)
                crc = zlib.crc32(raw_bytes, crc)
                usize_seen += len(raw_bytes)
                buf = carry + raw_bytes
                lines = buf.split(b"\n")
                carry = lines.pop()
                for line in lines:
                    if header is None:
                        header = line.decode("utf-8", "replace").rstrip("\r").split("\t")
                        col_idx = [header.index(c) for c in KEPT_COLS]
                        continue
                    if not line:
                        continue
                    scanned += 1
                    adsh = line.split(b"\t", 1)[0].decode("utf-8", "replace")
                    if adsh in tset:
                        parts = line.decode("utf-8", "replace").rstrip("\r").split("\t")
                        vals = [parts[i] if i < len(parts) else "" for i in col_idx]
                        out.write("\t".join([q] + vals) + "\n")
                        kept += 1
                        found.add(adsh)

            for s in sorted(chunks):
                process(decomp.decompress(chunks[s]))
            process(decomp.flush())
            if carry:
                process(b"\n")
            assert usize_seen == e["usize"], (usize_seen, e["usize"])
            assert crc & 0xFFFFFFFF == e["crc"], "CRC mismatch"
            out.flush()
            rec = dict(quarter=q, member="num.txt", url=url,
                       archive_bytes=total, bytes_transferred=transferred,
                       compressed_member_bytes=e["csize"],
                       uncompressed_member_bytes=e["usize"],
                       sha256_full_decompressed_stream=sha.hexdigest(),
                       rows_scanned=scanned, rows_kept=kept,
                       target_adsh=int(len(tset)),
                       target_adsh_found=int(len(found)),
                       header=header, seconds=round(time.time() - t0, 1),
                       source="http-range-parallel-streamed-filtered")
            log.append(rec)
            json.dump(sorted(log, key=lambda r: r["quarter"]),
                      open(log_path, "w"), indent=2)
            print(q, "csize", e["csize"], "scanned", scanned, "kept", kept,
                  "targets", len(tset), "found", len(found),
                  "sec", rec["seconds"], flush=True)


if __name__ == "__main__":
    main()
