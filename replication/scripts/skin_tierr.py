#!/usr/bin/env python3
"""Skin-R (Tier-R relaxed gate): published relative-accumulation midpoints.

Registration: formula repo PREREGISTRATION_RELAXED_GATES.md (S-R +
Amendment A1), frozen before this run. Adjacent quantity ONLY:
per-Keio-copy midpoint of the plotted 95% CI bar (ratio units,
mutant/WT) in Holden et al. 2023 supplement Fig. S2a (untreated
E. coli; tolC row index 6, acrB row index 1 of 50). Reproduces the
published summary the paper's CIs/asterisks refer to; NOT influx
rate, NOT paired traces. Panel Fig. S2b (+PAβN) descriptive.

Double extraction (bridge-gated, tolerance +-0.02 ratio units):
  A vector: PyMuPDF drawing geometry (CI bar strokes, red=Keio1,
    blue=Keio2) in supplement PDF p.11 (vector page).
  B raster: independent 300-dpi pixel measurement (colour masks,
    longest bar run per row band).
Shared axis calibration: tick-label glyph clusters below the panel
axis (values 0..6), linear fit; sanity-checked against the dashed
ratio-1 reference line (reported, not fitted).
Criterion: untreated mean(Keio1,Keio2 midpoints) > 1.5 for BOTH
tolC and acrB (raster primary), with A/B agreement <=0.02 on all
four midpoints; disagreement = bridge failure, no verdict.

Usage: skin_tierr.py <supplement.pdf> <out.json>
       skin_tierr.py --self-test <out.json>
       skin_tierr.py --debug-geometry <supplement.pdf> <out.json>
"""
import hashlib
import json
import sys

import numpy as np

PAGE_IDX = 10  # zero-based p.11 (Fig. S2)
DPI = 300
SCALE = DPI / 72.0
RED = (1.0, 0.0, 0.0)
BLUE = (0.0, 0.0, 1.0)
TARGET_ROWS = {"acrB": 1, "tolC": 6}  # 0-based from top, panel a/b rows
FLOOR = 1.5
TOL = 0.02


def find_panels(drawings):
    """Grey axis lines: vertical (height>200) and horizontal (width>80)."""
    grey = (0.7959105968475342, 0.7960174083709717, 0.7958800792694092)
    def is_grey(d):
        c = d.get("color")
        return c is not None and all(abs(c[i] - grey[i]) < 0.01 for i in range(3))
    verts = [d for d in drawings if is_grey(d)
             and (d["rect"].y1 - d["rect"].y0) > 200 and (d["rect"].x1 - d["rect"].x0) < 3]
    hors = [d for d in drawings if is_grey(d)
            and (d["rect"].x1 - d["rect"].x0) > 80 and (d["rect"].y1 - d["rect"].y0) < 3]
    panels = []
    for v in sorted(verts, key=lambda d: d["rect"].x0):
        left = v["rect"].x0; top = v["rect"].y0
        for h in hors:
            if abs(h["rect"].y0 - v["rect"].y1) < 3 and abs(h["rect"].x0 - left) < 3:
                panels.append({"left": float(left), "right": float(h["rect"].x1),
                               "top": float(top), "bottom": float(h["rect"].y0)})
                break
    panels.sort(key=lambda p: p["left"])
    return panels


def tick_fit_px(pix, panel):
    """pix: PIL-rendered numpy (H,W,3) at DPI. Returns (a,b) value=a+b*x_px,
    tick cluster centres (px), diagnostics. Tick labels 0..6 below axis."""
    H, W = pix.shape[:2]
    x0 = int((panel["left"] - 2) * SCALE); x1 = int((panel["right"] + 15) * SCALE)
    y0 = int((panel["bottom"] + 1) * SCALE); y1 = int((panel["bottom"] + 14) * SCALE)
    band = pix[max(y0, 0):min(y1, H), max(x0, 0):min(x1, W)]
    black = (band[:, :, 0] < 60) & (band[:, :, 1] < 60) & (band[:, :, 2] < 60)
    colhas = black.any(axis=0)
    clusters = []
    i = 0
    while i < len(colhas):
        if colhas[i]:
            j = i
            while j < len(colhas) and colhas[j]:
                j += 1
            clusters.append((i + j - 1) / 2.0 + max(x0, 0))
            i = j
        else:
            i += 1
    # merge clusters closer than 6 px (single digit fragments)
    merged = []
    for c in clusters:
        if merged and c - merged[-1][-1] < 6:
            merged[-1].append(c)
        else:
            merged.append([c])
    centres = [float(np.mean(m)) for m in merged]
    if len(centres) != 7:
        # fallback: take 7 widest-spaced? fail loudly with diagnostics
        return None, centres, {"n_tick_clusters": len(centres)}
    vals = np.arange(7, dtype=float)
    b, a = np.polyfit(np.array(centres), vals, 1)  # value = a + b*x  (polyfit returns [b,a])
    pred = a + b * np.array(centres)
    resid = float(np.max(np.abs(pred - vals)))
    return (float(a), float(b)), centres, {"n_tick_clusters": 7, "max_resid": resid}


def dashed_x_pt(drawings, panel):
    """Black dashed vertical line (dashes pattern) spanning panel height."""
    for d in drawings:
        r = d["rect"]
        if d.get("color") == (0.0, 0.0, 0.0) and (r.x1 - r.x0) < 1.5 \
                and (r.y1 - r.y0) > 200 and panel["left"] - 5 < r.x0 < panel["right"] + 5 \
                and d.get("dashes") not in (None, "[] 0"):
            return float(r.x0)
    return None


def row_bands(pix, panel):
    """Colour-mask row profile inside axes; contiguous bands separated by gaps."""
    x0 = int(panel["left"] * SCALE); x1 = int(panel["right"] * SCALE)
    y0 = int(panel["top"] * SCALE); y1 = int(panel["bottom"] * SCALE)
    sub = pix[y0:y1, x0:x1].astype(int)
    R, G, B = sub[:, :, 0], sub[:, :, 1], sub[:, :, 2]
    red = (R > G + 40) & (R > B + 40) & (R > 120)
    blue = (B > R + 40) & (B > G + 40) & (B > 120)
    prof = (red | blue).sum(axis=1)
    bands = []
    i = 0
    while i < len(prof):
        if prof[i] > 0:
            j = i
            while j < len(prof) and prof[j] > 0:
                j += 1
            bands.append((i + y0, j - 1 + y0))
            i = j
        else:
            i += 1
    # merge bands separated by <=2 px (bar antialias breaks)
    merged = []
    for bd in bands:
        if merged and bd[0] - merged[-1][1] <= 2:
            merged[-1] = (merged[-1][0], bd[1])
        else:
            merged.append(bd)
    return merged, red, blue, (x0, y0)


def raster_midpoint(pix, panel, band, colour):
    y0b, y1b = band
    x0 = int(panel["left"] * SCALE); x1 = int(panel["right"] * SCALE)
    sub = pix[max(y0b - 2, 0):y1b + 3, x0:x1].astype(int)
    R, G, B = sub[:, :, 0], sub[:, :, 1], sub[:, :, 2]
    if colour == "red":
        mask = (R > G + 40) & (R > B + 40) & (R > 120)
    else:
        mask = (B > R + 40) & (B > G + 40) & (B > 120)
    best = None
    for row in mask:
        idx = np.where(row)[0]
        if len(idx) == 0:
            continue
        # longest contiguous run
        brk = np.where(np.diff(idx) > 1)[0]
        starts = np.concatenate([[0], brk + 1]); ends = np.concatenate([brk, [len(idx) - 1]])
        k = int(np.argmax(ends - starts))
        run = (idx[starts[k]], idx[ends[k]])
        if best is None or run[1] - run[0] > best[1] - best[0]:
            best = run
    if best is None:
        return None
    return float((best[0] + best[1]) / 2.0 + x0)


def vector_midpoints_pt(drawings, panel, band_centres_pt):
    """For each target band centre (pt) + colour: widest horizontal stroke."""
    out = {}
    for name, centre_y in band_centres_pt.items():
        for colour, target in (("red", RED), ("blue", BLUE)):
            cands = []
            for d in drawings:
                if d.get("color") != target and d.get("fill") != target:
                    continue
                r = d["rect"]
                w = r.x1 - r.x0; h = r.y1 - r.y0
                if w < 4 or h > 2.5:
                    continue
                cy = (r.y0 + r.y1) / 2.0
                if abs(cy - centre_y) > 3.0:
                    continue
                if r.x0 < panel["left"] - 3 or r.x1 > panel["right"] + 3:
                    continue
                cands.append((w, (r.x0 + r.x1) / 2.0))
            if cands:
                cands.sort(reverse=True)
                out[f"{name}_{colour}"] = float(cands[0][1])
    return out


def extract(pdf_path, debug_only=False, page_idx=PAGE_IDX):
    import pymupdf
    doc = pymupdf.open(pdf_path)
    page = doc[page_idx]
    drawings = page.get_drawings()
    panels = find_panels(drawings)
    pix_obj = page.get_pixmap(dpi=DPI)
    pix = np.frombuffer(pix_obj.samples, dtype=np.uint8).reshape(
        pix_obj.height, pix_obj.width, pix_obj.n)
    if pix.shape[2] == 4:
        pix = pix[:, :, :3]
    result = {"n_panels_detected": len(panels), "panels": panels}
    if len(panels) < 2:
        result["error"] = "fewer than 2 panels detected"
        return result
    # panel a = first, panel b = second (left-to-right)
    panel_data = []
    for pi, panel in enumerate(panels[:2]):
        fit, centres, diag = tick_fit_px(pix, panel)
        bands, _r, _b, _o = row_bands(pix, panel)
        dx = dashed_x_pt(drawings, panel)
        dashed_val = None
        if fit and dx is not None:
            a, b = fit
            dashed_val = float(a + b * dx * SCALE)
        pd_ = {"panel_index": pi, "tick_diag": diag, "n_bands": len(bands),
               "tick_centres_px": centres, "dashed_x_pt": dx,
               "dashed_value_check": dashed_val, "fit": fit}
        if fit and len(bands) >= 50:
            a, b = fit
            band_centres_pt = {}
            for name, idx in TARGET_ROWS.items():
                band_centres_pt[name] = ((bands[idx][0] + bands[idx][1]) / 2.0) / SCALE
            vec = vector_midpoints_pt(drawings, panel, band_centres_pt)
            entry = {}
            for name in TARGET_ROWS:
                for colour in ("red", "blue"):
                    key = f"{name}_{colour}"
                    px = raster_midpoint(pix, panel, bands[TARGET_ROWS[name]], colour)
                    entry[key] = {
                        "raster_ratio": float(a + b * px) if px is not None else None,
                        "vector_ratio": float(a + b * vec[key] * SCALE) if key in vec else None,
                    }
            pd_["targets"] = entry
        panel_data.append(pd_)
    result["panel_data"] = panel_data
    if debug_only:
        # strip outcome-bearing midpoints
        result = json.loads(json.dumps(result, default=str))
        for pd_ in result.get("panel_data", []):
            pd_.pop("targets", None)
        return result
    # criterion on panel a (index 0)
    p0 = panel_data[0]
    if "targets" not in p0:
        result["error"] = "panel a targets unavailable"
        result["bridge_pass"] = False
        return result
    t = p0["targets"]
    def mean_ratio(name, field):
        v = [t[f"{name}_{c}"][field] for c in ("red", "blue")]
        return float(np.mean(v)) if all(x is not None for x in v) else None
    agree = {}
    ok_agree = True
    for name in TARGET_ROWS:
        for colour in ("red", "blue"):
            e = t[f"{name}_{colour}"]
            if e["raster_ratio"] is None or e["vector_ratio"] is None:
                agree[f"{name}_{colour}"] = None; ok_agree = False
            else:
                d = abs(e["raster_ratio"] - e["vector_ratio"])
                agree[f"{name}_{colour}"] = float(d)
                if d > TOL:
                    ok_agree = False
    tol_mean = mean_ratio("tolC", "raster_ratio")
    acrb_mean = mean_ratio("acrB", "raster_ratio")
    result.update({
        "bridge_tolerance_pass": bool(ok_agree),
        "agreement_absdiff": agree,
        "tolC_mean_ratio_untreated": tol_mean,
        "acrB_mean_ratio_untreated": acrb_mean,
        "criterion_pass": bool(ok_agree and tol_mean is not None and acrb_mean is not None
                               and tol_mean > FLOOR and acrb_mean > FLOOR),
        "floor": FLOOR, "tolerance": TOL,
    })
    return result


def self_test(out_path):
    import pymupdf
    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    grey = (0.796, 0.796, 0.796)
    # two panels side by side: a x[100,300], b x[320,520]; y [100,500]
    for (L, Rr) in ((100, 300), (320, 520)):
        page.draw_line(pymupdf.Point(L, 100), pymupdf.Point(L, 500), color=grey, width=1)
        page.draw_line(pymupdf.Point(L, 500), pymupdf.Point(Rr, 500), color=grey, width=1)
        # tick labels 0..6: value v at x = L + (v+0.5)/7*(Rr-L)
        for v in range(7):
            x = L + (v + 0.5) / 7.0 * (Rr - L)
            page.insert_text((x - 3, 515), str(v), fontsize=10, color=(0, 0, 0))
        # dashed at value 1
        dx = L + 1.5 / 7.0 * (Rr - L)
        page.draw_line(pymupdf.Point(dx, 100), pymupdf.Point(dx, 500),
                       color=(0, 0, 0), width=0.7, dashes="[2 2] 0")
    def val_to_x(L, Rr, v):
        return L + (v + 0.5) / 7.0 * (Rr - L)
    # 50 rows in panel a (y from 110 to 490 step 7.8) and panel b
    for pi, (L, Rr) in enumerate(((100, 300), (320, 520))):
        for i in range(50):
            y = 110 + i * (380 / 49.0)
            if i == 1:      # acrB
                red_v, blue_v = 3.0, 3.4
            elif i == 6:    # tolC
                red_v, blue_v = (1.2, 2.0) if pi == 0 else (1.0, 1.1)
            else:
                red_v, blue_v = 1.0, 1.05
            for v, col in ((red_v, (1, 0, 0)), (blue_v, (0, 0, 1))):
                w = 12 if i in (1, 6) else 5
                x0 = val_to_x(L, Rr, v) - w / 2; x1 = val_to_x(L, Rr, v) + w / 2
                page.draw_line(pymupdf.Point(x0, y), pymupdf.Point(x1, y), color=col, width=1.2)
                page.draw_circle(pymupdf.Point(val_to_x(L, Rr, v), y), 1.6, color=col, fill=col)
    path = out_path + ".pdf"
    doc.save(path)
    res = extract(path, page_idx=0)
    assert res.get("criterion_pass") is True, json.dumps(res, default=str)[:1500]
    assert abs(res["tolC_mean_ratio_untreated"] - 1.6) < 0.03, res["tolC_mean_ratio_untreated"]
    assert abs(res["acrB_mean_ratio_untreated"] - 3.2) < 0.03, res["acrB_mean_ratio_untreated"]
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS",
                   "tolC_mean": res["tolC_mean_ratio_untreated"],
                   "acrB_mean": res["acrB_mean_ratio_untreated"],
                   "agreement": res["agreement_absdiff"]}, fh)
    print("SELF-TEST PASS", res["tolC_mean_ratio_untreated"], res["acrB_mean_ratio_untreated"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    debug = False
    if args and args[0] == "--debug-geometry":
        debug = True; args = args[1:]
    res = extract(args[0], debug_only=debug)
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    res["pdf_sha256"] = hashlib.sha256(open(args[0], "rb").read()).hexdigest()
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2, default=str)
    if debug:
        print("DEBUG-GEOMETRY panels:", res.get("n_panels_detected"))
        for pd_ in res.get("panel_data", []):
            print(" panel", pd_["panel_index"], "bands:", pd_["n_bands"],
                  "tick_diag:", pd_["tick_diag"], "dashed_val:", pd_["dashed_value_check"])
    else:
        print("criterion_pass:", res.get("criterion_pass"),
              "bridge:", res.get("bridge_tolerance_pass"))
        print("tolC_mean:", res.get("tolC_mean_ratio_untreated"),
              "acrB_mean:", res.get("acrB_mean_ratio_untreated"))
        print("agreement:", res.get("agreement_absdiff"))
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
