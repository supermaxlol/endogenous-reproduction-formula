#!/usr/bin/env python3
"""Range-extract named members from SEC FSDS quarterly zips (retest 113).
Reads zip central directory via HTTP Range, then only the compressed
byte range of each requested member. Records URLs, bytes, hashes.
Usage: extract_members.py sub.txt 2021q3 2021q4 ...  (writes to data/)
Adapted from Study 101 extraction code; no local-archive shortcut."""
import hashlib, json, os, struct, sys, zlib
import requests

BASE = "https://www.sec.gov/files/dera/data/financial-statement-data-sets/{q}.zip"
HEADERS = {"User-Agent": "Shehzad Ahmed research shehzad@example.com",
           "Accept-Encoding": "identity"}
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


def range_get(session, url, start, end):
    r = session.get(url, headers={**HEADERS, "Range": f"bytes={start}-{end}"},
                    timeout=180)
    r.raise_for_status()
    return r.content, r.status_code, r.headers.get("Content-Range")


def parse_central_directory(cd):
    entries = {}
    i = 0
    while i + 46 <= len(cd):
        if cd[i:i + 4] != b"PK\x01\x02":
            break
        fields = struct.unpack("<HHHHHHIIIHHHHHII", cd[i + 4:i + 46])
        (ver_made, ver_need, flags, method, mtime, mdate, crc,
         csize, usize, nlen, elen, clen, disk, iattr, eattr, lhofs) = fields
        name = cd[i + 46:i + 46 + nlen].decode("utf-8", "replace")
        entries[name] = dict(method=method, crc=crc, csize=csize,
                             usize=usize, local_header_offset=lhofs,
                             flags=flags)
        i += 46 + nlen + elen + clen
    return entries


def member_range(session, quarter, member):
    """Locate member compressed byte range. Returns (url,total,transferred,entry,start,end)."""
    url = BASE.format(q=quarter)
    head = session.head(url, headers=HEADERS, timeout=60)
    head.raise_for_status()
    total = int(head.headers["Content-Length"])
    transferred = 0
    tail_len = min(total, 65557)
    tail, status, _ = range_get(session, url, total - tail_len, total - 1)
    transferred += len(tail)
    assert status == 206, f"range not honoured: {status}"
    eocd = tail.rfind(b"PK\x05\x06")
    assert eocd >= 0, "EOCD not found"
    cd_size, cd_offset = struct.unpack("<II", tail[eocd + 12:eocd + 20])
    cd, status, _ = range_get(session, url, cd_offset, cd_offset + cd_size - 1)
    transferred += len(cd)
    entries = parse_central_directory(cd)
    if member not in entries:
        raise KeyError(f"{member} not in {quarter}: {sorted(entries)}")
    e = entries[member]
    lh, status, _ = range_get(session, url, e["local_header_offset"],
                              e["local_header_offset"] + 29)
    transferred += len(lh)
    assert lh[:4] == b"PK\x03\x04"
    nlen, elen = struct.unpack("<HH", lh[26:30])
    start = e["local_header_offset"] + 30 + nlen + elen
    return url, total, transferred, e, start, start + e["csize"] - 1


def extract_remote(session, quarter, member):
    url, total, transferred, e, start, end = member_range(session, quarter, member)
    comp, status, _ = range_get(session, url, start, end)
    transferred += len(comp)
    assert len(comp) == e["csize"]
    if e["method"] == 8:
        raw = zlib.decompress(comp, -15)
    elif e["method"] == 0:
        raw = comp
    else:
        raise ValueError(f"compression method {e['method']}")
    assert len(raw) == e["usize"], (len(raw), e["usize"])
    assert zlib.crc32(raw) & 0xFFFFFFFF == e["crc"], "CRC mismatch"
    return raw, dict(quarter=quarter, member=member, url=url,
                     archive_bytes=total, bytes_transferred=transferred,
                     compressed_member_bytes=e["csize"],
                     extracted_bytes=len(raw),
                     sha256=hashlib.sha256(raw).hexdigest(),
                     source="http-range")


def main():
    member = sys.argv[1]
    quarters = sys.argv[2:]
    os.makedirs(DATA, exist_ok=True)
    log_path = os.path.join(HERE, "extraction_log.json")
    log = []
    if os.path.exists(log_path):
        log = json.load(open(log_path))
    session = requests.Session()
    for q in quarters:
        out = os.path.join(DATA, f"{q}_{member}")
        raw, rec = extract_remote(session, q, member)
        with open(out, "wb") as f:
            f.write(raw)
        rec["rows_incl_header"] = raw.count(b"\n")
        rec["file"] = os.path.relpath(out, HERE)
        log = [r for r in log if not (r["quarter"] == q and r["member"] == member)]
        log.append(rec)
        json.dump(sorted(log, key=lambda r: (r["member"], r["quarter"])),
                  open(log_path, "w"), indent=2)
        print(q, member, "archive", rec["archive_bytes"],
              "transferred", rec["bytes_transferred"],
              "extracted", rec["extracted_bytes"],
              "sha256", rec["sha256"][:16], flush=True)


if __name__ == "__main__":
    main()
