#!/usr/bin/env python3
"""Study 106 organ bridges. Run once, as registered in PREREGISTRATION_106.md
(SHA-256 7faffd0d8c838e3ba0bdd49f90bc4f97af8ad533b76368fa097fc28b0a972052)."""
import hashlib, json, os, tarfile, zipfile
import numpy as np
import openpyxl

HOME = os.path.expanduser("~")
RUN103 = f"{HOME}/workspace/empirical-design/run103/data"
GATE3 = f"{HOME}/workspace/empirical-design/real-measurement/better-data/organ-assays/gate3/data"
GATE1 = f"{HOME}/workspace/empirical-design/real-measurement/better-data/contestability/gate1"
OUT = f"{HOME}/workspace/empirical-design/run106/results106.json"
SEED = 20261215
rng = np.random.default_rng(SEED)
R = {}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def q(a):
    a = np.asarray(a, float); a = a[np.isfinite(a)]
    return {"n": int(a.size), "median": float(np.median(a)),
            "q25": float(np.percentile(a, 25)), "q75": float(np.percentile(a, 75)),
            "min": float(a.min()), "max": float(a.max()), "mean": float(a.mean())}

# ---------------- Spotlight ----------------
cols, mats = [], []
for fn, sheet in [("mori2021_EV8_massfractions.xlsx", "EV8-AbsoluteMassFractions-1"),
                  ("mori2021_EV9_massfractions.xlsx", "EV9-AbsoluteMassFractions-2")]:
    wb = openpyxl.load_workbook(f"{RUN103}/{fn}", read_only=True, data_only=True)
    ws = wb[sheet]
    rows = list(ws.iter_rows(values_only=True))
    header = rows[0][3:]
    data = np.array([[float(x) if x is not None else 0.0 for x in r[3:]] for r in rows[1:]], float)
    src = "EV8" if "EV8" in fn else "EV9"
    for j, code in enumerate(header):
        cols.append((src, str(code)))
    mats.append(data)
    print(fn, data.shape, "col sums", data.sum(0).min(), data.sum(0).max())
X = np.hstack(mats)  # proteins x samples
sums = X.sum(0)
keep = np.abs(sums - 1.0) <= 0.01
# stratified holdout by hash of sample code, seed fixed in registration
def holdout(src, k):
    idx = [i for i, c in enumerate(cols) if c[0] == src]
    keyed = sorted(idx, key=lambda i: hashlib.sha256(f"{SEED}:{cols[i][1]}".encode()).hexdigest())
    return sorted(keyed[:k])
hold = sorted(holdout("EV8", 15) + holdout("EV9", 18))
hold = [i for i in hold if keep[i]]
train = [i for i in range(len(cols)) if i not in hold and keep[i]]
H = X[:, hold]
pairs = [(a, b) for ii, a in enumerate(range(len(hold))) for b in range(ii + 1, len(hold))]
l1 = np.array([np.abs(H[:, a] - H[:, b]).sum() for a, b in pairs])
obs_med = float(np.median(l1))
# shuffled protein labels: permute rows of H once per replicate (equivalent to
# permuting labels in second vector of every pair jointly); 999 replicates
shuf_med = []
for _ in range(999):
    P = H[rng.permutation(H.shape[0]), :]
    vals = [np.abs(H[:, a] - P[:, b]).sum() for a, b in pairs]
    shuf_med.append(np.median(vals))
shuf_med = np.array(shuf_med)
p_spot = float((1 + (shuf_med <= obs_med).sum()) / (1 + len(shuf_med)))
def med_l1(idxs_a, idxs_b=None):
    vals = []
    if idxs_b is None:
        for ii, a in enumerate(idxs_a):
            for b in idxs_a[ii + 1:]:
                vals.append(np.abs(X[:, a] - X[:, b]).sum())
    else:
        for a in idxs_a:
            for b in idxs_b:
                vals.append(np.abs(X[:, a] - X[:, b]).sum())
    return q(vals)
ev8h = [i for i in hold if cols[i][0] == "EV8"]; ev9h = [i for i in hold if cols[i][0] == "EV9"]
top10 = [np.sort(H[:, j])[::-1][:10].sum() for j in range(H.shape[1])]
top100 = [np.sort(H[:, j])[::-1][:100].sum() for j in range(H.shape[1])]
nonzero = [(H[:, j] > 0).sum() for j in range(H.shape[1])]
R["spotlight"] = {
    "proteins": int(X.shape[0]), "samples_total": len(cols),
    "col_sum_min": float(sums.min()), "col_sum_max": float(sums.max()),
    "excluded_sum_check": int((~keep).sum()),
    "holdout_n": len(hold), "holdout_codes": [cols[i][1] for i in hold],
    "train_n": len(train),
    "holdout_pairwise_L1": q(l1), "observed_median_L1": obs_med,
    "mass_moved_fraction_median": obs_med / 2,
    "shuffled_median_L1": q(shuf_med), "permutation_p_one_sided": p_spot,
    "n_permutations": 999,
    "within_EV8_holdout_L1": med_l1(ev8h), "within_EV9_holdout_L1": med_l1(ev9h),
    "between_EV8_EV9_holdout_L1": med_l1(ev8h, ev9h),
    "top10_mass_share": q(top10), "top100_mass_share": q(top100),
    "nonzero_proteins_per_column": q(nonzero),
}
print("spotlight obs", obs_med, "shuf med", np.median(shuf_med), "p", p_spot)

# ---------------- Memory blocker check ----------------
tf = tarfile.open(f"{RUN103}/julou2020_GL_Preproc.tar.gz")
names = tf.getnames()
non_frames = [n for n in names if not n.endswith("_frames.txt")]
wb = openpyxl.load_workbook(f"{RUN103}/julou2020_assays.xlsx", read_only=True, data_only=True)
ws = wb["experiments"]
arows = list(ws.iter_rows(min_row=1, max_row=37, max_col=15, values_only=True))
exps = []
for r in arows[1:]:
    if r[0] is None: continue
    exps.append({"date": str(r[0]).split()[0], "summary": str(r[3]).split("\n")[0],
                 "steps": str(r[11]).replace("\n", "; ") if r[11] else None})
gap = [e for e in exps if "switch" in e["summary"] and "h" in e["summary"]
       and "ctrl" not in e["summary"] and "control" not in e["summary"]]
ctrl = [e for e in exps if "26h" in e["summary"]]
R["memory"] = {
    "status": "not_run_blocker",
    "tar_members": len(names), "non_frame_members": non_frames[:20],
    "n_non_frame_members": len(non_frames),
    "experiments_total": len(exps),
    "gap_experiments": gap, "never_primed_26h_controls": ctrl,
    "calibration_in_pinned_files": False,
    "blocker": ("No fluorescence-to-molecules calibration (counts per molecule) "
                "for fluo_ampl_ch_2 in the pinned tar or assays table, and no "
                "deposited per-cell lineage time series following a switch-time "
                "cell through division. Exact 200-molecule lag not derivable "
                "without inventing a constant; no proxy substituted."),
}
print("memory blocker; tar members", len(names), "non-frame", len(non_frames))

# ---------------- Brake ----------------
def load_node(fn, path):
    with open(f"{GATE3}/{fn}") as f:
        d = json.load(f)
    n = d
    for k in path: n = n[k]
    t = np.array(n["general"]["times"], float)
    y = np.array(n["GFP"]["nucLoc"], float)
    return t, y, n["general"]["origin"]

def cell_stats(t, y):
    base_mask = (t >= -60) & (t < 0)
    peak_mask = (t >= 0) & (t <= 60)
    late_mask = (t >= 90) & (t <= 120)
    gains, lates, kept = [], [], 0
    norm_rows, time_rows = [], []
    for i in range(y.shape[0]):
        b = y[i][base_mask[i]]; b = b[np.isfinite(b)]
        if b.size < 5: continue
        base = np.median(b)
        if not np.isfinite(base) or base <= 0: continue
        pk = y[i][peak_mask[i]]; pk = pk[np.isfinite(pk)]
        if pk.size < 5: continue
        kept += 1
        gains.append(pk.max() / base)
        lt = y[i][late_mask[i]]; lt = lt[np.isfinite(lt)]
        lates.append(np.median(lt) / base if lt.size >= 3 else np.nan)
        norm_rows.append(y[i] / base); time_rows.append(t[i])
    return np.array(gains), np.array(lates), kept, y.shape[0], np.array(norm_rows), np.array(time_rows)

def median_curve(t, yn):
    grid = np.arange(-120, 120.1, 2.5)
    med = []
    for g in grid:
        vals = yn[np.abs(t - g) <= 1.25]
        vals = vals[np.isfinite(vals)]
        med.append(np.median(vals) if vals.size else np.nan)
    return grid, np.array(med)

def delay_adapt(grid, med):
    post = grid >= 0
    g, m = grid[post], med[post]
    pk_i = int(np.nanargmax(m)); peak = m[pk_i]; t_peak = g[pk_i]
    half = 1.0 + (peak - 1.0) / 2  # halfway from baseline ratio 1 to peak
    delay = None
    for i in range(1, pk_i + 1):
        if m[i - 1] < half <= m[i]:
            delay = float(g[i - 1] + (half - m[i - 1]) * (g[i] - g[i - 1]) / (m[i] - m[i - 1]))
            break
    late = float(np.nanmedian(m[(g >= 90) & (g <= 120)]))
    half_decay_level = late + (peak - late) / 2
    t_half_decay = None
    for i in range(pk_i + 1, len(g)):
        if m[i - 1] > half_decay_level >= m[i]:
            t_half_decay = float(g[i - 1] + (m[i - 1] - half_decay_level) *
                                 (g[i] - g[i - 1]) / (m[i - 1] - m[i]))
            break
    return {"median_curve_peak": float(peak), "t_peak_min": float(t_peak),
            "delay_to_half_peak_min": delay, "late_90_120_median": late,
            "adaptation_late_over_peak": late / float(peak),
            "t_half_decay_min": t_half_decay}

brake = {}
curves = {}
for label, fn, path in [("osmotic_nacl", "fig2_stress_type_expts.json", ("hog1", "nacl")),
                        ("rich_to_rich", "figS7_rich_to_rich_expts.json", ("hog1",)),
                        ("carbon_gluc_specificity", "fig2_stress_type_expts.json", ("hog1", "gluc"))]:
    t, y, origin = load_node(fn, path)
    gains, lates, kept, total, yn, tn = cell_stats(t, y)
    grid, med = median_curve(tn, yn)
    curves[label] = (grid, med, gains, lates)
    brake[label] = {"file": fn, "origin_frame": origin, "cells_total": int(total),
                    "cells_kept": int(kept), "cells_excluded": int(total - kept),
                    "peak_gain_baseline_normalised": q(gains),
                    "late_90_120_normalised": q(lates),
                    **delay_adapt(grid, med)}
    print(label, kept, "/", total, "median gain", np.median(gains))
g_osm = curves["osmotic_nacl"][2]; g_rr = curves["rich_to_rich"][2]
obs_diff = float(np.median(g_osm) - np.median(g_rr))
pooled = np.concatenate([g_osm, g_rr]); n1 = len(g_osm)
cnt = 0
for _ in range(9999):
    perm = rng.permutation(pooled)
    if abs(np.median(perm[:n1]) - np.median(perm[n1:])) >= abs(obs_diff):
        cnt += 1
p_brake = (1 + cnt) / (1 + 9999)
# bootstrap CI for median difference and delay/adaptation (osmotic)
boot = []
for _ in range(2000):
    a = rng.choice(g_osm, size=len(g_osm), replace=True)
    b = rng.choice(g_rr, size=len(g_rr), replace=True)
    boot.append(np.median(a) - np.median(b))
brake["primary_gain"] = {
    "median_difference_osmotic_minus_richrich": obs_diff,
    "ratio_of_medians": float(np.median(g_osm) / np.median(g_rr)),
    "bootstrap_95ci_median_difference": [float(np.percentile(boot, 2.5)),
                                         float(np.percentile(boot, 97.5))],
    "permutation_p_two_sided": float(p_brake), "n_permutations": 9999,
    "caveat": "cells within a single experiment per condition; not biological replicates",
}
# fig3 dose, only if complete + parses
fig3_path = f"{GATE3}/fig3_stress_level_expts.json"
fig3 = {"bytes": os.path.getsize(fig3_path), "expected_bytes": 51227456}
if fig3["bytes"] == 51227456:
    try:
        with open(fig3_path) as f:
            d3 = json.load(f)
        fig3["parses"] = True
        fig3["sha256"] = sha256(fig3_path)
        # structure: stress -> strain -> magnitude -> channel
        nacl = d3.get("nacl", {})
        fig3["nacl_strains"] = list(nacl.keys())
        hog = nacl.get("hog1", {})
        fig3["hog1_nacl_levels"] = list(hog.keys()) if isinstance(hog, dict) else str(type(hog))
        dose = {}
        if isinstance(hog, dict):
            for level, node in hog.items():
                try:
                    t = np.array(node["general"]["times"], float)
                    y = np.array(node["GFP"]["nucLoc"], float)
                    gains, lates, kept, total, yn, tn = cell_stats(t, y)
                    grid, med = median_curve(tn, yn)
                    dose[level] = {"cells_total": int(total), "cells_kept": int(kept),
                                   "peak_gain": q(gains), **delay_adapt(grid, med)}
                except Exception as e:
                    dose[level] = {"error": repr(e)}
        fig3["hog1_dose"] = dose
    except Exception as e:
        fig3["parses"] = False; fig3["error"] = repr(e)
else:
    fig3["parses"] = False
    fig3["excluded"] = "incomplete at analysis time; no partial-file quantity computed"
brake["fig3_stress_level"] = fig3
R["brake"] = brake
print("brake diff", obs_diff, "p", p_brake, "fig3", fig3["bytes"], fig3.get("parses"))

# ---------------- Holm family (run primaries only) ----------------
tests = [("spotlight", p_spot), ("brake_gain", float(p_brake))]
order = sorted(tests, key=lambda x: x[1]); m = len(order); holm = {}; running = 0
for i, (name, p) in enumerate(order):
    adj = min(1.0, (m - i) * p); running = max(running, adj); holm[name] = running
R["holm_family_alpha_0.01"] = {"tests_run": [t[0] for t in tests],
                               "raw_p": dict(tests), "holm_adjusted_p": holm,
                               "memory": "not run (blocker clause); excluded from family, not a pass"}
print("holm", holm)

# ---------------- EOIR gate status ----------------
part = f"{GATE1}/data/source-archive-2026-10-01.zip.part"
full = f"{GATE1}/data/source-archive-2026-10-01.zip"
eoir = {"expected_bytes": 4596977100,
        "expected_sha256": "a1d0394d31a6b810b81ae91a676adef5d6839ead7ca33c8e3ee38653687a7d2f"}
for label, path in [("part", part), ("full", full)]:
    if os.path.exists(path):
        eoir[label] = {"path": path, "bytes": os.path.getsize(path),
                       "fraction_of_expected": os.path.getsize(path) / 4596977100,
                       "is_zipfile": zipfile.is_zipfile(path),
                       "sha256_of_bytes_in_hand": sha256(path)}
        if zipfile.is_zipfile(path):
            z = zipfile.ZipFile(path)
            eoir[label]["members"] = len(z.infolist())
            eoir[label]["member_names_sample"] = [i.filename for i in z.infolist()[:20]]
eoir["gate"] = ("blocked: archive incomplete, criteria 2-4 of GATE1_PLAN.md not met; "
                "no Family 1 outcome run")
R["eoir_gate"] = eoir
print("eoir", json.dumps(eoir)[:400])

R["inputs_sha256"] = {p: sha256(p) for p in [
    f"{RUN103}/mori2021_EV8_massfractions.xlsx", f"{RUN103}/mori2021_EV9_massfractions.xlsx",
    f"{RUN103}/julou2020_assays.xlsx", f"{RUN103}/julou2020_GL_Preproc.tar.gz",
    f"{GATE3}/fig2_stress_type_expts.json", f"{GATE3}/figS7_rich_to_rich_expts.json"]}
with open(OUT, "w") as f:
    json.dump(R, f, indent=1)
print("wrote", OUT)
