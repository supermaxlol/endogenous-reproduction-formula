#!/usr/bin/env python3
"""Parallel range-stream num.txt members (8 workers, 8MB chunks),
retaining linked-adsh rows with segments. Appends per quarter and
checkpoints the extraction log after each quarter."""
import hashlib, json, os, struct, sys, time, zlib
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import requests
from extract_members import BASE, HEADERS, parse_central_directory, range_get

HERE = os.path.dirname(os.path.abspath(__file__))
CHUNK = 8 * 1024 * 1024
WORKERS = 8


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
    quarters = sys.argv[1:]
    coh = pd.read_csv(os.path.join(HERE, "cohort101.csv"), dtype=str)
    linked = coh[coh["y"] == "1"]
    targets = set(linked["adsh"]) | set(linked["amend_adsh"])
    kept_path = os.path.join(HERE, "data", "num_linked_rows.tsv")
    log_path = os.path.join(HERE, "num_extraction_log.json")
    log = []
    if os.path.exists(log_path):
        try:
            log = json.load(open(log_path))
        except Exception:
            log = []
    session = requests.Session()
    for q in quarters:
        t0 = time.time()
        url = BASE.format(q=q)
        head = session.head(url, headers=HEADERS, timeout=60)
        head.raise_for_status()
        total = int(head.headers["Content-Length"])
        tail_len = min(total, 65557)
        tail, _, _ = range_get(session, url, total - tail_len, total - 1)
        transferred = len(tail)
        eocd = tail.rfind(b"PK\x05\x06")
        cd_size, cd_offset = struct.unpack("<II", tail[eocd + 12:eocd + 20])
        cd, _, _ = range_get(session, url, cd_offset, cd_offset + cd_size - 1)
        transferred += len(cd)
        e = parse_central_directory(cd)["num.txt"]
        lh, _, _ = range_get(session, url, e["local_header_offset"],
                             e["local_header_offset"] + 29)
        transferred += len(lh)
        nlen, elen = struct.unpack("<HH", lh[26:30])
        start = e["local_header_offset"] + 30 + nlen + elen
        end = start + e["csize"] - 1
        ranges = [(url, s, min(s + CHUNK - 1, end))
                  for s in range(start, end + 1, CHUNK)]
        chunks = {}
        with ThreadPoolExecutor(max_workers=WORKERS) as ex:
            for s, data in ex.map(fetch_chunk, ranges):
                chunks[s] = data
                transferred += len(data)
        comp = b"".join(chunks[s] for s in sorted(chunks))
        assert len(comp) == e["csize"]
        raw = zlib.decompress(comp, -15)
        assert len(raw) == e["usize"]
        assert zlib.crc32(raw) & 0xFFFFFFFF == e["crc"]
        sha = hashlib.sha256(raw).hexdigest()
        lines = raw.decode("utf-8", "replace").split("\n")
        header = lines[0].split("\t")
        kept = []
        scanned = 0
        for line in lines[1:]:
            if not line:
                continue
            scanned += 1
            adsh = line.split("\t", 1)[0]
            if adsh in targets:
                d = dict(zip(header, line.split("\t")))
                kept.append("\t".join([q, d.get("adsh", ""), d.get("tag", ""),
                                       d.get("version", ""), d.get("ddate", ""),
                                       d.get("qtrs", ""), d.get("uom", ""),
                                       d.get("segments", ""), d.get("coreg", ""),
                                       d.get("value", "")]))
        with open(kept_path, "a") as out:
            out.write("\n".join(kept) + "\n")
        rec = dict(quarter=q, member="num.txt", url=url,
                   archive_bytes=total, bytes_transferred=transferred,
                   compressed_member_bytes=e["csize"],
                   uncompressed_member_bytes=e["usize"],
                   sha256_full_decompressed_stream=sha,
                   rows_scanned=scanned, rows_kept=len(kept),
                   header=header, seconds=round(time.time() - t0, 1),
                   source="http-range-parallel-streamed-filtered")
        log = [r for r in log if r["quarter"] != q] + [rec]
        json.dump(sorted(log, key=lambda r: r["quarter"]),
                  open(log_path, "w"), indent=2)
        print(q, "csize", e["csize"], "scanned", scanned, "kept", len(kept),
              "sec", rec["seconds"], flush=True)


if __name__ == "__main__":
    main()
