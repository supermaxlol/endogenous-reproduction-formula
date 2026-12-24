#!/usr/bin/env python3
"""Range-stream num.txt members (Study 105), retaining only rows for
linked original / first-amendment adsh in the quarter each was filed.
Parallel chunk fetch (8 workers, 8MB), incremental decompression with
line filtering; full members are not stored. Adapted from Study 101."""
import hashlib, json, os, sys, time, zlib
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import requests
from extract_members import HEADERS, member_range, range_get

HERE = os.path.dirname(os.path.abspath(__file__))
CHUNK = 8 * 1024 * 1024
WORKERS = 8
KEPT_COLS = ["adsh", "tag", "version", "ddate", "qtrs", "uom",
             "segments", "coreg", "value"]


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


def main():
    coh = pd.read_csv(os.path.join(HERE, "cohort105.csv"), dtype=str)
    linked = coh[coh["y_amend"] == "1"]
    targets_by_q = {}
    for r in linked.itertuples():
        targets_by_q.setdefault(r.quarter, set()).add(r.adsh)
        targets_by_q.setdefault(r.amend_quarter, set()).add(r.amend_adsh)
    quarters = sys.argv[1:] or sorted(targets_by_q)
    kept_path = os.path.join(HERE, "data", "num_linked_rows.tsv")
    log_path = os.path.join(HERE, "num_extraction_log.json")
    log = []
    session = requests.Session()
    with open(kept_path, "w") as out:
        out.write("\t".join(["quarter"] + KEPT_COLS) + "\n")
        for q in quarters:
            t0 = time.time()
            targets = targets_by_q.get(q, set())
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
                    if adsh in targets:
                        parts = line.decode("utf-8", "replace").rstrip("\r").split("\t")
                        vals = [parts[i] if i < len(parts) else "" for i in col_idx]
                        out.write("\t".join([q] + vals) + "\n")
                        kept += 1
                        found.add(adsh)

            for s in sorted(chunks):
                process(decomp.decompress(chunks[s]))
            process(decomp.flush())
            if carry:
                process(b"\n")  # final line without trailing newline
            assert usize_seen == e["usize"], (usize_seen, e["usize"])
            assert crc & 0xFFFFFFFF == e["crc"], "CRC mismatch"
            rec = dict(quarter=q, member="num.txt", url=url,
                       archive_bytes=total, bytes_transferred=transferred,
                       compressed_member_bytes=e["csize"],
                       uncompressed_member_bytes=e["usize"],
                       sha256_full_decompressed_stream=sha.hexdigest(),
                       rows_scanned=scanned, rows_kept=kept,
                       target_adsh=int(len(targets)),
                       target_adsh_found=int(len(found)),
                       header=header, seconds=round(time.time() - t0, 1),
                       source="http-range-parallel-streamed-filtered")
            log.append(rec)
            json.dump(sorted(log, key=lambda r: r["quarter"]),
                      open(log_path, "w"), indent=2)
            print(q, "csize", e["csize"], "scanned", scanned, "kept", kept,
                  "targets", len(targets), "found", len(found),
                  "sec", rec["seconds"], flush=True)


if __name__ == "__main__":
    main()
