#!/usr/bin/env python3
"""Study 103: A-P1/A-P2 selective-impairment holdout on pinned Keio tables.
Implements PREREGISTRATION_103.md exactly. Seed 20261215.
"""
import csv, json, re, hashlib
import numpy as np
from pathlib import Path

BASE = Path.home() / "workspace/empirical-design"
DATA = BASE / "real-measurement/data"
OUT = BASE / "run103"
EXCL = {"set1IT007", "set1IT008", "set1IT043", "set1IT044"}
SEED = 20261215

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# --- load metadata ---
meta = {}
with open(DATA / "keio_expsUsed.tab") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        meta[r["name"]] = r

# --- load fitness matrix ---
with open(DATA / "keio_fit_logratios_good.tab") as f:
    hdr = f.readline().rstrip("\n").split("\t")
    cols = [h.split()[0] for h in hdr[4:]]
    genes, rows = [], []
    for line in f:
        p = line.rstrip("\n").split("\t")
        genes.append(p[0])
        rows.append([float(x) if x not in ("", "NA") else np.nan for x in p[4:]])
Xall = np.array(rows)  # genes x cols
keep = [i for i, c in enumerate(cols) if c not in EXCL]
cols = [cols[i] for i in keep]
X = Xall[:, keep]
assert len(cols) == 158, len(cols)
col_idx = {c: i for i, c in enumerate(cols)}

def unit_key(c):
    g, s = meta[c]["Group"], meta[c]["short"]
    if g == "carbon source":
        return (g, re.sub(r" (M9|MOPS)$", "", s))
    if g == "stress":
        # strip trailing concentration: final numeric token + unit
        return (g, re.sub(r" [\d.]+ ?(mM|mg/ml|vol%|M)?$", "", s))
    return (g, s)

units = {}
for c in cols:
    units.setdefault(unit_key(c), []).append(c)

FAMILIES = {
    "A-P1": ["carbon source", "nitrogen source"],
    "A-P2": ["stress"],
}

def pearson(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    if m.sum() < 50:
        return np.nan, int(m.sum())
    return float(np.corrcoef(a[m], b[m])[0, 1]), int(m.sum())

# precompute unit means and per-held-unit training medians once;
# medians depend only on held columns, not on class labels, so the
# permutation control reuses them exactly.
UMEAN = {u: np.nanmean(X[:, [col_idx[c] for c in cs]], axis=1)
         for u, cs in units.items()}
MEDIAN = {}
for u, cs in units.items():
    if u[0] in ("carbon source", "nitrogen source", "stress"):
        train_cols = [col_idx[c] for c in cols if c not in cs]
        MEDIAN[u] = np.nanmedian(X[:, train_cols], axis=1)

def loco(class_of_unit):
    recs = []
    # class sums of unit means for fast selective predictor
    classes = ("carbon source", "nitrogen source", "stress")
    csum = {c: None for c in classes}; ccnt = {c: 0 for c in classes}
    for v in units:
        if class_of_unit[v] in classes:
            csum[class_of_unit[v]] = UMEAN[v].copy() if csum[class_of_unit[v]] is None else csum[class_of_unit[v]] + UMEAN[v]
            ccnt[class_of_unit[v]] += 1
    for u, cs in sorted(units.items()):
        cls = class_of_unit[u]
        if cls not in classes:
            continue
        m = MEDIAN[u]
        # mean of same-class training unit means, excluding held unit
        # (nan handling: unit means are complete or near-complete; use
        # nan-aware fallback if any NaN present)
        if np.isnan(csum[cls]).any():
            same = [v for v in units if v != u and class_of_unit[v] == cls]
            class_mean = np.nanmean(np.vstack([UMEAN[v] for v in same]), axis=0)
        else:
            class_mean = (csum[cls] - UMEAN[u]) / (ccnt[cls] - 1)
        s = class_mean - m
        y = UMEAN[u]
        r_med, n = pearson(m, y)
        r_sel, _ = pearson(m + s, y)
        r_comp, _ = pearson(s, y - m)
        gens = [float(meta[c]["Total.Generations"]) for c in cs
                if meta[c]["Total.Generations"] not in ("", "NA")]
        ods = [float(meta[c]["StartOD"]) for c in cs
               if meta[c]["StartOD"] not in ("", "NA")]
        recs.append(dict(unit=u[1], group=u[0], cls=cls, n_cols=len(cs),
                         n_genes=n, r_median=r_med, r_selective_model=r_sel,
                         r_selective_component=r_comp,
                         delta=r_sel - r_med,
                         mean_generations=float(np.mean(gens)) if gens else None,
                         mean_start_od=float(np.mean(ods)) if ods else None))
    return recs

true_class = {u: u[0] for u in units}
recs = loco(true_class)

def fam_stats(recs, classes):
    d = np.array([r["delta"] for r in recs if r["cls"] in classes])
    return d

rng = np.random.default_rng(SEED)
results = {"seed": SEED, "n_genes": int(X.shape[0]), "n_cols_kept": len(cols),
           "excluded": sorted(EXCL),
           "input_sha256": {p.name: sha(p) for p in
                            [DATA/"keio_fit_logratios_good.tab",
                             DATA/"keio_expsUsed.tab",
                             DATA/"keio_fit_quality.tab"]},
           "preregistration_sha256": sha(OUT/"PREREGISTRATION_103.md"),
           "units": recs, "families": {}}

for fam, classes in FAMILIES.items():
    sub = [r for r in recs if r["cls"] in classes]
    d = fam_stats(recs, classes)
    boot = np.array([np.mean(rng.choice(d, size=len(d), replace=True))
                     for _ in range(10000)])
    def corr_field(field):
        xs = np.array([r[field] for r in sub if r[field] is not None], float)
        ys = np.array([r["delta"] for r in sub if r[field] is not None], float)
        return float(np.corrcoef(xs, ys)[0, 1]) if len(xs) > 2 else None
    results["families"][fam] = dict(
        classes=classes, n_units=len(sub),
        mean_delta=float(np.mean(d)), median_delta=float(np.median(d)),
        q1_delta=float(np.quantile(d, .25)), q3_delta=float(np.quantile(d, .75)),
        frac_positive=float(np.mean(d > 0)),
        mean_r_median=float(np.mean([r["r_median"] for r in sub])),
        mean_r_selective_model=float(np.mean([r["r_selective_model"] for r in sub])),
        mean_r_selective_component=float(np.mean([r["r_selective_component"] for r in sub])),
        bootstrap_ci95=[float(np.quantile(boot, .025)), float(np.quantile(boot, .975))],
        corr_delta_generations=corr_field("mean_generations"),
        corr_delta_start_od=corr_field("mean_start_od"))

# descriptive carbon / nitrogen split
for cls in ["carbon source", "nitrogen source"]:
    sub = [r for r in recs if r["cls"] == cls]
    results["families"][cls] = dict(
        n_units=len(sub), mean_delta=float(np.mean([r["delta"] for r in sub])),
        mean_r_median=float(np.mean([r["r_median"] for r in sub])),
        mean_r_selective_model=float(np.mean([r["r_selective_model"] for r in sub])))

# --- shuffled condition labels: permute class labels among C/N/stress units ---
pool = [u for u in units if u[0] in ("carbon source", "nitrogen source", "stress")]
labels = [u[0] for u in pool]
perm_effects = {"A-P1": [], "A-P2": []}
for _ in range(500):
    shuffled = list(rng.permutation(labels))
    cmap = dict(true_class)
    for u, lab in zip(pool, shuffled):
        cmap[u] = lab
    pr = loco(cmap)
    for fam, classes in FAMILIES.items():
        perm_effects[fam].append(float(np.mean(fam_stats(pr, classes))))
for fam in FAMILIES:
    pe = np.array(perm_effects[fam])
    obs = results["families"][fam]["mean_delta"]
    results["families"][fam]["perm_median_delta"] = float(np.median(pe))
    results["families"][fam]["perm_q95_delta"] = float(np.quantile(pe, .95))
    results["families"][fam]["perm_p"] = float((np.sum(pe >= obs) + 1) / (len(pe) + 1))

# Holm across A-P1, A-P2 at family alpha 0.01
ps = sorted([(results["families"][f]["perm_p"], f) for f in FAMILIES])
holm = {}
for i, (p, f) in enumerate(ps):
    holm[f] = min(1.0, p * (len(ps) - i))
# enforce monotonicity
prev = 0
for p, f in ps:
    holm[f] = max(holm[f], prev); prev = holm[f]
for f in FAMILIES:
    results["families"][f]["holm_p"] = holm[f]
    results["families"][f]["supported"] = bool(
        results["families"][f]["mean_delta"] >= 0.05 and holm[f] < 0.01
        and results["families"][f]["perm_median_delta"] < 0.05)

# --- replicate holdout secondary ---
rep = []
for u, cs in sorted(units.items()):
    if u[0] not in ("carbon source", "nitrogen source", "stress") or len(cs) < 2:
        continue
    for held in cs:
        others = [c for c in cs if c != held]
        train_cols = [col_idx[c] for c in cols if c != held]
        m = np.nanmedian(X[:, train_cols], axis=1)
        s = np.nanmean(X[:, [col_idx[c] for c in others]], axis=1) - m
        y = X[:, col_idx[held]]
        r_med, n = pearson(m, y); r_sel, _ = pearson(m + s, y)
        rep.append(dict(unit=u[1], group=u[0], held=held, n_genes=n,
                        r_median=r_med, r_selective_model=r_sel,
                        delta=r_sel - r_med))
results["replicate_holdout"] = rep
for cls in ["carbon source", "nitrogen source", "stress"]:
    sub = [r for r in rep if r["group"] == cls]
    if sub:
        results.setdefault("replicate_summary", {})[cls] = dict(
            n=len(sub), mean_delta=float(np.mean([r["delta"] for r in sub])),
            mean_r_median=float(np.mean([r["r_median"] for r in sub])),
            mean_r_selective_model=float(np.mean([r["r_selective_model"] for r in sub])))

# --- Time0 control from quality table ---
q = list(csv.DictReader(open(DATA/"keio_fit_quality.tab"), delimiter="\t"))
t0 = [float(r["cor12"]) for r in q if r["short"] == "Time0"]
succ_names = set(cols)
succ = [float(r["cor12"]) for r in q if r["name"] in succ_names]
results["time0_control"] = dict(
    n_time0=len(t0), time0_cor12_mean=float(np.mean(t0)),
    time0_cor12_median=float(np.median(t0)), time0_cor12_sd=float(np.std(t0, ddof=1)),
    n_successful=len(succ), successful_cor12_median=float(np.median(succ)),
    successful_cor12_q1=float(np.quantile(succ, .25)),
    successful_cor12_q3=float(np.quantile(succ, .75)),
    note="No Time0 columns exist in the pinned fitness table; gene-level Time0 selective predictor cannot be constructed.")

json.dump(results, open(OUT/"results103.json", "w"), indent=1)
for fam in ["A-P1", "A-P2", "carbon source", "nitrogen source"]:
    print(fam, json.dumps(results["families"][fam], indent=1))
print("replicate", json.dumps(results.get("replicate_summary", {}), indent=1))
print("time0", json.dumps(results["time0_control"], indent=1))
print("units per group:", {g: sum(1 for u in units if u[0] == g)
                           for g in sorted(set(u[0] for u in units))})
