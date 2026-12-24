#!/usr/bin/env python3
"""Range-extract named members from SEC FSDS quarterly zips.

Reads zip central directory via HTTP Range, then only the compressed
byte range of each requested member. Records URLs, bytes, hashes.
Usage: extract_members.py sub.txt 2023q1 2023q2 ...
       extract_members.py num.txt 2023q1 ...   (writes to data/)
For 2025q2 sub.txt the local archive from the bridge round is used if
present, and that fact is recorded.
"""
import hashlib, json, os, struct, sys, zlib
import requests

BASE = "https://www.sec.gov/files/dera/data/financial-statement-data-sets/{q}.zip"
HEADERS = {"User-Agent": "Shehzad Ahmed research shehzad@example.com",
           "Accept-Encoding": "identity"}
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
LOCAL_2025Q2 = os.path.expanduser(
    "~/workspace/empirical-design/real-measurement/data/sec_2025q2.zip")


def range_get(session, url, start, end):
    """Inclusive range. Returns (bytes, status, content_range)."""
    r = session.get(url, headers={**HEADERS, "Range": f"bytes={start}-{end}"},
                    timeout=120)
    r.raise_for_status()
    return r.content, r.status_code, r.headers.get("Content-Range")


def parse_central_directory(cd):
    entries = {}
    i = 0
    while i + 46 <= len(cd):
        sig = cd[i:i + 4]
        if sig != b"PK\x01\x02":
            break
        fields = struct.unpack("<HHHHHHIIIHHHHHII", cd[i + 4:i + 46])
        (ver_made, ver_need, flags, method, mtime, mdate, crc,
         csize, usize, nlen, elen, clen, disk, iattr, eattr,
         lhofs) = fields
        name = cd[i + 46:i + 46 + nlen].decode("utf-8", "replace")
        entries[name] = dict(method=method, crc=crc, csize=csize,
                             usize=usize, local_header_offset=lhofs,
                             flags=flags)
        i += 46 + nlen + elen + clen
    return entries


def extract_remote(session, quarter, member):
    url = BASE.format(q=quarter)
    # HEAD for size (fall back to tail range probe)
    head = session.head(url, headers=HEADERS, timeout=60)
    head.raise_for_status()
    total = int(head.headers["Content-Length"])
    transferred = 0
    # End of central directory record: last up to 64KiB+22
    tail_len = min(total, 65557)
    tail, status, cr = range_get(session, url, total - tail_len, total - 1)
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
    # Local header: 30 bytes + name + extra, then compressed data
    lh, status, _ = range_get(session, url, e["local_header_offset"],
                              e["local_header_offset"] + 29)
    transferred += len(lh)
    assert lh[:4] == b"PK\x03\x04"
    nlen, elen = struct.unpack("<HH", lh[26:30])
    data_start = e["local_header_offset"] + 30 + nlen + elen
    comp, status, _ = range_get(session, url, data_start,
                                data_start + e["csize"] - 1)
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


def extract_local_2025q2(member):
    import zipfile
    with zipfile.ZipFile(LOCAL_2025Q2) as z:
        info = z.getinfo(member)
        raw = z.read(member)
    return raw, dict(quarter="2025q2", member=member,
                     url=BASE.format(q="2025q2"),
                     archive_bytes=os.path.getsize(LOCAL_2025Q2),
                     bytes_transferred=0,
                     compressed_member_bytes=info.compress_size,
                     extracted_bytes=len(raw),
                     sha256=hashlib.sha256(raw).hexdigest(),
                     source="local-archive-from-bridge-round")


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
        if q == "2025q2" and member == "sub.txt" and os.path.exists(LOCAL_2025Q2):
            raw, rec = extract_local_2025q2(member)
        else:
            raw, rec = extract_remote(session, q, member)
        with open(out, "wb") as f:
            f.write(raw)
        rec["rows"] = raw.count(b"\n")  # incl header; adjusted in analysis
        rec["file"] = os.path.relpath(out, HERE)
        log = [r for r in log if not (r["quarter"] == q and r["member"] == member)]
        log.append(rec)
        print(q, member, "archive", rec["archive_bytes"],
              "transferred", rec["bytes_transferred"],
              "extracted", rec["extracted_bytes"],
              "sha256", rec["sha256"][:16], rec["source"], flush=True)
    json.dump(sorted(log, key=lambda r: (r["member"], r["quarter"])),
              open(log_path, "w"), indent=2)


if __name__ == "__main__":
    main()
