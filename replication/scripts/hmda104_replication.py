#!/usr/bin/env python3
"""F8 durability replication of Study 104 (HMDA nested reporting geometry).

Registration: formula repo PREREGISTRATION_HMDA_F8.md (frozen before
this run). Design mirrors Study 104 (EMPIRICAL_RESULTS_104.md) on
fresh states/years: New Hampshire + Idaho, train 2024, test 2025,
Data Browser API CSVs (actions_taken=1,3), pins asserted in-workflow.
Declared reconstruction: Study 104's code/preregistration files are
not in either repository, so strata-score formulas and the flat
model's 8 detail indicators are re-specified explicitly in this
script's docstring/registration from the 104 results doc's prose
description; everything else (outcome, budget, shrinkage, terms,
floors, bootstrap) mirrors 104 exactly. 5,000 shuffles (104: 1,000)
repair the F8 root cause (permutation floor).

Frozen protocol:
  * Row filter: requested states/years/actions only (API-side);
    drop rows missing county_code or lei (as 104).
  * Outcome y=1 denied (action_taken=3) vs 0 originated (=1).
  * Core features (8): log income, log loan amount, log property
    value, loan-to-value ratio, DTI band midpoint, age band
    midpoint, log loan term, Idaho indicator. ≤0/missing → NaN →
    train-median imputation (both models).
    DTI bands: '<20%'→10, '20%-<30%'→25, '30%-<36%'→33, single
    numbers as-is, '50%-60%'→55, '>60%'→65, NA/Exempt→NaN.
    Age bands: '<25'→20, ranges→midpoint, '>74'→80, 8888/NA→NaN.
  * Flat extra (8, binary): loan_type==2, ==3, ==4; loan_purpose==2,
    ==31, ==32; lien_status==2; occupancy_type!=1.
  * Nested extra (8): county and LEI aggregates of [DTI, LTV,
    log income, log loan amount]; shrink n/(n+20) toward state mean
    (county) / overall train mean (LEI). Train rows: LOO group
    means (other train rows), shrink weight (n-1)/((n-1)+20).
    Test rows: full train group means; unseen group → target.
  * Models: Newton logistic, features standardised (train mean/sd,
    sd=0→1), ridge lambda=10 on non-intercept coefficients
    (objective -ll + (lambda/2)||b||^2), intercept unpenalised,
    100 iterations tol 1e-9 (gradient infinity-norm), warm start
    optional. Both models exactly 16 features + intercept.
  * Strata (reconstructed formulas, frozen here): for each of the 4
    nested variables v (train sd_v): global score = mean_v(
    |county_agg - state_mean|/sd_v + |lei_agg - overall_mean|/sd_v )/2;
    local score = mean_v( |x_v - county_agg|/sd_v + |x_v - lei_agg|/sd_v )/2,
    aggregates as in the nested features. Thresholds = training
    medians. Global stratum: global>med & local<=med; Local:
    local>med & global<=med. (Both-high/both-low secondary.)
  * Primary family (5 one-sided contrasts, Holm alpha=0.01):
    crossover AUC (global diff - local diff), global AUC nested-flat,
    local AUC flat-nested, true-vs-shuffled grouping (global nested
    AUC vs 5,000 label permutations: train county and LEI labels
    independently permuted among train rows, aggregates recomputed,
    nested model refit warm-started, strata held at true grouping;
    empirical p=(1+#>=true)/5001), global calibration log-loss
    flat-nested. Bootstrap 2,000 within-stratum test resamples
    (seed 20261227) for CIs/SEs; normal-approx one-sided p from
    bootstrap SE (scipy norm.logsf). Shuffles seed 20261228.
  * Support (strong form): all five Holm p <= 0.01 AND crossover
    >= 0.02 AND global advantage >= 0.01. Informativeness flag if
    either primary stratum has <100 denials.
Usage: hmda104_replication.py <train2024.csv> <test2025.csv> <out.json>
       hmda104_replication.py --self-test <out.json>
"""
import csv
import json
import math
import sys

import numpy as np

csv.field_size_limit(min(sys.maxsize, 2**31 - 1))
BOOT_N = 2000
BOOT_SEED = 20261227
SHUFFLE_N = 5000
SHUFFLE_SEED = 20261228
RIDGE = 10.0

DTI_MAP = {"<20%": 10.0, "20%-<30%": 25.0, "30%-<36%": 33.0,
           "50%-60%": 55.0, ">60%": 65.0}
AGE_MAP = {"<25": 20.0, ">74": 80.0}


def parse_band(s, extra_map):
    s = (s or "").strip()
    if s in ("", "NA", "Exempt", "8888"):
        return np.nan
    if s in extra_map:
        return extra_map[s]
    try:
        return float(s.rstrip("%"))
    except ValueError:
        pass
    parts = s.replace("%", "").split("-")
    if len(parts) == 2:
        try:
            return (float(parts[0]) + float(parts[1])) / 2.0
        except ValueError:
            return np.nan
    if s.startswith("<"):
        try:
            return float(s[1:].rstrip("%")) / 2.0
        except ValueError:
            return np.nan
    if s.startswith(">"):
        try:
            return float(s[1:].rstrip("%")) + 5.0
        except ValueError:
            return np.nan
    return np.nan


def _f(row, col):
    v = (row.get(col) or "").strip()
    if v in ("", "NA", "Exempt", "8888"):
        return np.nan
    try:
        return float(v)
    except ValueError:
        return np.nan


def load_rows(path, state_indicator):
    """Return dict of arrays for one year file."""
    rows = []
    with open(path, newline="") as fh:
        r = csv.DictReader(fh)
        for row in r:
            county = (row.get("county_code") or "").strip()
            lei = (row.get("lei") or "").strip()
            if not county or not lei:
                continue
            rows.append(row)
    n = len(rows)
    y = np.array([1.0 if r["action_taken"].strip() == "3" else 0.0 for r in rows])
    state = np.array([r["state_code"].strip() for r in rows])
    county_key = np.array([f"{r['state_code'].strip()}:{r['county_code'].strip()}" for r in rows])
    lei_key = np.array([r["lei"].strip() for r in rows])

    def col(name):
        return np.array([_f(r, name) for r in rows], dtype=float)

    income = col("income"); loan = col("loan_amount"); prop = col("property_value")
    ltv = col("loan_to_value_ratio"); term = col("loan_term")
    dti = np.array([parse_band(r.get("debt_to_income_ratio"), DTI_MAP) for r in rows])
    age = np.array([parse_band(r.get("applicant_age"), AGE_MAP) for r in rows])

    def logpos(v):
        out = np.where(np.isfinite(v) & (v > 0), np.log(np.where(v > 0, v, 1.0)), np.nan)
        return out

    core_raw = np.column_stack([
        logpos(income), logpos(loan), logpos(prop), ltv, dti, age, logpos(term),
        (state == state_indicator).astype(float),
    ])
    flat_raw = np.column_stack([
        np.array([1.0 if r["loan_type"].strip() == "2" else 0.0 for r in rows]),
        np.array([1.0 if r["loan_type"].strip() == "3" else 0.0 for r in rows]),
        np.array([1.0 if r["loan_type"].strip() == "4" else 0.0 for r in rows]),
        np.array([1.0 if r["loan_purpose"].strip() == "2" else 0.0 for r in rows]),
        np.array([1.0 if r["loan_purpose"].strip() == "31" else 0.0 for r in rows]),
        np.array([1.0 if r["loan_purpose"].strip() == "32" else 0.0 for r in rows]),
        np.array([1.0 if r["lien_status"].strip() == "2" else 0.0 for r in rows]),
        np.array([1.0 if r["occupancy_type"].strip() != "1" else 0.0 for r in rows]),
    ])
    return {"y": y, "state": state, "county": county_key, "lei": lei_key,
            "core_raw": core_raw, "flat_raw": flat_raw, "n": n,
            "loginc": core_raw[:, 0], "logloan": core_raw[:, 1]}


def factorize(keys):
    uniq = sorted(set(keys.tolist()))
    m = {v: i for i, v in enumerate(uniq)}
    return np.array([m[k] for k in keys], dtype=np.int64), m


def impute_train_median(train_X, *others):
    med = np.nanmedian(train_X, axis=0)
    med = np.where(np.isfinite(med), med, 0.0)
    def imp(X):
        Xi = X.copy()
        idx = np.where(~np.isfinite(Xi))
        if len(idx[0]):
            Xi[idx] = np.take(med, idx[1])
        return Xi
    return imp(train_X), [imp(o) for o in others], med


def group_aggregates(values, group_idx, train_mask_all, target_per_row):
    """Loo (train rows) / full-train (test rows) shrunk group means.
    values: (n,4) already-imputed nested variables for ALL rows.
    group_idx: group id per row. train_mask_all: True for train rows.
    target_per_row: shrinkage target per row (state or overall mean)."""
    n_all, V = values.shape
    G = int(group_idx.max()) + 1 if n_all else 0
    sums = np.zeros((G, V)); cnts = np.zeros(G)
    tr = train_mask_all
    np.add.at(sums, group_idx[tr], values[tr])
    np.add.at(cnts, group_idx[tr], 1.0)
    out = np.empty_like(values)
    # train rows: LOO
    g_tr = group_idx[tr]
    loo_sum = sums[g_tr] - values[tr]
    loo_n = cnts[g_tr] - 1.0
    w = (loo_n / (loo_n + 20.0)).reshape(-1, 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        loo_mean = np.where(loo_n.reshape(-1, 1) > 0, loo_sum / np.where(loo_n == 0, 1, loo_n).reshape(-1, 1), 0.0)
    out[tr] = w * loo_mean + (1 - w) * target_per_row[tr]
    # test rows: full train means
    g_te = group_idx[~tr]
    n_g = cnts[g_te]
    w2 = (n_g / (n_g + 20.0)).reshape(-1, 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        full_mean = sums[g_te] / np.where(n_g == 0, 1, n_g).reshape(-1, 1)
    out[~tr] = w2 * full_mean + (1 - w2) * target_per_row[~tr]
    return out


def fit_newton(X, y, ridge=RIDGE, beta0=None, max_iter=100):
    """Logistic Newton with ridge on non-intercept coefs. X raw (no intercept col)."""
    n, p = X.shape
    mu = X.mean(axis=0); sd = X.std(axis=0); sd = np.where(sd > 0, sd, 1.0)
    Z = (X - mu) / sd
    Z1 = np.column_stack([np.ones(n), Z])
    beta = np.zeros(p + 1) if beta0 is None else beta0.copy()
    pen = np.diag(np.concatenate([[0.0], np.full(p, ridge)]))
    for _ in range(max_iter):
        eta = np.clip(Z1 @ beta, -35, 35)
        pr = 1.0 / (1.0 + np.exp(-eta))
        W = pr * (1 - pr)
        grad = Z1.T @ (pr - y) + pen @ beta
        H = (Z1 * W.reshape(-1, 1)).T @ Z1 + pen
        try:
            step = np.linalg.solve(H, grad)
        except np.linalg.LinAlgError:
            step = np.linalg.lstsq(H, grad, rcond=None)[0]
        beta = beta - step
        if np.max(np.abs(step)) < 1e-10:
            break
    return {"beta": beta, "mu": mu, "sd": sd}


def predict(model, X):
    Z = (X - model["mu"]) / model["sd"]
    eta = np.clip(model["beta"][0] + Z @ model["beta"][1:], -35, 35)
    return 1.0 / (1.0 + np.exp(-eta))


def auc_rank(scores, labels):
    order = np.argsort(scores, kind="mergesort")
    s_sorted = np.asarray(scores)[order]
    ranks = np.empty(len(scores), dtype=float)
    i = 0
    arranged = np.asarray(labels)[order]
    while i < len(s_sorted):
        j = i
        while j + 1 < len(s_sorted) and s_sorted[j + 1] == s_sorted[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + 1 + j + 1) / 2.0
        i = j + 1
    n_pos = int((labels == 1).sum()); n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        return float("nan")
    return float((ranks[labels == 1].sum() - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg))


def logloss(y, p):
    p = np.clip(p, 1e-15, 1 - 1e-15)
    return float(-(y * np.log(p) + (1 - y) * np.log(1 - p)).mean())


def build_design(train, test):
    """Returns Xtr_flat, Xtr_nested, Xte_flat, Xte_nested, strata arrays, diag."""
    # impute core (8) on train medians; nested vars are core cols [3,4,0,1] of core_raw
    core_tr, (core_te,), _med = impute_train_median(train["core_raw"], test["core_raw"])
    # nested variables: DTI(core4), LTV(core3), loginc(core0), logloan(core1)
    nest_idx = [4, 3, 0, 1]
    V_tr = core_tr[:, nest_idx]; V_te = core_te[:, nest_idx]
    V_all = np.vstack([V_tr, V_te])
    n_tr = len(V_tr)
    train_mask_all = np.array([True] * n_tr + [False] * len(V_te))
    county_all = np.concatenate([train["county"], test["county"]])
    lei_all = np.concatenate([train["lei"], test["lei"]])
    state_all = np.concatenate([train["state"], test["state"]])
    county_idx, county_map = factorize(county_all)
    lei_idx, lei_map = factorize(lei_all)
    # targets: state mean (train) per row state; overall mean (train)
    overall_mean = V_tr.mean(axis=0)
    state_mean = {}
    for st in sorted(set(train["state"].tolist())):
        state_mean[st] = V_tr[train["state"] == st].mean(axis=0)
    target_county = np.array([state_mean.get(s, overall_mean) for s in state_all])
    target_lei = np.tile(overall_mean, (len(V_all), 1))
    county_agg = group_aggregates(V_all, county_idx, train_mask_all, target_county)
    lei_agg = group_aggregates(V_all, lei_idx, train_mask_all, target_lei)
    nest_all = np.hstack([county_agg, lei_agg])
    Xtr_flat = np.hstack([core_tr, train["flat_raw"]])
    Xte_flat = np.hstack([core_te, test["flat_raw"]])
    Xtr_nest = np.hstack([core_tr, nest_all[:n_tr]])
    Xte_nest = np.hstack([core_te, nest_all[n_tr:]])
    # strata scores
    sd_v = V_tr.std(axis=0); sd_v = np.where(sd_v > 0, sd_v, 1.0)
    state_mean_row = target_county
    gscore = (np.abs(county_agg - state_mean_row) / sd_v + np.abs(lei_agg - overall_mean) / sd_v).mean(axis=1) / 2.0
    lscore = (np.abs(V_all - county_agg) / sd_v + np.abs(V_all - lei_agg) / sd_v).mean(axis=1) / 2.0
    med_g = float(np.median(gscore[:n_tr])); med_l = float(np.median(lscore[:n_tr]))
    def stratum(gs, ls):
        if gs > med_g and ls <= med_l:
            return "global"
        if ls > med_l and gs <= med_g:
            return "local"
        if gs > med_g and ls > med_l:
            return "both_high"
        return "both_low"
    strata_all = np.array([stratum(g, l) for g, l in zip(gscore, lscore)])
    diag = {
        "n_train": int(n_tr), "n_test": int(len(V_te)),
        "n_counties": int(len(county_map)), "n_leis": int(len(lei_map)),
        "median_global_score_train": med_g, "median_local_score_train": med_l,
        "train_denial_rate": float(train["y"].mean()),
        "test_denial_rate": float(test["y"].mean()),
    }
    ctx = {"V_all": V_all, "county_idx": county_idx, "lei_idx": lei_idx,
           "state_all": state_all, "n_tr": n_tr, "state_mean": state_mean,
           "overall_mean": overall_mean, "county_agg": county_agg, "lei_agg": lei_agg}
    return (Xtr_flat, Xtr_nest, Xte_flat, Xte_nest, strata_all, diag, ctx)


def shuffled_nested_auc(ctx, train, test, Xtr_nest_base, Xte_flat_nest_parts,
                        y_tr, y_te, strata_te, warm_beta, rng):
    """One grouping permutation: permute train county & LEI label vectors
    independently (sizes preserved via label-vector shuffle), recompute
    aggregates, refit nested model warm-started, global-stratum AUC."""
    V_all = ctx["V_all"]; n_tr = ctx["n_tr"]
    county_idx = ctx["county_idx"].copy(); lei_idx = ctx["lei_idx"].copy()
    # permute labels among train rows only (test rows keep true labels;
    # their aggregates use permuted train groups via group ids)
    county_idx[:n_tr] = rng.permutation(county_idx[:n_tr])
    lei_idx[:n_tr] = rng.permutation(lei_idx[:n_tr])
    train_mask_all = np.array([True] * n_tr + [False] * (len(V_all) - n_tr))
    state_all = ctx["state_all"]
    overall_mean = ctx["overall_mean"]
    target_county = np.array([ctx["state_mean"].get(s, overall_mean) for s in state_all])
    target_lei = np.tile(overall_mean, (len(V_all), 1))
    c_agg = group_aggregates(V_all, county_idx, train_mask_all, target_county)
    l_agg = group_aggregates(V_all, lei_idx, train_mask_all, target_lei)
    nest_all = np.hstack([c_agg, l_agg])
    core_tr = Xtr_nest_base[:n_tr, :8]; core_te = Xtr_nest_base[n_tr:, :8]
    Xtr_n = np.hstack([core_tr, nest_all[:n_tr]])
    Xte_n = np.hstack([core_te, nest_all[n_tr:]])
    model = fit_newton(Xtr_n, y_tr, beta0=warm_beta, max_iter=8)
    p = predict(model, Xte_n)
    m = strata_te == "global"
    return auc_rank(p[m], y_te[m].astype(int))


def analyse(train_path, test_path):
    from scipy.stats import norm as _norm
    train = load_rows(train_path, "ID")
    test = load_rows(test_path, "ID")
    Xtr_flat, Xtr_nest, Xte_flat, Xte_nest, strata_all, diag, ctx = build_design(train, test)
    n_tr = ctx["n_tr"]
    strata_tr = strata_all[:n_tr]; strata_te = strata_all[n_tr:]
    y_tr, y_te = train["y"], test["y"]
    m_flat = fit_newton(Xtr_flat, y_tr)
    m_nest = fit_newton(Xtr_nest, y_tr)
    p_flat = predict(m_flat, Xte_flat); p_nest = predict(m_nest, Xte_nest)

    def stratum_stats(name):
        m = strata_te == name
        if m.sum() == 0:
            return {"n": 0, "denials": 0}
        return {"n": int(m.sum()), "denials": int(y_te[m].sum()),
                "denial_rate": float(y_te[m].mean()),
                "auc_flat": auc_rank(p_flat[m], y_te[m].astype(int)),
                "auc_nested": auc_rank(p_nest[m], y_te[m].astype(int)),
                "logloss_flat": logloss(y_te[m], p_flat[m]),
                "logloss_nested": logloss(y_te[m], p_nest[m])}
    stats = {s: stratum_stats(s) for s in ("global", "local", "both_high", "both_low")}
    overall = {"n": int(len(y_te)), "denials": int(y_te.sum()),
               "auc_flat": auc_rank(p_flat, y_te.astype(int)),
               "auc_nested": auc_rank(p_nest, y_te.astype(int)),
               "logloss_flat": logloss(y_te, p_flat), "logloss_nested": logloss(y_te, p_nest)}
    stats["overall"] = overall

    # bootstrap within primary strata (predictions fixed)
    rng = np.random.default_rng(BOOT_SEED)
    g_idx = np.where(strata_te == "global")[0]
    l_idx = np.where(strata_te == "local")[0]
    def boot_diffs(idx):
        bs = rng.choice(idx, size=len(idx), replace=True)
        yb = y_te[bs]
        d_auc = auc_rank(p_nest[bs], yb.astype(int)) - auc_rank(p_flat[bs], yb.astype(int))
        d_ll = logloss(yb, p_flat[bs]) - logloss(yb, p_nest[bs])
        return d_auc, d_ll
    bg = [boot_diffs(g_idx) for _ in range(BOOT_N)]
    bl = [boot_diffs(l_idx) for _ in range(BOOT_N)]
    cross_b = np.array([g[0] - l[0] for g, l in zip(bg, bl)])
    glob_b = np.array([g[0] for g in bg]); loc_b = np.array([l[0] for l in bl])
    cal_b = np.array([g[1] for g in bg])

    def est_se_ci(arr, est):
        se = float(arr.std(ddof=1))
        p_raw = float(_norm.logsf(est / se)) if se > 0 else (0.0 if est > 0 else 1.0)
        # logsf returns log p; convert
        p_raw = math.exp(p_raw) if p_raw > -745 else 0.0
        return {"estimate": float(est), "se": se,
                "ci95": [float(np.percentile(arr, 2.5)), float(np.percentile(arr, 97.5))],
                "p_raw_one_sided": p_raw}
    cross_est = (stats["global"]["auc_nested"] - stats["global"]["auc_flat"]) - \
                (stats["local"]["auc_nested"] - stats["local"]["auc_flat"])
    glob_est = stats["global"]["auc_nested"] - stats["global"]["auc_flat"]
    loc_est = stats["local"]["auc_flat"] - stats["local"]["auc_nested"]  # flat-nested (local advantage)
    cal_est = stats["global"]["logloss_flat"] - stats["global"]["logloss_nested"]
    contrasts = {
        "crossover": est_se_ci(cross_b, cross_est),
        "global_auc": est_se_ci(glob_b, glob_est),
        "local_auc_flat_minus_nested": est_se_ci(-loc_b, loc_est),
        "global_calibration_logloss": est_se_ci(cal_b, cal_est),
    }
    # shuffled grouping (5000)
    rng_shuf = np.random.default_rng(SHUFFLE_SEED)
    perm_aucs = []
    Xall_nest = np.vstack([Xtr_nest, Xte_nest])
    for _ in range(SHUFFLE_N):
        perm_aucs.append(shuffled_nested_auc(ctx, train, test, Xall_nest,
                                             None, y_tr, y_te, strata_te,
                                             m_nest["beta"], rng_shuf))
    perm_aucs = np.array(perm_aucs)
    true_global_auc = stats["global"]["auc_nested"]
    p_perm = (1.0 + float((perm_aucs >= true_global_auc).sum())) / (SHUFFLE_N + 1.0)
    contrasts["shuffled_grouping"] = {
        "estimate_auc_above_shuffled_median": float(true_global_auc - np.median(perm_aucs)),
        "p_raw_one_sided": float(p_perm),
        "shuffled_median": float(np.median(perm_aucs)),
        "shuffled_mean": float(perm_aucs.mean()),
        "shuffled_sd": float(perm_aucs.std(ddof=1)),
        "shuffled_min": float(perm_aucs.min()), "shuffled_max": float(perm_aucs.max()),
        "n_perm": SHUFFLE_N,
    }
    # Holm across 5 (all designs one-sided in registered direction:
    # crossover>0, global>0, local(flat-nested)>0, shuffled p_perm, calibration>0)
    raw = {"crossover": contrasts["crossover"]["p_raw_one_sided"],
           "global_auc": contrasts["global_auc"]["p_raw_one_sided"],
           "local_auc": contrasts["local_auc_flat_minus_nested"]["p_raw_one_sided"],
           "shuffled": contrasts["shuffled_grouping"]["p_raw_one_sided"],
           "calibration": contrasts["global_calibration_logloss"]["p_raw_one_sided"]}
    order = sorted(raw, key=lambda k: raw[k])
    holm = {}; running = 0.0
    for i, k in enumerate(order):
        val = min(1.0, (5 - i) * raw[k]); running = max(running, val); holm[k] = running
    for k in contrasts:
        key = {"local_auc_flat_minus_nested": "local_auc",
               "global_calibration_logloss": "calibration",
               "shuffled_grouping": "shuffled"}.get(k, k)
        contrasts[k]["p_holm"] = holm[key]
        contrasts[k]["passes_0p01"] = bool(holm[key] <= 0.01)
    support = bool(all(contrasts[k]["passes_0p01"] for k in contrasts)
                   and cross_est >= 0.02 and glob_est >= 0.01)
    informative = bool(stats["global"]["denials"] >= 100 and stats["local"]["denials"] >= 100)
    return {
        "config": {"n_perm_shuffles": SHUFFLE_N, "n_boot": BOOT_N,
                   "boot_seed": BOOT_SEED, "shuffle_seed": SHUFFLE_SEED, "ridge": RIDGE},
        "design_diag": diag,
        "strata_test": stats,
        "contrasts": contrasts,
        "support_strong_form": support,
        "informative_both_strata_ge100_denials": informative,
        "floors": {"crossover": cross_est, "global": glob_est},
    }


def self_test(out_path):
    rng = np.random.default_rng(4)
    # synthetic arrays through build_design path components:
    # (a) LOO aggregates vs brute force on small example
    vals = np.array([[10.0], [20.0], [30.0], [40.0]])
    grp = np.array([0, 0, 1, 1])
    mask = np.array([True] * 4)
    target = np.zeros((4, 1))
    agg = group_aggregates(vals, grp, mask, target)
    # row0 LOO in group0: other={20} n=1 -> w=1/21 mean20 -> 20/21
    assert abs(agg[0, 0] - 20.0 / 21.0) < 1e-9, agg
    # (b) Newton logistic gradient ~0 at solution on synthetic separable data
    n = 400
    X = rng.normal(size=(n, 3)); y = (X[:, 0] + X[:, 1] > 0).astype(float)
    model = fit_newton(X, y)
    Z = (X - model["mu"]) / model["sd"]
    Z1 = np.column_stack([np.ones(n), Z])
    pr = predict(model, X)
    grad = Z1.T @ (pr - y); grad[1:] += RIDGE * model["beta"][1:]
    assert np.max(np.abs(grad)) < 1e-6, np.max(np.abs(grad))
    # (c) AUC known case
    a = auc_rank(np.array([0.1, 0.4, 0.35, 0.8]), np.array([0, 0, 1, 1]))
    assert abs(a - 0.75) < 1e-12, a
    # (d) end-to-end analyse() on synthetic CSVs with planted group signal
    import os as _os, tempfile as _tf
    def write_csv(path, rows, year):
        hdr = ["activity_year", "lei", "state_code", "county_code", "action_taken",
               "loan_type", "loan_purpose", "lien_status", "occupancy_type",
               "income", "loan_amount", "property_value", "loan_to_value_ratio",
               "debt_to_income_ratio", "applicant_age", "loan_term"]
        with open(path, "w", newline="") as fh:
            w = csv.writer(fh); w.writerow(hdr)
            for r in rows:
                w.writerow(r)
    def synth(year, n, seed):
        r2 = np.random.default_rng(seed)
        rows = []
        for i in range(n):
            st = "ID" if i % 2 else "NH"
            county = f"{r2.integers(1, 6):03d}"
            lei = f"L{int(r2.integers(0, 20)):02d}"
            denied = r2.random() < 0.22
            rows.append([year, lei, st, county, "3" if denied else "1",
                         "1", "1", "1", "1",
                         f"{int(r2.uniform(40, 150))}.0", f"{int(r2.uniform(50, 500))}000.0",
                         f"{int(r2.uniform(100, 800))}000.0", f"{r2.uniform(50, 95):.0f}",
                         "30%-<36%", "35-44", "360"])
        return rows
    d = _tf.mkdtemp()
    p_tr = _os.path.join(d, "tr.csv"); p_te = _os.path.join(d, "te.csv")
    write_csv(p_tr, synth(2024, 3000, 1), 2024)
    write_csv(p_te, synth(2025, 1500, 2), 2025)
    # monkeypatch shuffle/boot counts for self-test speed via module globals in analyse? analyse uses constants; temporarily shrink by direct call with patched globals
    globals()["SHUFFLE_N"] = 5; globals()["BOOT_N"] = 50
    res = analyse(p_tr, p_te)
    assert "contrasts" in res and "global" in res["strata_test"]
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "loo_check": float(agg[0, 0]),
                   "grad_max": float(np.max(np.abs(grad))),
                   "synthetic_global_auc_nested": res["strata_test"]["global"].get("auc_nested")}, fh)
    print("SELF-TEST PASS")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse(args[0], args[1])
    with open(args[2], "w") as fh:
        json.dump(res, fh, indent=2)
    print(json.dumps({"design_diag": res["design_diag"],
                      "strata_test": res["strata_test"],
                      "contrasts": res["contrasts"],
                      "support_strong_form": res["support_strong_form"],
                      "informative": res["informative_both_strata_ge100_denials"]}, indent=2)[:9000])
    print("WROTE", args[2])


if __name__ == "__main__":
    main()
