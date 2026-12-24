#!/usr/bin/env python3
"""Study 102: nested vs flat reporting geometry on HMDA VT/WY.

Frozen before outcome download; see PREREGISTRATION_102.md.
Train = 2022, test = 2023 if both years present; otherwise the
registered fallback is a stratified 70/30 split of 2023 (seed fixed).
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm, rankdata

SEED = 20261215
LAMBDA = 10.0
SHRINK_K = 20.0
N_BOOT = 2000
N_SHUFFLE = 50
CORE = ["log_income", "log_loan_amount", "log_property_value", "ltv",
        "dti", "age_mid", "log_loan_term", "state_wy"]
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
    d["y"] = (to_num(df["action_taken"]) == 3).astype(float)
    d["action"] = to_num(df["action_taken"])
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
    d["state_wy"] = (d["state"] == "WY").astype(float)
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


def group_agg(train, test, labels_train, labels_test, shrink_target_train,
              shrink_target_test):
    """Shrunk group means of AGG_VARS. Train rows: leave-one-out.
    Test rows: full train group mean; unseen group -> shrink target.
    shrink_target_* are per-row arrays (state mean for county,
    overall mean for LEI), one column per AGG_VAR."""
    Xtr = np.zeros((len(train), len(AGG_VARS)))
    Xte = np.zeros((len(test), len(AGG_VARS)))
    lab_tr = pd.Series(labels_train).reset_index(drop=True)
    lab_te = pd.Series(labels_test).reset_index(drop=True)
    for j, v in enumerate(AGG_VARS):
        vals = train[v].to_numpy(dtype=float)
        s = pd.Series(np.where(np.isnan(vals), 0.0, vals))
        cnt = pd.Series((~np.isnan(vals)).astype(float))
        gsum = s.groupby(lab_tr).transform("sum").to_numpy()
        gcnt = cnt.groupby(lab_tr).transform("sum").to_numpy()
        own = np.where(np.isnan(vals), 0.0, vals)
        own_cnt = (~np.isnan(vals)).astype(float)
        loo_sum = gsum - own
        loo_cnt = gcnt - own_cnt
        Xtr[:, j] = (loo_sum + SHRINK_K * shrink_target_train[:, j]) / \
                    (loo_cnt + SHRINK_K)
        # full-train group stats mapped to test
        stats = pd.DataFrame({"lab": lab_tr, "s": s, "c": cnt}) \
            .groupby("lab").sum()
        te_sum = lab_te.map(stats["s"]).to_numpy(dtype=float)
        te_cnt = lab_te.map(stats["c"]).to_numpy(dtype=float)
        te_sum = np.where(np.isnan(te_sum), 0.0, te_sum)
        te_cnt = np.where(np.isnan(te_cnt), 0.0, te_cnt)
        Xte[:, j] = (te_sum + SHRINK_K * shrink_target_test[:, j]) / \
                    (te_cnt + SHRINK_K)
    return Xtr, Xte


def fit_logistic(X, y):
    mu, sd = X.mean(axis=0), X.std(axis=0)
    sd = np.where(sd == 0, 1.0, sd)
    Xs = (X - mu) / sd
    n, p = Xs.shape

    def obj(beta):
        z = beta[0] + Xs @ beta[1:]
        ll = np.sum(y * z - np.logaddexp(0.0, z))
        pen = 0.5 * LAMBDA * np.sum(beta[1:] ** 2)
        pr = 1.0 / (1.0 + np.exp(-z))
        grad = np.empty(p + 1)
        grad[0] = -np.sum(y - pr)
        grad[1:] = -(Xs.T @ (y - pr)) + LAMBDA * beta[1:]
        return -(ll - pen), grad

    res = minimize(obj, np.zeros(p + 1), jac=True, method="L-BFGS-B",
                   options={"maxiter": 500, "ftol": 1e-12, "gtol": 1e-8})
    return res.x, mu, sd, bool(res.success)


def predict(model, X):
    beta, mu, sd, _ = model
    z = beta[0] + ((X - mu) / sd) @ beta[1:]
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
    path = Path(sys.argv[1])
    raw = pd.read_csv(path, dtype=str, low_memory=False)
    cols = list(raw.columns)
    d = prepare(raw)
    n_raw = len(d)
    d = d[d["action"].isin([1, 3])].copy()
    bad_geo = d["county"].isin(["NA", "Exempt", "nan", ""]) | \
        d["lei"].isin(["NA", "Exempt", "nan", ""])
    n_bad_geo = int(bad_geo.sum())
    d = d[~bad_geo].reset_index(drop=True)

    years = sorted(d["year"].dropna().unique().tolist())
    if 2022 in years and 2023 in years:
        train = d[d["year"] == 2022].reset_index(drop=True)
        test = d[d["year"] == 2023].reset_index(drop=True)
        split_mode = "temporal: train 2022, test 2023"
    else:
        rng = np.random.default_rng(SEED)
        idx = np.arange(len(d))
        test_idx = []
        for key, grp in d.groupby(["y", "state"]).groups.items():
            g = np.array(sorted(grp))
            rng.shuffle(g)
            test_idx.extend(g[: int(round(0.30 * len(g)))].tolist())
        test_mask = np.zeros(len(d), dtype=bool)
        test_mask[sorted(test_idx)] = True
        train = d[~test_mask].reset_index(drop=True)
        test = d[test_mask].reset_index(drop=True)
        split_mode = "fallback stratified 70/30 (seed 20261215)"

    # Winsorise core numerics (except binary state_wy) at train quantiles.
    for v in CORE[:-1]:
        lo, hi = np.nanquantile(train[v], [0.005, 0.995])
        train[v] = train[v].clip(lo, hi)
        test[v] = test[v].clip(lo, hi)
    # Train-median imputation for core (both models identical core).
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

    def nested_features(county_lab_tr, lei_lab_tr):
        c_tr, c_te = group_agg(train, test, county_lab_tr, test["county"],
                               ctr_t, cte_t)
        l_tr, l_te = group_agg(train, test, lei_lab_tr, test["lei"],
                               ltr_t, lte_t)
        Xtr = np.hstack([train[CORE].to_numpy(float), c_tr, l_tr])
        Xte = np.hstack([test[CORE].to_numpy(float), c_te, l_te])
        return Xtr, Xte, c_tr, c_te, l_tr, l_te

    Xtr_n, Xte_n, c_tr, c_te, l_tr, l_te = nested_features(
        train["county"].to_numpy(), train["lei"].to_numpy())
    Xtr_f = np.hstack([train[CORE].to_numpy(float),
                       train[FLAT_EXTRA].to_numpy(float)])
    Xte_f = np.hstack([test[CORE].to_numpy(float),
                       test[FLAT_EXTRA].to_numpy(float)])
    assert Xtr_f.shape[1] == Xtr_n.shape[1] == 16

    ytr, yte = train["y"].to_numpy(), test["y"].to_numpy()
    model_f = fit_logistic(Xtr_f, ytr)
    model_n = fit_logistic(Xtr_n, ytr)
    p_f = predict(model_f, Xte_f)
    p_n = predict(model_n, Xte_n)

    # Strata from covariates only. Group reference = shrunk train means
    # (test: full-train shrunk; train: leave-one-out shrunk).
    sd_agg = np.array([train[v].std() for v in AGG_VARS])

    def strata_scores(frame, c_agg, l_agg):
        vals = frame[AGG_VARS].to_numpy(float)
        # extremity: county vs state mean, LEI vs overall mean
        if frame is train:
            ct, lt = ctr_t, ltr_t
        else:
            ct, lt = cte_t, lte_t
        g = 0.5 * (np.mean(np.abs(c_agg - ct) / sd_agg, axis=1) +
                   np.mean(np.abs(l_agg - lt) / sd_agg, axis=1))
        loc = 0.5 * (np.mean(np.abs(vals - c_agg) / sd_agg, axis=1) +
                     np.mean(np.abs(vals - l_agg) / sd_agg, axis=1))
        return g, loc

    g_tr, l_tr_s = strata_scores(train, c_tr, l_tr)
    g_te, l_te_s = strata_scores(test, c_te, l_te)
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
            "mean_pred_flat": float(p_f[mask].mean()),
            "mean_pred_nested": float(p_n[mask].mean()),
        }

    masks = {name: stratum == name
             for name in ["global", "local", "both_high", "both_low"]}
    masks["overall"] = np.ones(len(test), dtype=bool)
    masks["sparse_missing_ge2"] = core_missing_test >= 2
    summaries = {k: summarise(m) for k, m in masks.items()}

    # Bootstrap AUC differences within primary strata.
    rng = np.random.default_rng(SEED)

    def boot_diff(mask):
        idx = np.where(mask)[0]
        diffs = np.empty(N_BOOT)
        for b in range(N_BOOT):
            take = rng.choice(idx, size=len(idx), replace=True)
            diffs[b] = auc(yte[take], p_n[take]) - auc(yte[take], p_f[take])
        return diffs

    boot_g = boot_diff(masks["global"])
    boot_l = boot_diff(masks["local"])
    boot_cross = boot_g - boot_l

    def contrast(name, estimate, boot):
        sd = float(np.std(boot, ddof=1))
        z = estimate / sd if sd > 0 else float("nan")
        return {"name": name, "estimate": float(estimate),
                "boot_sd": sd, "z": float(z),
                "p_one_sided": float(1 - norm.cdf(z)),
                "ci95": [float(np.quantile(boot, 0.025)),
                         float(np.quantile(boot, 0.975))]}

    est_g = summaries["global"]["auc_nested_minus_flat"]
    est_l = summaries["local"]["auc_nested_minus_flat"]
    contrasts = [
        contrast("crossover_global_minus_local", est_g - est_l, boot_cross),
        contrast("global_nested_minus_flat", est_g, boot_g),
        contrast("local_flat_minus_nested", -est_l, -boot_l),
    ]

    # Shuffled grouping control: permute train county and LEI labels
    # independently (group sizes preserved), refit nested, score on
    # true-grouping global stratum and overall.
    rng_sh = np.random.default_rng(SEED + 1)
    sh_global, sh_overall = [], []
    for _ in range(N_SHUFFLE):
        county_perm = rng_sh.permutation(train["county"].to_numpy())
        lei_perm = rng_sh.permutation(train["lei"].to_numpy())
        Xtr_s, Xte_s, *_ = nested_features(county_perm, lei_perm)
        model_s = fit_logistic(Xtr_s, ytr)
        p_s = predict(model_s, Xte_s)
        sh_global.append(auc(yte[masks["global"]], p_s[masks["global"]]))
        sh_overall.append(auc(yte, p_s))
    true_g = summaries["global"]["auc_nested"]
    p_shuffle = (1 + sum(1 for a in sh_global if a >= true_g)) / (N_SHUFFLE + 1)
    contrasts.append({
        "name": "true_grouping_beats_shuffled_global",
        "estimate": float(true_g - np.median(sh_global)),
        "boot_sd": None, "z": None, "p_one_sided": float(p_shuffle),
        "ci95": None})

    adj = holm([c["p_one_sided"] for c in contrasts])
    for c, a in zip(contrasts, adj):
        c["p_holm"] = float(a)

    unseen_lei = float((~test["lei"].isin(set(train["lei"]))).mean())
    unseen_county = float((~test["county"].isin(set(train["county"]))).mean())
    out = {
        "split_mode": split_mode,
        "columns": cols,
        "n_raw_rows": int(n_raw),
        "n_excluded_missing_county_or_lei": n_bad_geo,
        "train": {"n": int(len(train)), "positives": int(ytr.sum()),
                  "denial_rate": float(ytr.mean()),
                  "counties": int(train["county"].nunique()),
                  "leis": int(train["lei"].nunique()),
                  "by_state": train.groupby("state").size().to_dict()},
        "test": {"n": int(len(test)), "positives": int(yte.sum()),
                 "denial_rate": float(yte.mean()),
                 "counties": int(test["county"].nunique()),
                 "leis": int(test["lei"].nunique()),
                 "by_state": test.groupby("state").size().to_dict(),
                 "unseen_lei_share": unseen_lei,
                 "unseen_county_share": unseen_county},
        "missing_core_train": missing_train,
        "missing_core_test": missing_test,
        "strata_medians_train": {"global_score": g_med, "local_score": l_med},
        "summaries": summaries,
        "primary_contrasts_holm_family_alpha_0.01": contrasts,
        "shuffled_global_auc": {
            "n_shuffles": N_SHUFFLE,
            "median": float(np.median(sh_global)),
            "min": float(np.min(sh_global)), "max": float(np.max(sh_global)),
            "true": float(true_g), "empirical_p": float(p_shuffle)},
        "shuffled_overall_auc": {
            "median": float(np.median(sh_overall)),
            "min": float(np.min(sh_overall)), "max": float(np.max(sh_overall)),
            "true": summaries["overall"]["auc_nested"]},
        "flat_features": CORE + FLAT_EXTRA,
        "nested_features": CORE + [f"county_mean_{v}" for v in AGG_VARS] +
                           [f"lei_mean_{v}" for v in AGG_VARS],
        "lambda": LAMBDA, "shrink_k": SHRINK_K,
        "n_boot": N_BOOT, "seed": SEED,
        "fit_success": {"flat": model_f[3], "nested": model_n[3]},
    }
    out_path = Path(__file__).with_name("results_102.json")
    out_path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
