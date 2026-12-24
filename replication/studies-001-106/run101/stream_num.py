#!/usr/bin/env python3
"""Stream num.txt members via HTTP range chunks, retaining only rows for
linked original/amendment adsh values. Full member is never stored;
SHA-256 of the full decompressed stream is computed incrementally."""
import hashlib, json, os, struct, sys, time, zlib
import pandas as pd
import requests
from extract_members import BASE, HEADERS, parse_central_directory, range_get

HERE = os.path.dirname(os.path.abspath(__file__))
QUARTERS = ["2023q1", "2023q2", "2023q3", "2023q4",
            "2024q1", "2024q2", "2024q3", "2024q4"]
CHUNK = 16 * 1024 * 1024


def range_get_retry(session, url, start, end, tries=6):
    for i in range(tries):
        try:
            return range_get(session, url, start, end)
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(5 * (i + 1))


def main():
    coh = pd.read_csv(os.path.join(HERE, "cohort101.csv"), dtype=str)
    linked = coh[coh["y"] == "1"]
    targets = set(linked["adsh"]) | set(linked["amend_adsh"])
    print("target adsh:", len(targets), flush=True)
    session = requests.Session()
    kept_path = os.path.join(HERE, "data", "num_linked_rows.tsv")
    log = []
    quarters = sys.argv[1:] or QUARTERS
    append = bool(sys.argv[1:]) and os.path.exists(kept_path)
    with open(kept_path, "a" if append else "w") as out:
        if not append:
            out.write("quarter\tadsh\ttag\tversion\tddate\tqtrs\tuom\tsegments\tcoreg\tvalue\n")
        for q in quarters:
            t0 = time.time()
            url = BASE.format(q=q)
            head = session.head(url, headers=HEADERS, timeout=60)
            head.raise_for_status()
            total = int(head.headers["Content-Length"])
            tail_len = min(total, 65557)
            tail, status, _ = range_get_retry(session, url, total - tail_len, total - 1)
            transferred = len(tail)
            eocd = tail.rfind(b"PK\x05\x06")
            cd_size, cd_offset = struct.unpack("<II", tail[eocd + 12:eocd + 20])
            cd, _, _ = range_get_retry(session, url, cd_offset, cd_offset + cd_size - 1)
            transferred += len(cd)
            entries = parse_central_directory(cd)
            e = entries["num.txt"]
            lh, _, _ = range_get_retry(session, url, e["local_header_offset"],
                                 e["local_header_offset"] + 29)
            transferred += len(lh)
            nlen, elen = struct.unpack("<HH", lh[26:30])
            start = e["local_header_offset"] + 30 + nlen + elen
            end = start + e["csize"] - 1
            decomp = zlib.decompressobj(-15)
            sha = hashlib.sha256()
            buf = b""
            rows_scanned = 0
            rows_kept = 0
            header = None
            pos = start
            while pos <= end:
                chunk_end = min(pos + CHUNK - 1, end)
                comp, status, _ = range_get_retry(session, url, pos, chunk_end)
                transferred += len(comp)
                raw = decomp.decompress(comp)
                sha.update(raw)
                buf += raw
                lines = buf.split(b"\n")
                buf = lines.pop()
                for line in lines:
                    if header is None:
                        header = line.decode("utf-8", "replace").split("\t")
                        continue
                    if not line:
                        continue
                    rows_scanned += 1
                    adsh = line.split(b"\t", 1)[0].decode("utf-8", "replace")
                    if adsh in targets:
                        parts = line.decode("utf-8", "replace").split("\t")
                        d = dict(zip(header, parts))
                        out.write("\t".join([q, d.get("adsh", ""), d.get("tag", ""),
                                             d.get("version", ""), d.get("ddate", ""),
                                             d.get("qtrs", ""), d.get("uom", ""), d.get("segments", ""),
                                             d.get("coreg", ""), d.get("value", "")]) + "\n")
                        rows_kept += 1
                pos = chunk_end + 1
                print(q, "chunk to", chunk_end, "scanned", rows_scanned, "kept", rows_kept, flush=True)
                out.flush()
            raw = decomp.flush()
            sha.update(raw)
            rec = dict(quarter=q, member="num.txt", url=url,
                       archive_bytes=total, bytes_transferred=transferred,
                       compressed_member_bytes=e["csize"],
                       uncompressed_member_bytes=e["usize"],
                       sha256_full_decompressed_stream=sha.hexdigest(),
                       rows_scanned=rows_scanned, rows_kept=rows_kept,
                       header=header, seconds=round(time.time() - t0, 1),
                       source="http-range-streamed-filtered")
            log.append(rec)
            json.dump(log, open(os.path.join(HERE, "num_extraction_log.json"), "w"), indent=2)
            print(q, "csize", e["csize"], "usize", e["usize"],
                  "transferred", transferred, "scanned", rows_scanned,
                  "kept", rows_kept, "sec", rec["seconds"], flush=True)
    json.dump(log, open(os.path.join(HERE, "num_extraction_log.json"), "w"),
              indent=2)


if __name__ == "__main__":
    main()
