#!/usr/bin/env python3
"""Skin-R2 (Tier-R): Wang-Kan 2021 Fig. S3 Panel A-right digitization.

Registration: formula repo PREREGISTRATION_RELAXED_GATES.md (S-R2),
frozen before this run; S-R (Holden Fig. S2) bridge failure disclosed
there and in EMPIRICAL_RESULTS_TIER_R.md. Adjacent quantity ONLY:
published per-strain mean fold-change line for Hoechst accumulation
(Delta-acrB vs WT), reproduced by two independent graphical
elements: (A) the plotted mean line position, (B) the mean of the
replicate-point centroids. Not influx rate, not paired traces.

Frozen protocol:
  * Substrate: mBio.00109-21-sf003.tif (5646x4592), Panel A-right.
  * Axes: long dark vertical/horizontal line clusters; Panel
    A-right = vertical axis in [0.52W,0.78W], horizontal axis in
    top half. Calibration: 6 y-axis tick marks (short dark strokes
    left of axis) for fold values [-0.5,0,0.5,1.0,1.5,2.0],
    linear fit fold(y_px).
  * Colour masks (dominance): blue=WT, green=Delta-acrB, red=D408A.
  * (A) line: row-profile maximum of the colour mask in a window
    around the strain column centre -> line y -> fold.
  * (B) points: connected components of the colour mask in the
    same window (area threshold scaled by (W/5646)^2, min 30 px),
    excluding the wide line component (width > 0.05W); mean of
    component centroid y -> fold.
  * Agreement gate: |A-B| <= 0.05 fold units for Delta-acrB and WT.
  * Criterion: Delta-acrB line fold > +0.25 AND agreement passes.
  * Secondary (descriptive, no verdict): Panel A-left endpoint
    (rightmost 8% of time axis, median curve y per colour,
    green/blue AU ratio) if axes detected.

Usage: skin2_tierr.py <sf003.tif> <out.json>
       skin2_tierr.py --self-test <out.json>
"""
import hashlib
import json
import sys
from collections import deque

import numpy as np

FLOOR = 0.25
AGREE_TOL = 0.05
TICK_VALS = [2.0, 1.5, 1.0, 0.5, 0.0, -0.5]  # top -> bottom


def clusters_from_bool(arr, gap=3):
    idx = np.where(arr)[0]
    if len(idx) == 0:
        return []
    out = [[int(idx[0])]]
    for v in idx[1:]:
        if v - out[-1][-1] <= gap:
            out[-1].append(int(v))
        else:
            out.append([int(v)])
    return [(float(np.mean(c)), c[0], c[-1]) for c in out]


def _longest_run(col):
    idx = np.where(col)[0]
    if len(idx) == 0:
        return 0
    brk = np.where(np.diff(idx) > 1)[0]
    starts = np.concatenate([[0], brk + 1]); ends = np.concatenate([brk, [len(idx) - 1]])
    return int((idx[ends] - idx[starts]).max()) + 1


def find_axes(dark):
    """Panel A-right y-axis = column cluster with a long CONTINUOUS
    dark run in the top half (Amendment A3: column-sum mistakenly
    selected the rotated title-text column)."""
    H, W = dark.shape
    topH = int(H * 0.48)
    min_run = int(0.17 * H)
    cand_cols = []
    for x in range(int(W * 0.50), int(W * 0.80)):
        if _longest_run(dark[:topH, x]) >= min_run:
            cand_cols.append(x)
    vcols = clusters_from_bool(np.isin(np.arange(W), cand_cols), gap=4) if cand_cols else []
    panels = [{"vx": c[0], "vx_lo": float(c[1]), "vx_hi": float(c[2])} for c in vcols]
    return panels, vcols, []


def tick_fit(dark, vx, W, vx_lo=None, y_range=None):
    """Tick rows = dark runs touching the axis and extending left.
    (A2: label glyphs do not touch it. A3: axis from longest-run
    finder; tick marks protrude ~29px left of the true axis.
    A4: search restricted to the matched Panel-A axis segment —
    Panel B shares the axis column and polluted the count.)"""
    H = dark.shape[0]
    x_axis_left = int(vx_lo) if vx_lo is not None else int(vx) - 3
    min_run = max(10, int(0.0018 * W))
    y_lo, y_hi = y_range if y_range else (0, int(H * 0.48))
    tick_rows = []
    for y in range(int(y_lo), int(y_hi)):
        x = x_axis_left - 1
        if x < 0 or not dark[y, x]:
            continue
        run = 0
        while x - run - 1 >= 0 and dark[y, x - run - 1] and run < 4 * min_run:
            run += 1
        if run >= min_run:
            tick_rows.append(y)
    if not tick_rows:
        return None, []
    clusters = clusters_from_bool(np.isin(np.arange(H), tick_rows), gap=max(3, int(0.001 * W)))
    ticks = [c for c in clusters if (c[2] - c[1]) < 0.01 * H]
    if len(ticks) != 6:
        return None, [c[0] for c in ticks]
    ys = np.array([c[0] for c in ticks])  # top->bottom
    vals = np.array(TICK_VALS)
    b, a = np.polyfit(ys, vals, 1)
    return (float(a), float(b)), [float(y) for y in ys]


def colour_masks(arr):
    R = arr[:, :, 0].astype(int); G = arr[:, :, 1].astype(int); B = arr[:, :, 2].astype(int)
    return {
        "blue": (B > R + 40) & (B > G + 40) & (B > 100),
        "green": (G > R + 40) & (G > B + 40) & (G > 100),
        "red": (R > G + 40) & (R > B + 40) & (R > 100),
    }


def components(mask):
    """BFS connected components (4-conn) on boolean crop. Returns list of dicts."""
    H, W = mask.shape
    seen = np.zeros_like(mask)
    comps = []
    ys, xs = np.where(mask)
    pts = set(zip(ys.tolist(), xs.tolist()))
    while pts:
        start = pts.pop()
        q = deque([start]); pts.discard(start)
        sx = sy = 0.0; n = 0; minx = maxx = start[1]; miny = maxy = start[0]
        while q:
            y, x = q.popleft()
            sx += x; sy += y; n += 1
            minx = min(minx, x); maxx = max(maxx, x)
            miny = min(miny, y); maxy = max(maxy, y)
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if (ny, nx) in pts:
                    pts.discard((ny, nx)); q.append((ny, nx))
        comps.append({"n": n, "cy": sy / n, "cx": sx / n,
                      "w": maxx - minx + 1, "h": maxy - miny + 1})
    return comps


def strain_estimates(arr, vx, hy_bottom, fit):
    H, W = arr.shape[:2]
    a, b = fit
    def fold(y_px):
        return float(a + b * y_px)
    masks = colour_masks(arr)
    # y window: from tick top (fold 2.0 y) minus margin to bottom axis
    y_top = int(H * 0.02); y_bot = int(hy_bottom + 4)
    out = {}
    scale2 = (W / 5646.0) ** 2
    area_min = max(30, int(150 * scale2))
    for name, mask in masks.items():
        sub = mask[y_top:y_bot, int(vx):]
        if sub.sum() == 0:
            out[name] = {"error": "no pixels"}
            continue
        colprof = sub.sum(axis=0)
        cols = np.where(colprof > 0)[0]
        cx_local = float(np.median(np.where(colprof > 0)[0])) if len(cols) else 0
        # column centre from pixel x median (robust): use weighted median approx via mean of extremes of dense region
        dense = np.where(colprof > 0.02 * colprof.max())[0]
        cx_local = float(np.median(dense)) if len(dense) else cx_local
        halfw = int(W * 0.09)
        wx0 = max(int(cx_local - halfw), 0); wx1 = min(int(cx_local + halfw), sub.shape[1])
        win = sub[:, wx0:wx1]
        rowprof = win.sum(axis=1)
        if rowprof.max() == 0:
            out[name] = {"error": "empty window"}
            continue
        strong = np.where(rowprof >= 0.7 * rowprof.max())[0]
        line_y = float(np.median(strong)) + y_top
        # points: components in window crop
        comps = components(win)
        pts = [c for c in comps if c["n"] >= area_min and c["w"] <= 0.05 * W]
        pts_fold = [fold(c["cy"] + y_top) for c in pts]
        out[name] = {
            "line_fold": fold(line_y),
            "points_mean_fold": float(np.mean(pts_fold)) if pts_fold else None,
            "n_point_components": len(pts),
            "col_centre_x_px": float(cx_local + vx),
        }
    return out


def analyse(tif_path):
    from PIL import Image
    im = Image.open(tif_path).convert("RGB")
    arr = np.asarray(im).astype(int)
    H, W = arr.shape[:2]
    dark = (arr[:, :, 0] < 70) & (arr[:, :, 1] < 70) & (arr[:, :, 2] < 70)
    panels, vcols, hrows = find_axes(dark)
    # Panel A-right: vertical axis centre in [0.52W, 0.78W]
    cand = [p for p in panels if 0.52 * W <= p["vx"] <= 0.78 * W]
    if not cand:
        return {"error": "Panel A-right axes not found",
                "diag": {"vcols": vcols, "hrows": hrows}}
    panel = sorted(cand, key=lambda p: abs(p["vx"] - 0.60 * W))[0]
    # axis left edge = first col of the matching vertical cluster
    vx_lo = panel["vx"]
    for (cx, clo, _chi) in vcols:
        if abs(cx - panel["vx"]) < 2:
            vx_lo = float(clo)
            break
    # matched axis segment: longest dark run in the axis centre column (top half)
    ax_col = dark[:int(H * 0.48), int(round(panel["vx"]))]
    idx = np.where(ax_col)[0]
    seg_top, seg_bot = 0, int(H * 0.48)
    if len(idx):
        brk = np.where(np.diff(idx) > 3)[0]
        starts = np.concatenate([[0], brk + 1]); ends = np.concatenate([brk, [len(idx) - 1]])
        k = int(np.argmax(idx[ends] - idx[starts]))
        seg_top, seg_bot = int(idx[starts[k]]), int(idx[ends[k]])
    fit, tick_ys = tick_fit(dark, panel["vx"], W, vx_lo=vx_lo,
                            y_range=(max(seg_top - 5, 0), seg_bot + 6))
    if fit is None:
        return {"error": "tick calibration failed", "tick_ys": tick_ys,
                "panel": panel}
    hy_bottom = float(tick_ys[-1]) + 0.005 * H  # lowest tick (-0.5) ~ axis bottom
    est = strain_estimates(arr, panel["vx"], hy_bottom, fit)
    agree = {}
    ok = True
    for name in ("blue", "green"):
        e = est.get(name, {})
        if e.get("line_fold") is None or e.get("points_mean_fold") is None:
            agree[name] = None; ok = False
        else:
            d = abs(e["line_fold"] - e["points_mean_fold"])
            agree[name] = float(d)
            if d > AGREE_TOL:
                ok = False
    green = est.get("green", {})
    crit = bool(ok and green.get("line_fold") is not None and green["line_fold"] > FLOOR)
    return {
        "panel_vx": panel["vx"], "panel_bottom_y": hy_bottom,
        "tick_ys": tick_ys, "fit_ab": fit,
        "strains": est,
        "agreement_absdiff": agree,
        "agreement_pass": bool(ok),
        "delta_acrB_line_fold": green.get("line_fold"),
        "criterion_pass": crit,
        "floor": FLOOR, "agree_tol": AGREE_TOL,
        "image_size": [int(W), int(H)],
    }


def self_test(out_path):
    from PIL import Image, ImageDraw
    W, H = 2000, 1600
    im = Image.new("RGB", (W, H), "white")
    dr = ImageDraw.Draw(im)
    vx, bottom, top = 1150, 700, 180
    # axes
    dr.line([(vx, top - 20), (vx, bottom)], fill=(0, 0, 0), width=3)
    dr.line([(vx, bottom), (vx + 700, bottom)], fill=(0, 0, 0), width=3)
    def fy(fold):
        return bottom - (fold + 0.5) / 2.5 * (bottom - top)
    for v in (-0.5, 0.0, 0.5, 1.0, 1.5, 2.0):
        y = fy(v)
        dr.line([(vx - 14, y), (vx - 1, y)], fill=(0, 0, 0), width=3)
    # dotted zero line (dark dashes) y=fy(0)
    y0 = fy(0.0)
    for x in range(vx + 5, vx + 690, 16):
        dr.line([(x, y0), (x + 7, y0)], fill=(0, 0, 0), width=2)
    strains = {
        "blue": (1150 + 180, 0.03, [-0.08, 0.02, 0.05, 0.12], (0, 0, 255)),
        "green": (1150 + 420, 0.47, [0.32, 0.40, 0.54, 0.62], (0, 180, 0)),
        "red": (1150 + 660, 0.85, [0.30, 0.65, 1.05, 1.40], (255, 0, 0)),
    }
    for name, (cx, linef, pts, col) in strains.items():
        ly = fy(linef)
        dr.line([(cx - 90, ly), (cx + 90, ly)], fill=col, width=4)
        for i, pf in enumerate(pts):
            py = fy(pf); px = cx + (i - 1.5) * 18
            if name == "green":
                dr.polygon([(px, py - 9), (px - 8, py + 7), (px + 8, py + 7)], outline=col, width=3)
            elif name == "red":
                dr.rectangle([px - 7, py - 7, px + 7, py + 7], fill=col)
            else:
                dr.ellipse([px - 7, py - 7, px + 7, py + 7], fill=col)
    path = out_path + ".tif"
    im.save(path)
    res = analyse(path)
    assert res.get("criterion_pass") is True, json.dumps(res, default=str)[:1500]
    assert abs(res["delta_acrB_line_fold"] - 0.47) < 0.04, res["delta_acrB_line_fold"]
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS",
                   "delta_acrB_line_fold": res["delta_acrB_line_fold"],
                   "agreement": res["agreement_absdiff"]}, fh)
    print("SELF-TEST PASS", res["delta_acrB_line_fold"], res["agreement_absdiff"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    res["tif_sha256"] = hashlib.sha256(open(args[0], "rb").read()).hexdigest()
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2, default=str)
    print("criterion_pass:", res.get("criterion_pass"),
          "delta_acrB_line_fold:", res.get("delta_acrB_line_fold"))
    print("agreement:", res.get("agreement_absdiff"), "pass:", res.get("agreement_pass"))
    print("strains:", json.dumps(res.get("strains"), default=str)[:1200])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
