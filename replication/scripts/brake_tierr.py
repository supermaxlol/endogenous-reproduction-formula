#!/usr/bin/env python3
"""Brake-R (Tier-R): Clausznitzer 2010 Fig.1 FRET asymmetry digitization.

Registration: formula repo PREREGISTRATION_RELAXED_GATES.md (B-R +
operationalization), frozen before this run. Adjacent quantity
ONLY: published mean response amplitudes, addition vs removal,
at ambient MeAsp 0.5/2 mM. No recovery outcome; Brake prediction
gate remains closed.

Frozen protocol:
  * Substrate: PLOS type=large PNG of Fig.1 (971x770).
  * Calibration: y inside-ticks (7, values 3..0) linear fit;
    x decade major ticks (6, 10^-4..10^1) by regular-spacing
    selection, log10-linear fit. Failure -> bridge failure.
  * Symbols: open circles = addition, filled discs = removal.
    Method A: disc/ring template matching (local maxima, NMS),
    centre refined by darkness-weighted centroid (13x13, iterated).
    Method B (estimator variant, same pixels): darkness-weighted
    centroid in 17x17 window around A centre.
    Agreement gate: >=90% symbols within +-0.15 activity and
    +-0.10 dex; median |dActivity| reported.
  * Inset-panel symbols excluded (detected inset rectangle).
  * Curves: nearest-neighbour chaining in (log10 dc, activity),
    4 tracks per class; ambient rank by ordering at dc=0.1 mM.
  * Pairs (ambient ranks 2,3 = 0.5/2 mM): removal symbol dc>=0.1
    paired to nearest same-rank addition within 0.15 dex;
    r=(1-A_rem)/(A_add-1) if A_add>1.05 and A_rem<0.95.
  * Criterion: median r < 1 (with agreement gate passing and
    exactly 4 tracks per class).

Usage: brake_tierr.py <fig1.png> <out.json>
       brake_tierr.py --self-test <out.json>
"""
import hashlib
import json
import sys

import numpy as np

Y_VALS = [3.0, 2.5, 2.0, 1.5, 1.0, 0.5, 0.0]  # top->bottom


def clusters(rows, gap=4):
    out = []
    for v in rows:
        if out and v - out[-1][-1] <= gap:
            out[-1].append(int(v))
        else:
            out.append([int(v)])
    return [(float(np.mean(c)), c[0], c[-1]) for c in out]


def find_box(dark):
    H, W = dark.shape
    rows = np.where(dark.sum(axis=1) > 0.7 * W)[0]
    cols = np.where(dark.sum(axis=0) > 0.65 * H)[0]
    if len(rows) < 2 or len(cols) < 2:
        return None
    return {"left": int(cols.min()), "right": int(cols.max()),
            "top": int(rows.min()), "bottom": int(rows.max())}


def calibrate(grey, dark, box):
    H, W = grey.shape
    L, R, T, B = box["left"], box["right"], box["top"], box["bottom"]
    # y ticks: rightward runs from left spine
    tick_rows = []
    for y in range(T, B + 1):
        run = 0
        while L + 1 + run < W and dark[y, L + 1 + run] and run < 40:
            run += 1
        if run >= 6:
            tick_rows.append(y)
    ycl_all = [c[0] for c in clusters(tick_rows, gap=4)]
    # select 7-term arithmetic progression (inset border adds a spurious cluster)
    best_y = None
    for i0 in range(len(ycl_all)):
        for i1 in range(i0 + 1, len(ycl_all)):
            step = (ycl_all[i1] - ycl_all[i0]) / (i1 - i0)
            if not (60 < step < 200):
                continue
            pred = [ycl_all[i0] + k * step for k in range(7)]
            matched = []
            ok = True
            for p in pred:
                near = [c for c in ycl_all if abs(c - p) <= 6]
                if not near:
                    ok = False; break
                matched.append(min(near, key=lambda c: abs(c - p)))
            if ok and len(set(matched)) == 7:
                resid = float(np.max(np.abs(np.array(matched) - np.array(pred))))
                if best_y is None or resid < best_y[0]:
                    best_y = (resid, matched)
    if best_y is None:
        return None, {"y_tick_clusters": ycl_all}
    ys = np.array(best_y[1])
    b_y, a_y = np.polyfit(ys, np.array(Y_VALS), 1)
    # x majors: upward runs from bottom spine, run>=9
    cand = []
    for x in range(L, R + 1):
        run = 0
        while B - 1 - run >= 0 and dark[B - 1 - run, x] and run < 40:
            run += 1
        if run >= 9:
            cand.append(x)
    xcl = [c[0] for c in clusters(cand, gap=4)]
    # RANSAC arithmetic progression: 6 majors at decades -4..1
    best = None
    for i0 in range(len(xcl)):
        for i1 in range(i0 + 1, len(xcl)):
            step = (xcl[i1] - xcl[i0]) / (i1 - i0) if i1 > i0 else 0
            if not (80 < step < 400):
                continue
            pred = [xcl[i0] + k * step for k in range(6)]
            matched = []
            ok = True
            for p in pred:
                near = [c for c in xcl if abs(c - p) <= 7]
                if not near:
                    ok = False; break
                matched.append(min(near, key=lambda c: abs(c - p)))
            if ok:
                resid = float(np.max(np.abs(np.array(matched) - np.array(pred))))
                score = (len(set(matched)), -resid)
                if best is None or score > best[0]:
                    best = (score, matched)
    if best is None or len(set(best[1])) != 6:
        return None, {"y_ticks": [float(y) for y in ys], "x_candidates": xcl}
    xs = np.array(best[1], dtype=float)
    vals = np.arange(-4, 2, dtype=float)
    b_x, a_x = np.polyfit(xs, vals, 1)
    diag = {"y_tick_centres": [float(y) for y in ys],
            "x_major_centres": [float(x) for x in xs],
            "y_fit_ab": [float(a_y), float(b_y)], "x_fit_ab": [float(a_x), float(b_x)]}
    return {"a_y": float(a_y), "b_y": float(b_y), "a_x": float(a_x), "b_x": float(b_x),
            "diag": diag}, diag


def inset_rect(dark, box):
    L, R, T, B = box["left"], box["right"], box["top"], box["bottom"]
    bw, bh = R - L, B - T
    # vertical inset border: long dark run in upper-left region
    best_x, best_len = None, 0
    for x in range(L + int(0.2 * bw), L + int(0.5 * bw)):
        col = dark[T:T + int(0.5 * bh), x]
        idx = np.where(col)[0]
        if len(idx) == 0:
            continue
        brk = np.where(np.diff(idx) > 3)[0]
        starts = np.concatenate([[0], brk + 1]); ends = np.concatenate([brk, [len(idx) - 1]])
        ln = int((idx[ends] - idx[starts]).max()) + 1 if len(idx) else 0
        if ln > best_len:
            best_len, best_x = ln, x
    # horizontal inset border: long dark run starting near left spine in upper region
    best_y, best_len2 = None, 0
    for y in range(T + int(0.15 * bh), T + int(0.5 * bh)):
        run = 0
        while L + run <= R and dark[y, L + run] and run < bw:
            run += 1
        if run > best_len2:
            best_len2, best_y = run, y
    if best_x is None or best_y is None or best_len < 100 or best_len2 < 150:
        return (L, T, int(L + 0.34 * bw), int(T + 0.38 * bh))
    return (L, T, int(best_x), int(best_y))


def shift_mean(darkness, offsets):
    H, W = darkness.shape
    acc = np.zeros((H, W))
    cnt = np.zeros((H, W))
    for dy, dx in offsets:
        y0, y1 = max(dy, 0), min(H + dy, H)
        x0, x1 = max(dx, 0), min(W + dx, W)
        acc[y0:y1, x0:x1] += darkness[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
        cnt[y0:y1, x0:x1] += 1
    return acc / np.maximum(cnt, 1)


def local_maxima(score, rad=4):
    H, W = score.shape
    mx = np.full_like(score, -1e18)
    for dy in range(-rad, rad + 1):
        for dx in range(-rad, rad + 1):
            shifted = np.full_like(score, -1e18)
            y0, y1 = max(dy, 0), min(H + dy, H)
            x0, x1 = max(dx, 0), min(W + dx, W)
            shifted[y0:y1, x0:x1] = score[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
            mx = np.maximum(mx, shifted)
    return score >= mx


def detect_symbols(grey, box, inset):
    H, W = grey.shape
    darkness = 255.0 - grey.astype(float)
    disc_off = [(dy, dx) for dy in range(-4, 5) for dx in range(-4, 5) if dy * dy + dx * dx <= 16]
    ring_off = [(dy, dx) for dy in range(-5, 6) for dx in range(-5, 6) if 6 <= dy * dy + dx * dx <= 25]
    cen_off = [(dy, dx) for dy in range(-2, 3) for dx in range(-2, 3) if dy * dy + dx * dx <= 4]
    sd = shift_mean(darkness, disc_off)
    sr = shift_mean(darkness, ring_off)
    sc = shift_mean(darkness, cen_off)
    L, R, T, B = box["left"], box["right"], box["top"], box["bottom"]
    ix0, iy0, ix1, iy1 = inset
    def inside(x, y):
        return (L + 8 <= x <= R - 8 and T + 8 <= y <= B - 8
                and not (ix0 - 4 <= x <= ix1 + 4 and iy0 - 4 <= y <= iy1 + 4))
    cands = []
    for kind, score, ismax in (("filled", sd, local_maxima(sd)),
                               ("open", sr, local_maxima(sr))):
        ys, xs = np.where(ismax)
        for y, x in zip(ys.tolist(), xs.tolist()):
            if not inside(x, y):
                continue
            if kind == "filled" and not (sd[y, x] > 150 and sc[y, x] > 165):
                continue
            if kind == "open" and not (sr[y, x] > 120 and sc[y, x] < 165 and sd[y, x] < 180):
                continue
            cands.append((float(sd[y, x] + sr[y, x]), x, y, kind))
    cands.sort(reverse=True)
    accepted = []
    for _score, x, y, kind in cands:
        # per-class suppression only: filled/open symbols may legitimately be near
        if all((x - ax) ** 2 + (y - ay) ** 2 > 81
               for ax, ay, k2 in accepted if k2 == kind):
            accepted.append((x, y, kind))
    return accepted, darkness


def refine_centre(darkness, x, y, half, iters):
    cx, cy = float(x), float(y)
    H, W = darkness.shape
    for _ in range(iters):
        xi, yi = int(round(cx)), int(round(cy))
        x0, x1 = max(xi - half, 0), min(xi + half + 1, W)
        y0, y1 = max(yi - half, 0), min(yi + half + 1, H)
        w = np.clip(darkness[y0:y1, x0:x1] - 80.0, 0, None)
        if w.sum() <= 0:
            break
        xs = np.arange(x0, x1); ys = np.arange(y0, y1)
        cx = float((w.sum(axis=0) * xs).sum() / w.sum())
        cy = float((w.sum(axis=1) * ys).sum() / w.sum())
    return cx, cy


def assign_tracks(syms):
    """Rank-order assignment: group symbols by near-equal logc (shared
    dose grid); within group sort by act descending; match to tracks
    by nearest predicted act (tracks never cross). Returns 4 tracks
    (lists of sym indices), or however many tracks were established."""
    order = sorted(range(len(syms)), key=lambda i: syms[i]["logc"])
    groups = []
    for i in order:
        if groups and syms[i]["logc"] - syms[groups[-1][-1]]["logc"] <= 0.12:
            groups[-1].append(i)
        else:
            groups.append([i])
    tracks = [[], [], [], []]
    last_act = [None, None, None, None]
    used_ranks = [False] * 4
    for g in groups:
        g_sorted = sorted(g, key=lambda i: -syms[i]["act"])
        # candidate ranks: those with prediction, else any unused rank (first group)
        pairs = []
        for i in g_sorted:
            for r in range(4):
                if last_act[r] is None:
                    continue
                pairs.append((abs(syms[i]["act"] - last_act[r]), i, r))
        pairs.sort()
        assigned = {}
        used_r = set()
        for _d, i, r in pairs:
            if i not in assigned and r not in used_r:
                assigned[i] = r; used_r.add(r)
        # unassigned symbols (no predictions yet / all ranks used): fill free ranks by sorted order
        free_ranks = [r for r in range(4) if r not in used_r]
        leftover = [i for i in g_sorted if i not in assigned]
        for i, r in zip(leftover, free_ranks):
            assigned[i] = r; used_r.add(r)
        for i, r in assigned.items():
            tracks[r].append(i)
            last_act[r] = syms[i]["act"]
            used_ranks[r] = True
    return [t for t in tracks if t]


def analyse(png_path):
    from PIL import Image
    grey = np.asarray(Image.open(png_path).convert("L"))
    dark = grey < 100
    box = find_box(dark)
    if box is None:
        return {"error": "axes box not found"}
    cal, diag = calibrate(grey, dark, box)
    if cal is None:
        return {"error": "calibration failed", "diag": diag, "box": box}
    inset = inset_rect(dark, box)
    accepted, darkness = detect_symbols(grey, box, inset)
    syms = []
    for (x, y, kind) in accepted:
        ax, ay = refine_centre(darkness, x, y, half=6, iters=2)
        bx, by = refine_centre(darkness, x, y, half=8, iters=1)
        syms.append({
            "kind": kind,
            "A_logc": float(cal["a_x"] + cal["b_x"] * ax),
            "A_act": float(cal["a_y"] + cal["b_y"] * ay),
            "B_logc": float(cal["a_x"] + cal["b_x"] * bx),
            "B_act": float(cal["a_y"] + cal["b_y"] * by),
            "x_px": ax, "y_px": ay,
        })
    if not syms:
        return {"error": "no symbols detected", "diag": diag, "box": box, "inset": inset}
    dact = np.array([abs(s["A_act"] - s["B_act"]) for s in syms])
    dlog = np.array([abs(s["A_logc"] - s["B_logc"]) for s in syms])
    agree_frac = float(np.mean((dact <= 0.15) & (dlog <= 0.10)))
    agree_pass = bool(agree_frac >= 0.90)
    out = {"box": box, "inset": [int(v) for v in inset], "calib_diag": diag,
           "n_symbols": len(syms),
           "agreement": {"frac_within_tol": agree_frac,
                         "median_abs_dact": float(np.median(dact)),
                         "p90_abs_dact": float(np.percentile(dact, 90))},
           "agreement_pass": agree_pass}
    tracks_by_kind = {}
    for kind, src in (("open", "addition"), ("filled", "removal")):
        sub = [s for s in syms if s["kind"] == kind]
        # work on A coords
        arr = [{"logc": s["A_logc"], "act": s["A_act"], "idx": i} for i, s in enumerate(sub)]
        tr = assign_tracks(arr)
        tracks_by_kind[src] = (sub, arr, tr)
        out[f"n_tracks_{src}"] = len(tr)
    if len(tracks_by_kind["addition"][2]) != 4 or len(tracks_by_kind["removal"][2]) != 4:
        out["error"] = "track count != 4"
        out["criterion_pass"] = False
        return out
    def act_at(arr, tr, target=-1.0):
        best = min(tr, key=lambda i: abs(arr[i]["logc"] - target))
        return arr[best]["act"]
    add_sub, add_arr, add_tr = tracks_by_kind["addition"]
    rem_sub, rem_arr, rem_tr = tracks_by_kind["removal"]
    add_rank_order = sorted(range(4), key=lambda t: -act_at(add_arr, add_tr[t]))
    rem_rank_order = sorted(range(4), key=lambda t: act_at(rem_arr, rem_tr[t]))
    pairs = []
    for rank in (2, 3):
        at = add_tr[add_rank_order[rank]]
        rt = rem_tr[rem_rank_order[rank]]
        for ri in rt:
            r = rem_arr[ri]
            if r["logc"] < -1.0:
                continue
            # nearest addition in same track by logc
            cand = min(at, key=lambda i: abs(add_arr[i]["logc"] - r["logc"]))
            a = add_arr[cand]
            if abs(a["logc"] - r["logc"]) > 0.15:
                continue
            if a["act"] > 1.05 and r["act"] < 0.95:
                pairs.append({"ambient_rank": rank,
                              "logc_rem": r["logc"], "logc_add": a["logc"],
                              "A_rem": r["act"], "A_add": a["act"],
                              "ratio": float((1 - r["act"]) / (a["act"] - 1))})
    ratios = [p["ratio"] for p in pairs]
    out.update({
        "n_pairs": len(pairs), "pairs": pairs,
        "median_ratio": float(np.median(ratios)) if ratios else None,
        "criterion_pass": bool(agree_pass and len(pairs) >= 4 and ratios
                               and float(np.median(ratios)) < 1.0),
        "symbols": syms,
    })
    return out


def self_test(out_path):
    from PIL import Image, ImageDraw
    W, H = 971, 770
    L, R, T, B = 113, 957, 22, 656
    centres = [-2.2, -1.3, -0.4, 0.4]
    def sig(z):
        return 1.0 / (1.0 + np.exp(-z))
    def draw(S):
        im = Image.new("L", (W * S, H * S), 255)
        dr = ImageDraw.Draw(im)
        def xpix(logc):
            return (L + (logc + 4.3) / 5.3 * (R - L)) * S
        def ypix(act):
            return (B - act / 3.0 * (B - T)) * S
        dr.rectangle([L * S, T * S, R * S, B * S], outline=0, width=4 * S)
        for v in (0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
            y = ypix(v)
            dr.line([(L * S, y), ((L + 10) * S, y)], fill=0, width=3 * S)
        for k in range(-4, 2):
            x = xpix(float(k))
            dr.line([(x, B * S), (x, (B - 12) * S)], fill=0, width=3 * S)
            for m in range(2, 10):
                xm = xpix(k + np.log10(m))
                if xm < R * S:
                    dr.line([(xm, B * S), (xm, (B - 6) * S)], fill=0, width=1 * S)
        dr.rectangle([L * S, T * S, (L + 285) * S, (T + 238) * S], outline=0, width=2 * S)
        for c in centres:
            pts_add, pts_rem = [], []
            for logc in np.arange(-4, 1.55, 0.05):
                pts_add.append((xpix(logc), ypix(1 + 1.85 * sig((logc - c) / 0.45))))
                pts_rem.append((xpix(logc), ypix(1 - 0.97 * sig((logc - c) / 0.45))))
            dr.line(pts_add, fill=0, width=2 * S)
            dr.line(pts_rem, fill=0, width=2 * S)
        for c in centres:
            for filled in (False, True):
                last = None
                for logc in np.arange(-3.5, 1.05, 0.4):
                    act = (1 - 0.97 * sig((logc - c) / 0.45)) if filled else (1 + 1.85 * sig((logc - c) / 0.45))
                    x, y = xpix(logc), ypix(act)
                    if last is not None:
                        for t in np.arange(0.1, 1.0, 0.12):
                            gx, gy = last[0] + t * (x - last[0]), last[1] + t * (y - last[1])
                            dr.ellipse([gx - S, gy - S, gx + S, gy + S], fill=150)
                    if filled:
                        dr.ellipse([x - 4 * S, y - 4 * S, x + 4 * S, y + 4 * S], fill=0)
                    else:
                        dr.ellipse([x - 5 * S, y - 5 * S, x + 5 * S, y + 5 * S], outline=0, width=2 * S)
                    last = (x, y)
        return im
    path = out_path + ".png"
    draw(1).save(path)
    # antialiased variant: native supersampled rendering downscaled
    # (mimics real-figure rendering; post-blur is not equivalent)
    aa_path = out_path + "_aa.png"
    draw(3).resize((W, H), Image.LANCZOS).save(aa_path)
    res_aa = analyse(aa_path)
    assert not res_aa.get("error"), json.dumps(res_aa, default=str)[:800]
    assert res_aa["n_tracks_addition"] == 4 and res_aa["n_tracks_removal"] == 4
    assert 0.2 < res_aa["median_ratio"] < 1.0, res_aa["median_ratio"]
    res = analyse(path)
    assert not res.get("error"), json.dumps(res, default=str)[:1200]
    assert res["n_tracks_addition"] == 4 and res["n_tracks_removal"] == 4, res
    assert res["median_ratio"] is not None and 0.15 < res["median_ratio"] < 1.0, res["median_ratio"]
    assert res["criterion_pass"] is True, res["agreement"]
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "median_ratio": res["median_ratio"],
                   "n_symbols": res["n_symbols"], "n_pairs": res["n_pairs"],
                   "agreement": res["agreement"],
                   "aa_median_ratio": res_aa["median_ratio"]}, fh)
    print("SELF-TEST PASS", res["median_ratio"], res["n_symbols"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0])
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    res["png_sha256"] = hashlib.sha256(open(args[0], "rb").read()).hexdigest()
    with open(args[1], "w") as fh:
        json.dump(res, fh, indent=2, default=str)
    print("error:", res.get("error"), "criterion_pass:", res.get("criterion_pass"))
    print("n_symbols:", res.get("n_symbols"), "n_pairs:", res.get("n_pairs"),
          "median_ratio:", res.get("median_ratio"))
    print("agreement:", res.get("agreement"), "pass:", res.get("agreement_pass"))
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
