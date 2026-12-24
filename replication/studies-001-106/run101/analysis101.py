#!/usr/bin/env python3
"""Study 101 primary analysis, per PREREGISTRATION_101.md (hashed first)."""
import hashlib, json, os
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
QUARTERS = ["2023q1", "2023q2", "2023q3", "2023q4", "2024q1",
            "2024q2", "2024q3", "2024q4", "2025q1", "2025q2"]
rng = np.random.default_rng(101)


def load_sub(q):
    df = pd.read_csv(os.path.join(DATA, f"{q}_sub.txt"), sep="\t",
                     dtype=str, low_memory=False,
                     usecols=["adsh", "cik", "afs", "form", "period",
                              "filed", "prevrpt", "nciks"])
    df["quarter"] = q
    return df


def parse_date(s):
    return pd.to_datetime(s, format="%Y%m%d", errors="coerce")


def auc(y, score):
    y = np.asarray(y); score = np.asarray(score, dtype=float)
    n1 = y.sum(); n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    ranks = stats.rankdata(score)
    return (ranks[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def fit_logistic(X, y, iters=100):
    X = np.asarray(X, float); y = np.asarray(y, float)
    beta = np.zeros(X.shape[1])
    for _ in range(iters):
        eta = X @ beta
        p = 1 / (1 + np.exp(-eta))
        W = p * (1 - p)
        g = X.T @ (y - p)
        H = (X * W[:, None]).T @ X
        step = np.linalg.solve(H + 1e-10 * np.eye(len(beta)), g)
        beta += step
        if np.max(np.abs(step)) < 1e-10:
            break
    p = 1 / (1 + np.exp(-(X @ beta)))
    return beta, p


def cluster_se(X, y, p, clusters):
    X = np.asarray(X, float); y = np.asarray(y, float)
    W = p * (1 - p)
    H = (X * W[:, None]).T @ X
    bread = np.linalg.inv(H)
    scores = X * (y - p)[:, None]
    meat = np.zeros((X.shape[1], X.shape[1]))
    cdf = pd.DataFrame(scores)
    cdf["c"] = np.asarray(clusters)
    cs = cdf.groupby("c").sum().values
    meat = cs.T @ cs
    cov = bread @ meat @ bread
    return np.sqrt(np.diag(cov)), cov


def holm(pvals):
    p = np.asarray(pvals, float); m = len(p)
    order = np.argsort(p)
    adj = np.empty(m); running = 0.0
    for rank, idx in enumerate(order):
        val = (m - rank) * p[idx]
        running = max(running, val)
        adj[idx] = min(1.0, running)
    return adj


def quantiles(x):
    x = np.asarray(x, float)
    return dict(n=int(len(x)), mean=float(np.mean(x)), sd=float(np.std(x, ddof=1)),
                min=float(np.min(x)), p10=float(np.percentile(x, 10)),
                p25=float(np.percentile(x, 25)), median=float(np.median(x)),
                p75=float(np.percentile(x, 75)), p90=float(np.percentile(x, 90)),
                max=float(np.max(x)))


def main():
    R = {}
    subs = {q: load_sub(q) for q in QUARTERS}
    R["sub_rows"] = {q: int(len(subs[q])) for q in QUARTERS}
    for q in QUARTERS:
        subs[q]["period_dt"] = parse_date(subs[q]["period"])
        subs[q]["filed_dt"] = parse_date(subs[q]["filed"])

    cohort_raw = pd.concat([subs["2023q1"], subs["2023q2"]], ignore_index=True)
    volume = cohort_raw.groupby("cik").size().rename("volume_raw")
    flow = {"cohort_quarter_rows_all_forms": int(len(cohort_raw))}
    coh = cohort_raw[cohort_raw["form"].isin(["10-K", "10-Q"])].copy()
    flow["rows_10k_10q"] = int(len(coh))
    flow["rows_by_form"] = coh["form"].value_counts().to_dict()
    bad_date = coh["period_dt"].isna() | coh["filed_dt"].isna()
    flow["excluded_missing_dates"] = int(bad_date.sum())
    coh = coh[~bad_date].copy()
    coh["lag"] = (coh["filed_dt"] - coh["period_dt"]).dt.days
    bad_lag = (coh["lag"] < 0) | (coh["lag"] > 365)
    flow["excluded_lag_outside_0_365"] = int(bad_lag.sum())
    flow["lag_excluded_values"] = sorted(coh.loc[bad_lag, "lag"].astype(int).tolist())
    coh = coh[~bad_lag].copy()
    coh = coh.sort_values(["cik", "period", "form", "filed_dt", "adsh"])
    dup = coh.duplicated(subset=["cik", "period", "form"], keep="first")
    flow["duplicates_dropped"] = int(dup.sum())
    coh = coh[~dup].copy().reset_index(drop=True)
    coh["unit"] = np.arange(len(coh))
    coh["log_volume"] = np.log1p(coh["cik"].map(volume).astype(float))
    coh["afs_cat"] = coh["afs"].fillna("missing").replace("", "missing")
    flow["final_units"] = int(len(coh))
    flow["final_registrants"] = int(coh["cik"].nunique())
    flow["units_by_form"] = coh["form"].value_counts().to_dict()
    flow["units_by_cohort_quarter"] = coh["quarter"].value_counts().to_dict()
    flow["max_cohort_filed"] = str(coh["filed_dt"].max().date())
    flow["min_cohort_filed"] = str(coh["filed_dt"].min().date())
    flow["units_per_registrant"] = quantiles(coh.groupby("cik").size().values)
    R["cohort_flow"] = flow
    R["lag_by_form"] = {f: quantiles(g["lag"].values)
                        for f, g in coh.groupby("form")}
    R["afs_counts"] = coh["afs_cat"].value_counts().to_dict()

    # ---- amendments & linkage ----
    all_sub = pd.concat([subs[q] for q in QUARTERS], ignore_index=True)
    amend = all_sub[all_sub["form"].isin(["10-K/A", "10-Q/A"])].copy()
    amend["base_form"] = amend["form"].str.replace("/A", "", regex=False)
    R["amendment_rows_followup"] = {
        "total": int(len(amend)),
        "by_form": amend["form"].value_counts().to_dict(),
        "by_quarter": amend["quarter"].value_counts().sort_index().to_dict(),
        "missing_dates": int((amend["period_dt"].isna() |
                              amend["filed_dt"].isna()).sum())}
    amend = amend[amend["period_dt"].notna() & amend["filed_dt"].notna()].copy()

    def link(amend_df):
        m = amend_df.merge(
            coh[["unit", "cik", "period", "form", "filed_dt"]].rename(
                columns={"form": "base_form", "filed_dt": "orig_filed"}),
            on=["cik", "period", "base_form"], how="inner",
            suffixes=("_amend", ""))
        m["latency"] = (m["filed_dt"] - m["orig_filed"]).dt.days
        return m

    linked_all = link(amend)
    R["linkage_diagnostics"] = {
        "amendment_rows_matching_cohort_key_any_date": int(len(linked_all)),
        "matched_filed_on_or_before_original":
            int((linked_all["latency"] <= 0).sum()),
        "matched_within_730d":
            int(((linked_all["latency"] > 0) &
                 (linked_all["latency"] <= 730)).sum()),
        "matched_after_730d": int((linked_all["latency"] > 730).sum()),
        "amendment_rows_with_no_cohort_key_match":
            int(len(amend) - amend.merge(
                coh[["cik", "period", "form"]].rename(
                    columns={"form": "base_form"}).drop_duplicates(),
                on=["cik", "period", "base_form"], how="inner").shape[0])}
    linked = linked_all[(linked_all["latency"] > 0) &
                        (linked_all["latency"] <= 730)].copy()
    first = (linked.sort_values(["unit", "filed_dt", "adsh"])
             .groupby("unit").first().reset_index())
    counts = linked.groupby("unit").size().rename("n_amendments")
    coh = coh.merge(first[["unit", "adsh", "filed_dt", "latency", "quarter"]]
                    .rename(columns={"adsh": "amend_adsh",
                                     "filed_dt": "amend_filed",
                                     "quarter": "amend_quarter"}),
                    on="unit", how="left", suffixes=("", "_amend"))
    coh = coh.merge(counts, on="unit", how="left")
    coh["n_amendments"] = coh["n_amendments"].fillna(0).astype(int)
    coh["y"] = (coh["n_amendments"] > 0).astype(int)

    R["linkage_rate"] = {
        "pooled": dict(units=int(len(coh)), amended=int(coh["y"].sum()),
                       rate=float(coh["y"].mean())),
        "by_form": {f: dict(units=int(len(g)), amended=int(g["y"].sum()),
                            rate=float(g["y"].mean()))
                    for f, g in coh.groupby("form")},
        "by_cohort_quarter": {q: dict(units=int(len(g)),
                                      amended=int(g["y"].sum()),
                                      rate=float(g["y"].mean()))
                              for q, g in coh.groupby("quarter")},
        "amendments_per_amended_unit":
            quantiles(coh.loc[coh["y"] == 1, "n_amendments"].values),
        "units_with_2plus_amendments":
            int((coh["n_amendments"] >= 2).sum())}
    lat = coh.loc[coh["y"] == 1]
    R["correction_latency_days"] = {
        "pooled": quantiles(lat["latency"].values),
        "by_form": {f: quantiles(g["latency"].values)
                    for f, g in lat.groupby("form")},
        "share_within_90d": float((lat["latency"] <= 90).mean()),
        "share_within_180d": float((lat["latency"] <= 180).mean()),
        "share_within_365d": float((lat["latency"] <= 365).mean())}
    # amendment rate by lag quartile within form (descriptive, full cohort)
    lq = {}
    for f, g in coh.groupby("form"):
        qs = np.percentile(g["lag"], [25, 50, 75])
        bins = np.digitize(g["lag"], qs)
        lq[f] = dict(quartile_cutpoints=qs.tolist(),
                     rates=[float(g["y"].values[bins == i].mean())
                            for i in range(4)],
                     ns=[int((bins == i).sum()) for i in range(4)],
                     amended=[int(g["y"].values[bins == i].sum())
                              for i in range(4)])
    R["amendment_rate_by_lag_quartile_within_form"] = lq

    # ---- shuffled linkage control ----
    shuffled_rates = []
    amend_ciks = amend["cik"].values.copy()
    for _ in range(999):
        a = amend.copy()
        a["cik"] = rng.permutation(amend_ciks)
        m = link(a)
        m = m[(m["latency"] > 0) & (m["latency"] <= 730)]
        shuffled_rates.append(m["unit"].nunique() / len(coh))
    shuffled_rates = np.array(shuffled_rates)
    R["shuffled_linkage_control"] = dict(
        permutations=999, true_rate=float(coh["y"].mean()),
        shuffled_mean=float(shuffled_rates.mean()),
        shuffled_sd=float(shuffled_rates.std(ddof=1)),
        shuffled_p95=float(np.percentile(shuffled_rates, 95)),
        shuffled_max=float(shuffled_rates.max()),
        empirical_p=float((1 + (shuffled_rates >= coh["y"].mean()).sum()) / 1000))

    # ---- design matrix builder ----
    def build(train, test, lag_feature="z"):
        counts_afs = train["afs_cat"].value_counts()
        kept = [c for c, n in counts_afs.items() if n >= 50]
        has_other = any(n < 50 for n in counts_afs.values)
        cats = kept + (["other"] if has_other else [])
        reference = counts_afs.index[0]
        if reference not in cats:
            reference = cats[0]
        lag_stats = {f: (g["lag"].mean(), g["lag"].std(ddof=1))
                     for f, g in train.groupby("form")}

        def design(df, with_lag):
            cols = [np.ones(len(df))]
            names = ["intercept"]
            afs_mapped = df["afs_cat"].where(df["afs_cat"].isin(kept), "other")
            for c in cats:
                if c == reference:
                    continue
                cols.append((afs_mapped == c).astype(float).values)
                names.append(f"afs_{c}")
            cols.append((df["form"] == "10-K").astype(float).values)
            names.append("form_10K")
            cols.append(df["log_volume"].values); names.append("log_volume")
            if with_lag:
                if lag_feature == "z":
                    z = np.array([(row.lag - lag_stats[row.form][0]) /
                                  lag_stats[row.form][1]
                                  for row in df.itertuples()])
                elif lag_feature == "log":
                    z = np.log1p(df["lag"].values.astype(float))
                cols.append(z); names.append("lag_feature")
            return np.column_stack(cols), names
        return design

    def evaluate(train, test, lag_feature="z"):
        design = build(train, test, lag_feature)
        Xtr_s, names_s = design(train, False)
        Xtr_f, names_f = design(train, True)
        Xte_s, _ = design(test, False)
        Xte_f, _ = design(test, True)
        b_s, _ = fit_logistic(Xtr_s, train["y"].values)
        b_f, p_tr_f = fit_logistic(Xtr_f, train["y"].values)
        score_s = Xte_s @ b_s
        score_f = Xte_f @ b_f
        out = dict(names_simpler=names_s, names_full=names_f,
                   beta_simpler=b_s.tolist(), beta_full=b_f.tolist(),
                   auc_simpler=float(auc(test["y"], score_s)),
                   auc_full=float(auc(test["y"], score_f)),
                   by_form={})
        out["auc_diff"] = out["auc_full"] - out["auc_simpler"]
        for f in ["10-K", "10-Q"]:
            m = (test["form"] == f).values
            out["by_form"][f] = dict(
                n=int(m.sum()), amended=int(test["y"].values[m].sum()),
                rate=float(test["y"].values[m].mean()),
                auc_simpler=float(auc(test["y"].values[m], score_s[m])),
                auc_full=float(auc(test["y"].values[m], score_f[m])))
            out["by_form"][f]["auc_diff"] = (out["by_form"][f]["auc_full"] -
                                             out["by_form"][f]["auc_simpler"])
        return out, (score_s, score_f, b_f, Xtr_f, p_tr_f, design)

    # primary registrant holdout
    def split_side(cik):
        return hashlib.sha256(str(cik).encode()).digest()[0] % 2
    coh["side"] = coh["cik"].map(split_side)
    train = coh[coh["side"] == 0].copy()
    test = coh[coh["side"] == 1].copy()
    R["primary_split"] = dict(
        train_units=int(len(train)), train_registrants=int(train["cik"].nunique()),
        train_amended=int(train["y"].sum()), train_rate=float(train["y"].mean()),
        holdout_units=int(len(test)),
        holdout_registrants=int(test["cik"].nunique()),
        holdout_amended=int(test["y"].sum()),
        holdout_rate=float(test["y"].mean()),
        registrant_overlap=int(len(set(train["cik"]) & set(test["cik"]))))
    prim, aux = evaluate(train, test)
    score_s, score_f, b_f, Xtr_f, p_tr_f, design = aux
    R["primary_holdout"] = prim

    # lag coefficient cluster-robust (training fit)
    se, _ = cluster_se(Xtr_f, train["y"].values, p_tr_f, train["cik"].values)
    lag_idx = prim["names_full"].index("lag_feature")
    zstat = b_f[lag_idx] / se[lag_idx]
    R["lag_coefficient_training"] = dict(
        beta=float(b_f[lag_idx]), cluster_se=float(se[lag_idx]),
        z=float(zstat), p_two_sided=float(2 * stats.norm.sf(abs(zstat))),
        odds_ratio_per_within_form_sd=float(np.exp(b_f[lag_idx])),
        all_beta=dict(zip(prim["names_full"], b_f.tolist())),
        all_cluster_se=dict(zip(prim["names_full"], se.tolist())))

    # cluster bootstrap by cik on holdout
    test = test.reset_index(drop=True)
    y_te = test["y"].values
    form_te = test["form"].values
    clusters = test.groupby("cik").indices
    cluster_keys = list(clusters.keys())
    cluster_idx = [clusters[k] for k in cluster_keys]
    boot = {"pooled": [], "10-K": [], "10-Q": []}
    for _ in range(2000):
        pick = rng.integers(0, len(cluster_idx), len(cluster_idx))
        idx = np.concatenate([cluster_idx[i] for i in pick])
        boot["pooled"].append(auc(y_te[idx], score_f[idx]) -
                              auc(y_te[idx], score_s[idx]))
        for f in ["10-K", "10-Q"]:
            m = form_te[idx] == f
            boot[f].append(auc(y_te[idx][m], score_f[idx][m]) -
                           auc(y_te[idx][m], score_s[idx][m]))
    boot_res = {}
    for k, vals in boot.items():
        v = np.array(vals); v = v[~np.isnan(v)]
        boot_res[k] = dict(
            resamples=int(len(v)), mean=float(v.mean()), sd=float(v.std(ddof=1)),
            ci95=[float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
            ci99=[float(np.percentile(v, 0.5)), float(np.percentile(v, 99.5))],
            p_two_sided=float(2 * min((v <= 0).mean(), (v >= 0).mean())))
    R["cluster_bootstrap_auc_diff"] = boot_res

    # Holm family: pooled, 10K, 10Q, lag coefficient
    p_family = [boot_res["pooled"]["p_two_sided"],
                boot_res["10-K"]["p_two_sided"],
                boot_res["10-Q"]["p_two_sided"],
                R["lag_coefficient_training"]["p_two_sided"]]
    R["holm_family_alpha_0.01"] = dict(
        tests=["pooled_auc_diff", "10K_auc_diff", "10Q_auc_diff",
               "lag_coefficient"],
        p_raw=p_family, p_holm=holm(p_family).tolist())

    # shuffled lag control on holdout (coefficients fixed)
    Xte_f, names_f = design(test, True)
    lag_col = names_f.index("lag_feature")
    base_auc_s = auc(y_te, score_s)
    shuf_diffs = []
    lag_vals = Xte_f[:, lag_col].copy()
    for _ in range(999):
        Xp = Xte_f.copy()
        for f in ["10-K", "10-Q"]:
            m = form_te == f
            Xp[m, lag_col] = rng.permutation(lag_vals[m])
        shuf_diffs.append(auc(y_te, Xp @ b_f) - base_auc_s)
    shuf_diffs = np.array(shuf_diffs)
    R["shuffled_lag_control"] = dict(
        permutations=999, true_auc_diff=float(prim["auc_diff"]),
        shuffled_mean=float(shuf_diffs.mean()),
        shuffled_sd=float(shuf_diffs.std(ddof=1)),
        shuffled_p95=float(np.percentile(shuf_diffs, 95)),
        shuffled_max=float(shuf_diffs.max()),
        empirical_p=float((1 + (shuf_diffs >= prim["auc_diff"]).sum()) / 1000))

    # secondary time holdout
    tr_t = coh[coh["quarter"] == "2023q1"].copy()
    te_t = coh[coh["quarter"] == "2023q2"].copy()
    time_res, _ = evaluate(tr_t, te_t)
    R["secondary_time_holdout"] = dict(
        train_units=int(len(tr_t)), test_units=int(len(te_t)),
        registrant_overlap=int(len(set(tr_t["cik"]) & set(te_t["cik"]))),
        test_registrants=int(te_t["cik"].nunique()), **time_res)

    # exploratory log-lag
    log_res, _ = evaluate(train, test, lag_feature="log")
    R["exploratory_log_lag"] = log_res

    # save cohort + linked pairs for secondary num analysis
    coh_out = coh[["unit", "adsh", "cik", "form", "period", "filed", "lag",
                   "afs_cat", "quarter", "side", "y", "n_amendments",
                   "amend_adsh", "latency"]].copy()
    coh_out.to_csv(os.path.join(HERE, "cohort101.csv"), index=False)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", "results101.json"), "w") as f:
        json.dump(R, f, indent=2, default=str)
    print(json.dumps(R, indent=2, default=str))


if __name__ == "__main__":
    main()
