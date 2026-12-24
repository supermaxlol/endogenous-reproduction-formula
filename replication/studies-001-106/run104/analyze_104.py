#!/usr/bin/env python3
"""Study 104: nested vs flat reporting geometry on HMDA ME/MT.

Fresh holdout retest of Study 102. Frozen before outcome download;
see PREREGISTRATION_104.md. Primary split: train 2023, test 2024.
Registered fallback only if the 2024 request fails: train 2022,
test 2023, same states. Usage: analyze_104.py TRAIN_CSV TEST_CSV
"""
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

SEED_BOOT = 20261220
SEED_SHUFFLE = 20261221
LAMBDA = 10.0
SHRINK_K = 20.0
N_BOOT = 2000
N_SHUFFLE = 1000
CORE = ["log_income", "log_loan_amount", "log_property_value", "ltv",
        "dti", "age_mid", "log_loan_term", "state_mt"]
AGG_VARS = ["dti", "ltv", "log_income", "log_loan_amount"]
FLAT_EXTRA = ["lt2", "lt3", "lt4", "lp_improve", "lp_refi",
              "lp_other_na", "lien2", "occ_nonprimary"]


def to_num(s):
    return pd.to_numeric(
        s.astype(str).str.replace(",", "", regex=False)
         .replace({"NA": np.nan, "Exempt": np.nan, "nan": np.nan,
                   "": np.nan, "None": np.nan}),
        errors="coerce")


def parse_dti(s):
    out = []
    for v in s.astype(str):
        v = v.strip()
        if v in ("NA", "Exempt", "nan", ""):
            out.append(np.nan)
        elif v == "<20%":
            out.append(15.0)
        elif v == "20%-<30%":
            out.append(25.0)
        elif v == "30%-<36%":
            out.append(33.0)
        elif v == "50%-60%":
            out.append(55.0)
        elif v == ">60%":
            out.append(65.0)
        else:
            m = re.fullmatch(r"(\d+(?:\.\d+)?)%?", v)
            out.append(float(m.group(1)) if m else np.nan)
    return np.array(out, dtype=float)


def parse_age(s):
    mp = {"<25": 22.0, "25-34": 29.5, "35-44": 39.5, "45-54": 49.5,
          "55-64": 59.5, "65-74": 69.5, ">74": 80.0}
    return s.astype(str).str.strip().map(mp).to_numpy(dtype=float)


def prepare(df):
    d = pd.DataFrame(index=df.index)
    d["year"] = to_num(df["activity_year"])
    d["lei"] = df["lei"].astype(str).str.strip()
    d["county"] = df["county_code"].astype(str).str.strip()
    d["state"] = df["state_code"].astype(str).str.strip()
    d["action"] = to_num(df["action_taken"])
    d["y"] = (d["action"] == 3).astype(float)
    inc = to_num(df["income"])
    d["log_income"] = np.where(inc > 0, np.log(inc.where(inc > 0)), np.nan)
    la = to_num(df["loan_amount"])
    d["log_loan_amount"] = np.where(la > 0, np.log(la.where(la > 0)), np.nan)
    pv = to_num(df["property_value"])
    d["log_property_value"] = np.where(pv > 0, np.log(pv.where(pv > 0)), np.nan)
    # Data Browser header uses loan_to_value_ratio; static LAR layout
    # uses combined_loan_to_value_ratio. Same field, either name.
    ltv_col = ("loan_to_value_ratio" if "loan_to_value_ratio" in df.columns
               else "combined_loan_to_value_ratio")
    d["ltv"] = to_num(df[ltv_col])
    d["dti"] = parse_dti(df["debt_to_income_ratio"])
    d["age_mid"] = parse_age(df["applicant_age"])
    lt = to_num(df["loan_term"])
    d["log_loan_term"] = np.where(lt > 0, np.log(lt.where(lt > 0)), np.nan)
    d["state_mt"] = (d["state"] == "MT").astype(float)
    loan_type = to_num(df["loan_type"])
    loan_purpose = to_num(df["loan_purpose"])
    d["lt2"] = (loan_type == 2).astype(float)
    d["lt3"] = (loan_type == 3).astype(float)
    d["lt4"] = (loan_type == 4).astype(float)
    d["lp_improve"] = (loan_purpose == 2).astype(float)
    d["lp_refi"] = loan_purpose.isin([31, 32]).astype(float)
    d["lp_other_na"] = loan_purpose.isin([4, 5]).astype(float)
    d["lien2"] = (to_num(df["lien_status"]) == 2).astype(float)
    d["occ_nonprimary"] = (to_num(df["occupancy_type"]) != 1).astype(float)
    return d


def encode(train_labels, test_labels):
    """Integer codes over the union of train/test labels."""
    cats = pd.Index(pd.unique(np.concatenate([train_labels, test_labels])))
    pos = {c: i for i, c in enumerate(cats)}
    tr = np.array([pos[c] for c in train_labels], dtype=np.int64)
    te = np.array([pos[c] for c in test_labels], dtype=np.int64)
    return tr, te, len(cats)


def group_agg(codes_train, codes_test, n_groups, vals_train,
              target_train, target_test):
    """Shrunk group means of AGG_VARS, vectorised with bincount.

    vals_train: (n_train, 4) complete (post-imputation) values.
    Train rows: leave-one-out means. Test rows: full training-period
    group mean; a group unseen in training has sum=count=0 and so
    receives the shrink target exactly. Shrinkage weight n/(n+20)
    toward the per-row target, as registered. Group sizes are those
    of codes_train, so permuting codes_train preserves group sizes.
    """
    counts = np.bincount(codes_train, minlength=n_groups).astype(float)
    sums = np.zeros((n_groups, vals_train.shape[1]))
    for j in range(vals_train.shape[1]):
        sums[:, j] = np.bincount(codes_train, weights=vals_train[:, j],
                                 minlength=n_groups)
    loo_sum = sums[codes_train] - vals_train
    loo_cnt = (counts[codes_train] - 1.0)[:, None]
    Xtr = (loo_sum + SHRINK_K * target_train) / (loo_cnt + SHRINK_K)
    te_sum = sums[codes_test]
    te_cnt = counts[codes_test][:, None]
    Xte = (te_sum + SHRINK_K * target_test) / (te_cnt + SHRINK_K)
    return Xtr, Xte


def fit_logistic(X, y, beta0=None):
    """L2-penalised logistic regression by Newton iterations.

    Features standardised by training mean/sd; lambda=10 on the
    standardised coefficients; intercept unpenalised. Same objective
    as Study 102's L-BFGS-B fit. Converged when the largest absolute
    gradient component is below 1e-9 (max 100 iterations).
    """
    mu, sd = X.mean(axis=0), X.std(axis=0)
    sd = np.where(sd == 0, 1.0, sd)
    Xs = (X - mu) / sd
    n, p = Xs.shape
    Xa = np.hstack([np.ones((n, 1)), Xs])
    pen = np.concatenate([[0.0], np.full(p, LAMBDA)])
    beta = np.zeros(p + 1) if beta0 is None else beta0.astype(float).copy()
    converged = False
    grad_max = np.inf
    it = 0
    for it in range(1, 101):
        z = Xa @ beta
        pr = 1.0 / (1.0 + np.exp(-z))
        grad = -(Xa.T @ (y - pr)) + pen * beta
        grad_max = float(np.max(np.abs(grad)))
        if grad_max < 1e-9:
            converged = True
            break
        w = pr * (1.0 - pr)
        hess = Xa.T @ (Xa * w[:, None]) + np.diag(pen)
        step = np.linalg.solve(hess, grad)
        beta = beta - step
    return {"beta": beta, "mu": mu, "sd": sd, "converged": converged,
            "iterations": it, "grad_max": grad_max}


def predict(model, X):
    z = model["beta"][0] + ((X - model["mu"]) / model["sd"]) @ model["beta"][1:]
    return 1.0 / (1.0 + np.exp(-z))


def auc(y, p):
    y = np.asarray(y)
    n1 = int(y.sum())
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return float("nan")
    r = rankdata(p)
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def logloss(y, p):
    p = np.clip(p, 1e-15, 1 - 1e-15)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def holm(pvals):
    m = len(pvals)
    order = np.argsort(pvals)
    adj = np.empty(m)
    running = 0.0
    for i, idx in enumerate(order):
        running = max(running, (m - i) * pvals[idx])
        adj[idx] = min(1.0, running)
    return adj


def main():
    t_start = time.time()
    train_path, test_path = Path(sys.argv[1]), Path(sys.argv[2])
    raw_train = pd.read_csv(train_path, dtype=str, low_memory=False)
    raw_test = pd.read_csv(test_path, dtype=str, low_memory=False)
    cols_train, cols_test = list(raw_train.columns), list(raw_test.columns)
    d_train, d_test = prepare(raw_train), prepare(raw_test)
    n_raw_train, n_raw_test = len(d_train), len(d_test)

    def clean(d):
        d = d[d["action"].isin([1, 3])].copy()
        bad = d["county"].isin(["NA", "Exempt", "nan", ""]) | \
            d["lei"].isin(["NA", "Exempt", "nan", ""])
        return d[~bad].reset_index(drop=True), int(bad.sum())

    train, n_bad_train = clean(d_train)
    test, n_bad_test = clean(d_test)
    train_years = sorted(train["year"].dropna().unique().tolist())
    test_years = sorted(test["year"].dropna().unique().tolist())
    if train_years == [2023.0] and test_years == [2024.0]:
        split_mode = "primary temporal: train 2023, test 2024"
    elif train_years == [2022.0] and test_years == [2023.0]:
        split_mode = "registered fallback temporal: train 2022, test 2023"
    else:
        raise SystemExit(f"Unregistered year pair: train {train_years} "
                         f"test {test_years}")

    # Winsorise core numerics (except binary state_mt) at train quantiles.
    for v in CORE[:-1]:
        lo, hi = np.nanquantile(train[v], [0.005, 0.995])
        train[v] = train[v].clip(lo, hi)
        test[v] = test[v].clip(lo, hi)
    missing_train = {v: float(train[v].isna().mean()) for v in CORE}
    missing_test = {v: float(test[v].isna().mean()) for v in CORE}
    core_missing_test = test[CORE[:-1]].isna().sum(axis=1).to_numpy()
    for v in CORE:
        med = train[v].median()
        train[v] = train[v].fillna(med)
        test[v] = test[v].fillna(med)

    # Shrink targets: county -> state train mean; LEI -> overall train mean.
    def targets(frame):
        county_t = np.zeros((len(frame), len(AGG_VARS)))
        lei_t = np.zeros((len(frame), len(AGG_VARS)))
        for j, v in enumerate(AGG_VARS):
            state_means = train.groupby("state")[v].mean()
            county_t[:, j] = frame["state"].map(state_means) \
                .fillna(train[v].mean()).to_numpy()
            lei_t[:, j] = train[v].mean()
        return county_t, lei_t

    ctr_t, ltr_t = targets(train)
    cte_t, lte_t = targets(test)

    county_tr, county_te, n_county = encode(
        train["county"].to_numpy(), test["county"].to_numpy())
    lei_tr, lei_te, n_lei = encode(
        train["lei"].to_numpy(), test["lei"].to_numpy())
    agg_vals = train[AGG_VARS].to_numpy(float)
    core_tr = train[CORE].to_numpy(float)
    core_te = test[CORE].to_numpy(float)

    def nested_features(county_codes_tr, lei_codes_tr):
        c_tr, c_te = group_agg(county_codes_tr, county_te, n_county,
                               agg_vals, ctr_t, cte_t)
        l_tr, l_te = group_agg(lei_codes_tr, lei_te, n_lei,
                               agg_vals, ltr_t, lte_t)
        Xtr = np.hstack([core_tr, c_tr, l_tr])
        Xte = np.hstack([core_te, c_te, l_te])
        return Xtr, Xte, c_tr, c_te, l_tr, l_te

    Xtr_n, Xte_n, c_tr, c_te, l_tr, l_te = nested_features(county_tr, lei_tr)
    Xtr_f = np.hstack([core_tr, train[FLAT_EXTRA].to_numpy(float)])
    Xte_f = np.hstack([core_te, test[FLAT_EXTRA].to_numpy(float)])
    assert Xtr_f.shape[1] == Xtr_n.shape[1] == 16

    ytr, yte = train["y"].to_numpy(), test["y"].to_numpy()
    model_f = fit_logistic(Xtr_f, ytr)
    model_n = fit_logistic(Xtr_n, ytr)
    p_f = predict(model_f, Xte_f)
    p_n = predict(model_n, Xte_n)

    # Strata from covariates only (true grouping, held fixed for the
    # shuffled control). Reference means are the shrunk aggregates.
    sd_agg = np.array([train[v].std() for v in AGG_VARS])

    def strata_scores(frame, c_agg, l_agg, ct, lt):
        vals = frame[AGG_VARS].to_numpy(float)
        g = 0.5 * (np.mean(np.abs(c_agg - ct) / sd_agg, axis=1) +
                   np.mean(np.abs(l_agg - lt) / sd_agg, axis=1))
        loc = 0.5 * (np.mean(np.abs(vals - c_agg) / sd_agg, axis=1) +
                     np.mean(np.abs(vals - l_agg) / sd_agg, axis=1))
        return g, loc

    g_tr, l_tr_s = strata_scores(train, c_tr, l_tr, ctr_t, ltr_t)
    g_te, l_te_s = strata_scores(test, c_te, l_te, cte_t, lte_t)
    g_med, l_med = float(np.median(g_tr)), float(np.median(l_tr_s))
    stratum = np.full(len(test), "other", dtype=object)
    stratum[(g_te > g_med) & (l_te_s <= l_med)] = "global"
    stratum[(g_te <= g_med) & (l_te_s > l_med)] = "local"
    stratum[(g_te > g_med) & (l_te_s > l_med)] = "both_high"
    stratum[(g_te <= g_med) & (l_te_s <= l_med)] = "both_low"

    def summarise(mask):
        return {
            "n": int(mask.sum()),
            "positives": int(yte[mask].sum()),
            "denial_rate": float(yte[mask].mean()) if mask.sum() else None,
            "auc_flat": auc(yte[mask], p_f[mask]),
            "auc_nested": auc(yte[mask], p_n[mask]),
            "auc_nested_minus_flat": auc(yte[mask], p_n[mask]) -
                                     auc(yte[mask], p_f[mask]),
            "logloss_flat": logloss(yte[mask], p_f[mask]),
            "logloss_nested": logloss(yte[mask], p_n[mask]),
            "logloss_nested_minus_flat": logloss(yte[mask], p_n[mask]) -
                                         logloss(yte[mask], p_f[mask]),
            "mean_pred_flat": float(p_f[mask].mean()),
            "mean_pred_nested": float(p_n[mask].mean()),
        }

    masks = {name: stratum == name
             for name in ["global", "local", "both_high", "both_low"]}
    masks["overall"] = np.ones(len(test), dtype=bool)
    masks["sparse_missing_ge2"] = core_missing_test >= 2
    summaries = {k: summarise(m) for k, m in masks.items()}

    # Bootstrap within primary strata: AUC differences in both strata
    # and the global log-loss difference on the same global resamples.
    rng = np.random.default_rng(SEED_BOOT)
    t_boot = time.time()

    def boot_stratum(mask, with_logloss=False):
        idx = np.where(mask)[0]
        y_m, pf_m, pn_m = yte[idx], p_f[idx], p_n[idx]
        diffs = np.empty(N_BOOT)
        ll_diffs = np.empty(N_BOOT) if with_logloss else None
        if with_logloss:
            eps = 1e-15
            ll_f = -(y_m * np.log(np.clip(pf_m, eps, 1 - eps)) +
                     (1 - y_m) * np.log(np.clip(1 - pf_m, eps, 1 - eps)))
            ll_n = -(y_m * np.log(np.clip(pn_m, eps, 1 - eps)) +
                     (1 - y_m) * np.log(np.clip(1 - pn_m, eps, 1 - eps)))
            ll_gain = ll_f - ll_n  # positive: nested calibrates better
        for b in range(N_BOOT):
            take = rng.integers(0, len(idx), size=len(idx))
            diffs[b] = auc(y_m[take], pn_m[take]) - auc(y_m[take], pf_m[take])
            if with_logloss:
                ll_diffs[b] = ll_gain[take].mean()
        return diffs, ll_diffs

    boot_g, boot_ll_gain = boot_stratum(masks["global"], with_logloss=True)
    boot_l, _ = boot_stratum(masks["local"])
    boot_cross = boot_g - boot_l
    boot_seconds = time.time() - t_boot

    def contrast(name, estimate, boot):
        sd = float(np.std(boot, ddof=1))
        z = estimate / sd if sd > 0 else float("nan")
        return {"name": name, "estimate": float(estimate),
                "boot_sd": sd, "z": float(z),
                "p_one_sided": float(1 - norm.cdf(z)),
                "ci95": [float(np.quantile(boot, 0.025)),
                         float(np.quantile(boot, 0.975))],
                "boot_frac_le_zero": float(np.mean(boot <= 0))}

    est_g = summaries["global"]["auc_nested_minus_flat"]
    est_l = summaries["local"]["auc_nested_minus_flat"]
    est_ll_gain = (summaries["global"]["logloss_flat"] -
                   summaries["global"]["logloss_nested"])
    contrasts = [
        contrast("crossover_global_minus_local", est_g - est_l, boot_cross),
        contrast("global_nested_minus_flat", est_g, boot_g),
        contrast("local_flat_minus_nested", -est_l, -boot_l),
    ]

    # Shuffled grouping control: permute training county codes and LEI
    # codes independently (group sizes preserved), recompute shrunk
    # aggregates, refit the nested model (warm-started at the true
    # nested coefficients; same objective and convergence rule), score
    # on the true-grouping global stratum and overall.
    rng_sh = np.random.default_rng(SEED_SHUFFLE)
    t_shuffle = time.time()
    sh_global = np.empty(N_SHUFFLE)
    sh_overall = np.empty(N_SHUFFLE)
    sh_converged = 0
    sh_iterations = []
    gmask = masks["global"]
    for s in range(N_SHUFFLE):
        county_perm = rng_sh.permutation(county_tr)
        lei_perm = rng_sh.permutation(lei_tr)
        Xtr_s, Xte_s, *_ = nested_features(county_perm, lei_perm)
        model_s = fit_logistic(Xtr_s, ytr, beta0=model_n["beta"])
        sh_converged += int(model_s["converged"])
        sh_iterations.append(model_s["iterations"])
        p_s = predict(model_s, Xte_s)
        sh_global[s] = auc(yte[gmask], p_s[gmask])
        sh_overall[s] = auc(yte, p_s)
    shuffle_seconds = time.time() - t_shuffle
    true_g = summaries["global"]["auc_nested"]
    p_shuffle = (1 + int(np.sum(sh_global >= true_g))) / (N_SHUFFLE + 1)
    contrasts.append({
        "name": "true_grouping_beats_shuffled_global",
        "estimate": float(true_g - np.median(sh_global)),
        "boot_sd": None, "z": None, "p_one_sided": float(p_shuffle),
        "ci95": None, "boot_frac_le_zero": None})
    contrasts.append(contrast("global_calibration_logloss_flat_minus_nested",
                              est_ll_gain, boot_ll_gain))

    adj = holm([c["p_one_sided"] for c in contrasts])
    for c, a in zip(contrasts, adj):
        c["p_holm"] = float(a)
        c["passes_holm_alpha_0.01"] = bool(a < 0.01)

    unseen_lei = float((~test["lei"].isin(set(train["lei"]))).mean())
    unseen_county = float((~test["county"].isin(set(train["county"]))).mean())
    out = {
        "split_mode": split_mode,
        "train_file": str(train_path), "test_file": str(test_path),
        "n_columns_train": len(cols_train), "n_columns_test": len(cols_test),
        "columns_train": cols_train, "columns_test": cols_test,
        "n_raw_rows_train": int(n_raw_train),
        "n_raw_rows_test": int(n_raw_test),
        "n_excluded_missing_county_or_lei_train": n_bad_train,
        "n_excluded_missing_county_or_lei_test": n_bad_test,
        "train": {"n": int(len(train)), "positives": int(ytr.sum()),
                  "denial_rate": float(ytr.mean()),
                  "counties": int(train["county"].nunique()),
                  "leis": int(train["lei"].nunique()),
                  "by_state": {k: int(v) for k, v in
                               train.groupby("state").size().items()},
                  "denials_by_state": {k: int(v) for k, v in
                                       train.groupby("state")["y"].sum().items()}},
        "test": {"n": int(len(test)), "positives": int(yte.sum()),
                 "denial_rate": float(yte.mean()),
                 "counties": int(test["county"].nunique()),
                 "leis": int(test["lei"].nunique()),
                 "by_state": {k: int(v) for k, v in
                              test.groupby("state").size().items()},
                 "denials_by_state": {k: int(v) for k, v in
                                      test.groupby("state")["y"].sum().items()},
                 "unseen_lei_share": unseen_lei,
                 "unseen_county_share": unseen_county},
        "missing_core_train": missing_train,
        "missing_core_test": missing_test,
        "strata_medians_train": {"global_score": g_med, "local_score": l_med},
        "summaries": summaries,
        "primary_contrasts_holm_family_alpha_0.01": contrasts,
        "magnitude_floors": {
            "crossover_estimate": float(est_g - est_l),
            "crossover_floor": 0.02,
            "crossover_floor_met": bool(est_g - est_l >= 0.02),
            "global_estimate": float(est_g),
            "global_floor": 0.01,
            "global_floor_met": bool(est_g >= 0.01)},
        "shuffled_global_auc": {
            "n_shuffles": N_SHUFFLE,
            "median": float(np.median(sh_global)),
            "mean": float(np.mean(sh_global)),
            "sd": float(np.std(sh_global, ddof=1)),
            "min": float(np.min(sh_global)), "max": float(np.max(sh_global)),
            "q025": float(np.quantile(sh_global, 0.025)),
            "q975": float(np.quantile(sh_global, 0.975)),
            "true": float(true_g),
            "n_shuffled_at_or_above_true": int(np.sum(sh_global >= true_g)),
            "empirical_p": float(p_shuffle),
            "p_floor": 1.0 / (N_SHUFFLE + 1),
            "all_values": [float(v) for v in sh_global]},
        "shuffled_overall_auc": {
            "median": float(np.median(sh_overall)),
            "min": float(np.min(sh_overall)), "max": float(np.max(sh_overall)),
            "true": summaries["overall"]["auc_nested"]},
        "flat_features": CORE + FLAT_EXTRA,
        "nested_features": CORE + [f"county_mean_{v}" for v in AGG_VARS] +
                           [f"lei_mean_{v}" for v in AGG_VARS],
        "lambda": LAMBDA, "shrink_k": SHRINK_K,
        "n_boot": N_BOOT, "seed_boot": SEED_BOOT,
        "seed_shuffle": SEED_SHUFFLE,
        "fit": {"flat": {k: model_f[k] for k in
                         ("converged", "iterations", "grad_max")},
                "nested": {k: model_n[k] for k in
                           ("converged", "iterations", "grad_max")},
                "shuffled_converged_count": sh_converged,
                "shuffled_iterations_median": float(np.median(sh_iterations)),
                "shuffled_iterations_max": int(np.max(sh_iterations))},
        "runtime_seconds": {"bootstrap": boot_seconds,
                            "shuffled_1000_refits": shuffle_seconds,
                            "total": time.time() - t_start},
    }
    out_path = Path(__file__).with_name("results_104.json")
    out_path.write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("columns_train", "columns_test")},
                     indent=2, default=str)[:6000])
    print("WROTE", out_path)


if __name__ == "__main__":
    main()
