#!/usr/bin/env python3
"""Study 105 analysis, per PREREGISTRATION_105.md (hashed before extraction).

Two stages, both fixed before any fresh-cohort outcome was examined:
  cohort  -- build cohort + amendment linkage from sub.txt members,
             write cohort105.csv (determines which num.txt quarters
             and adsh rows are needed; no model is fitted here)
  final   -- numeric matching, primary outcome, holdout models,
             Holm family, controls, descriptives; run once.
"""
import hashlib, json, os, sys
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.environ.get("STUDY105_HOME", os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(HERE, "data")
PRE_QUARTERS = ["2021q3", "2021q4"]
COHORT_QUARTERS = ["2022q1", "2022q2"]
FOLLOW_QUARTERS = ["2022q1", "2022q2", "2022q3", "2022q4", "2023q1",
                   "2023q2", "2023q3", "2023q4", "2024q1", "2024q2"]
ALL_SUB_QUARTERS = PRE_QUARTERS + FOLLOW_QUARTERS
SEED = 105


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
    n1 = int(y.sum()); n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return float("nan")
    ranks = stats.rankdata(score)
    return float((ranks[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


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
    cdf = pd.DataFrame(scores)
    cdf["c"] = np.asarray(clusters)
    cs = cdf.groupby("c").sum().values
    cov = bread @ (cs.T @ cs) @ bread
    return np.sqrt(np.diag(cov)), cov


def holm(pvals):
    p = np.asarray(pvals, float); m = len(p)
    order = np.argsort(p)
    adj = np.empty(m); running = 0.0
    for rank, idx in enumerate(order):
        running = max(running, (m - rank) * p[idx])
        adj[idx] = min(1.0, running)
    return adj


def quantiles(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    if len(x) == 0:
        return dict(n=0)
    return dict(n=int(len(x)), mean=float(np.mean(x)),
                sd=float(np.std(x, ddof=1)) if len(x) > 1 else 0.0,
                min=float(np.min(x)), p10=float(np.percentile(x, 10)),
                p25=float(np.percentile(x, 25)), median=float(np.median(x)),
                p75=float(np.percentile(x, 75)), p90=float(np.percentile(x, 90)),
                max=float(np.max(x)))


def split_side(cik):
    return hashlib.sha256(f"105:{cik}".encode()).digest()[0] % 2


# ---------------------------------------------------------------- cohort
def build_cohort():
    R = {}
    subs = {q: load_sub(q) for q in ALL_SUB_QUARTERS}
    R["sub_rows"] = {q: int(len(subs[q])) for q in ALL_SUB_QUARTERS}
    for q in ALL_SUB_QUARTERS:
        subs[q]["period_dt"] = parse_date(subs[q]["period"])
        subs[q]["filed_dt"] = parse_date(subs[q]["filed"])

    # cleaned competitor: pre-period non-amended volume (2021Q3-Q4 only)
    pre = pd.concat([subs[q] for q in PRE_QUARTERS], ignore_index=True)
    pre_nonamend = pre[~pre["form"].str.contains("/A", na=False)]
    pre_volume = pre_nonamend.groupby("cik").size().rename("pre_volume_raw")
    R["preperiod"] = dict(
        quarters=PRE_QUARTERS, rows_all_forms=int(len(pre)),
        rows_nonamended=int(len(pre_nonamend)),
        registrants_nonamended=int(pre_nonamend["cik"].nunique()),
        max_filed=str(pre["filed_dt"].max().date()))

    cohort_raw = pd.concat([subs[q] for q in COHORT_QUARTERS], ignore_index=True)
    flow = {"cohort_quarter_rows_all_forms": int(len(cohort_raw))}
    coh = cohort_raw[cohort_raw["form"].isin(["10-K", "10-Q"])].copy()
    flow["rows_10k_10q"] = int(len(coh))
    flow["rows_by_form"] = {k: int(v) for k, v in coh["form"].value_counts().items()}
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
    coh["pre_volume_raw"] = coh["cik"].map(pre_volume).fillna(0).astype(float)
    coh["log_pre_volume"] = np.log1p(coh["pre_volume_raw"])
    nciks_num = pd.to_numeric(coh["nciks"], errors="coerce")
    flow["nciks_missing_or_nonpositive"] = int((nciks_num.isna() | (nciks_num <= 0)).sum())
    coh["log_nciks"] = np.where(nciks_num > 0, np.log(nciks_num), 0.0)
    coh["afs_cat"] = coh["afs"].fillna("missing").replace("", "missing")
    coh["side"] = coh["cik"].map(split_side)
    flow["final_units"] = int(len(coh))
    flow["final_registrants"] = int(coh["cik"].nunique())
    flow["units_by_form"] = {k: int(v) for k, v in coh["form"].value_counts().items()}
    flow["units_by_cohort_quarter"] = {k: int(v) for k, v in coh["quarter"].value_counts().items()}
    flow["max_cohort_filed"] = str(coh["filed_dt"].max().date())
    flow["min_cohort_filed"] = str(coh["filed_dt"].min().date())
    flow["units_per_registrant"] = quantiles(coh.groupby("cik").size().values)
    flow["pre_volume_zero_share"] = float((coh["pre_volume_raw"] == 0).mean())
    R["cohort_flow"] = flow
    R["lag_by_form"] = {f: quantiles(g["lag"].values) for f, g in coh.groupby("form")}
    R["afs_counts"] = {k: int(v) for k, v in coh["afs_cat"].value_counts().items()}
    R["prevrpt_equals_1_by_quarter"] = {
        q: int((subs[q]["prevrpt"] == "1").sum()) for q in ALL_SUB_QUARTERS}

    all_follow = pd.concat([subs[q] for q in FOLLOW_QUARTERS], ignore_index=True)
    amend = all_follow[all_follow["form"].isin(["10-K/A", "10-Q/A"])].copy()
    amend["base_form"] = amend["form"].str.replace("/A", "", regex=False)
    R["amendment_rows_followup"] = {
        "total": int(len(amend)),
        "by_form": {k: int(v) for k, v in amend["form"].value_counts().items()},
        "by_quarter": {k: int(v) for k, v in amend["quarter"].value_counts().sort_index().items()},
        "missing_dates": int((amend["period_dt"].isna() | amend["filed_dt"].isna()).sum())}
    amend = amend[amend["period_dt"].notna() & amend["filed_dt"].notna()].copy()

    def link(amend_df):
        m = amend_df.merge(
            coh[["unit", "cik", "period", "form", "filed_dt"]].rename(
                columns={"form": "base_form", "filed_dt": "orig_filed"}),
            on=["cik", "period", "base_form"], how="inner")
        m["latency"] = (m["filed_dt"] - m["orig_filed"]).dt.days
        return m

    linked_all = link(amend)
    key_match_adsh = set(linked_all["adsh"])
    R["linkage_diagnostics"] = {
        "amendment_rows_matching_cohort_key_any_date": int(len(linked_all)),
        "matched_filed_on_or_before_original": int((linked_all["latency"] <= 0).sum()),
        "matched_within_730d": int(((linked_all["latency"] > 0) &
                                    (linked_all["latency"] <= 730)).sum()),
        "matched_after_730d": int((linked_all["latency"] > 730).sum()),
        "amendment_rows_with_no_cohort_key_match": int(len(amend) - len(key_match_adsh))}
    linked = linked_all[(linked_all["latency"] > 0) &
                        (linked_all["latency"] <= 730)].copy()
    first = (linked.sort_values(["unit", "filed_dt", "adsh"])
             .groupby("unit").first().reset_index())
    counts = linked.groupby("unit").size().rename("n_amendments")
    coh = coh.merge(first[["unit", "adsh", "filed_dt", "latency", "quarter"]]
                    .rename(columns={"adsh": "amend_adsh",
                                     "filed_dt": "amend_filed_dt",
                                     "quarter": "amend_quarter"}),
                    on="unit", how="left")
    coh = coh.merge(counts, on="unit", how="left")
    coh["n_amendments"] = coh["n_amendments"].fillna(0).astype(int)
    coh["y_amend"] = (coh["n_amendments"] > 0).astype(int)
    coh["amend_filed"] = coh["amend_filed_dt"].dt.strftime("%Y%m%d")

    out = coh[["unit", "adsh", "cik", "form", "period", "filed", "lag",
               "afs_cat", "quarter", "side", "log_pre_volume", "pre_volume_raw",
               "log_nciks", "y_amend", "n_amendments", "amend_adsh",
               "amend_quarter", "amend_filed", "latency"]].copy()
    out.to_csv(os.path.join(HERE, "cohort105.csv"), index=False)
    # amendment table retained for the shuffled-linkage control in final stage
    amend_out = amend[["adsh", "cik", "form", "base_form", "period", "filed", "quarter"]].copy()
    amend_out.to_csv(os.path.join(HERE, "amendments105.csv"), index=False)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", "cohort105.json"), "w") as f:
        json.dump(R, f, indent=2, default=str)
    linked_units = out[out["y_amend"] == 1]
    print(json.dumps({"cohort_flow": flow, "linkage_diagnostics": R["linkage_diagnostics"],
                      "linked_units": int(len(linked_units)),
                      "num_quarters_needed": sorted(set(linked_units["quarter"]) |
                                                    set(linked_units["amend_quarter"].dropna()))},
                     indent=2, default=str))
    return R


# ---------------------------------------------------------------- numeric
MATCH_KEY = ["tag", "ddate", "qtrs", "uom", "segments", "coreg"]


def build_pairs(linked, num):
    dup = num.duplicated(subset=["adsh"] + MATCH_KEY, keep="first")
    nd = num[~dup]
    by_adsh = {a: g for a, g in nd.groupby("adsh")}
    rows = []
    for r in linked.itertuples():
        o = by_adsh.get(r.adsh); a = by_adsh.get(r.amend_adsh)
        rec = dict(unit=r.unit, cik=r.cik, form=r.form, lag=r.lag,
                   latency=r.latency, side=r.side,
                   orig_rows=0 if o is None else int(len(o)),
                   amend_rows=0 if a is None else int(len(a)),
                   matched=0, share_changed=np.nan, gap_median=np.nan,
                   gap_p90=np.nan)
        if o is not None and a is not None:
            m = o.merge(a, on=MATCH_KEY, suffixes=("_o", "_a"))
            m = m[m["value_num_o"].notna() & m["value_num_a"].notna()]
            m = m[m["value_num_o"].abs() >= 1]
            rec["matched"] = int(len(m))
            if len(m) >= 10:
                rel = ((m["value_num_a"] - m["value_num_o"]).abs() /
                       np.maximum(m["value_num_o"].abs(), 1))
                rec["share_changed"] = float((m["value_num_a"] != m["value_num_o"]).mean())
                rec["gap_median"] = float(rel.median())
                rec["gap_p90"] = float(rel.quantile(0.9))
        rows.append(rec)
    return pd.DataFrame(rows), int(dup.sum())


# ---------------------------------------------------------------- models
def lag_feature_values(df, train, kind):
    """kind: cell_capped (registered), cell_uncapped, form_capped, log."""
    lag = df["lag"].values.astype(float)
    if kind == "log":
        return np.log1p(lag)
    form_stats = {f: (g["lag"].mean(), g["lag"].std(ddof=1))
                  for f, g in train.groupby("form")}
    overall = (train["lag"].mean(), train["lag"].std(ddof=1))
    for f in ["10-K", "10-Q"]:
        form_stats.setdefault(f, overall)
    if kind in ("cell_capped", "cell_uncapped"):
        cell_stats = {}
        for (f, a), g in train.groupby(["form", "afs_cat"]):
            if len(g) >= 50 and g["lag"].std(ddof=1) > 0:
                cell_stats[(f, a)] = (g["lag"].mean(), g["lag"].std(ddof=1))
        z = np.array([(row.lag - cell_stats.get((row.form, row.afs_cat),
                                                 form_stats[row.form])[0]) /
                      cell_stats.get((row.form, row.afs_cat),
                                     form_stats[row.form])[1]
                      for row in df.itertuples()], dtype=float)
    elif kind == "form_capped":
        z = np.array([(row.lag - form_stats[row.form][0]) / form_stats[row.form][1]
                      for row in df.itertuples()], dtype=float)
    else:
        raise ValueError(kind)
    if kind in ("cell_capped", "form_capped"):
        z = np.clip(z, -3.0, 3.0)
    return z


def design_builder(train, lag_kind="cell_capped", use_volume=True, use_nciks=True):
    counts_afs = train["afs_cat"].value_counts()
    kept = [c for c, n in counts_afs.items() if n >= 50]
    has_other = any(n < 50 for n in counts_afs.values)
    cats = kept + (["other"] if has_other else [])
    reference = counts_afs.index[0]
    if reference not in cats:
        reference = cats[0]
    # mechanical identification rule, fixed before extraction: a
    # competitor column with zero variance in training is dropped
    # (its coefficient is unidentified); names record what was kept.
    include = {
        "form_10K": train["form"].nunique() > 1,
        "log_pre_volume": bool(use_volume and train["log_pre_volume"].std(ddof=0) > 0),
        "log_nciks": bool(use_nciks and train["log_nciks"].std(ddof=0) > 0),
    }

    def design(df, with_lag):
        cols = [np.ones(len(df))]; names = ["intercept"]
        afs_mapped = df["afs_cat"].where(df["afs_cat"].isin(kept), "other")
        for c in cats:
            if c == reference:
                continue
            cols.append((afs_mapped == c).astype(float).values)
            names.append(f"afs_{c}")
        if include["form_10K"]:
            cols.append((df["form"] == "10-K").astype(float).values)
            names.append("form_10K")
        if include["log_pre_volume"]:
            cols.append(df["log_pre_volume"].values.astype(float))
            names.append("log_pre_volume")
        if include["log_nciks"]:
            cols.append(df["log_nciks"].values.astype(float))
            names.append("log_nciks")
        if with_lag:
            cols.append(lag_feature_values(df, train, lag_kind))
            names.append("lag_feature")
        return np.column_stack(cols), names
    return design


def evaluate(train, test, ycol, lag_kind="cell_capped", use_volume=True,
             use_nciks=True):
    design = design_builder(train, lag_kind, use_volume, use_nciks)
    Xtr_s, names_s = design(train, False)
    Xtr_f, names_f = design(train, True)
    Xte_s, _ = design(test, False)
    Xte_f, _ = design(test, True)
    b_s, _ = fit_logistic(Xtr_s, train[ycol].values)
    b_f, p_tr_f = fit_logistic(Xtr_f, train[ycol].values)
    score_s = Xte_s @ b_s
    score_f = Xte_f @ b_f
    out = dict(names_simpler=names_s, names_full=names_f,
               beta_simpler=[float(x) for x in b_s],
               beta_full=[float(x) for x in b_f],
               auc_simpler=auc(test[ycol], score_s),
               auc_full=auc(test[ycol], score_f), by_form={})
    out["auc_diff"] = out["auc_full"] - out["auc_simpler"]
    for f in ["10-K", "10-Q"]:
        m = (test["form"] == f).values
        out["by_form"][f] = dict(
            n=int(m.sum()), events=int(test[ycol].values[m].sum()),
            rate=float(test[ycol].values[m].mean()),
            auc_simpler=auc(test[ycol].values[m], score_s[m]),
            auc_full=auc(test[ycol].values[m], score_f[m]))
        out["by_form"][f]["auc_diff"] = (out["by_form"][f]["auc_full"] -
                                         out["by_form"][f]["auc_simpler"])
    return out, (score_s, score_f, b_f, Xtr_f, p_tr_f, design, Xte_f)


def ols_r2(Xtr, ytr, Xte, yte):
    beta, *_ = np.linalg.lstsq(Xtr, ytr, rcond=None)
    pred = Xte @ beta
    return float(1 - np.sum((yte - pred) ** 2) /
                 np.sum((yte - yte.mean()) ** 2)), [float(x) for x in beta]


# ---------------------------------------------------------------- final
def run_final(n_boot=2000, n_perm=999):
    R = {}
    coh = pd.read_csv(os.path.join(HERE, "cohort105.csv"),
                      dtype={"cik": str, "period": str, "adsh": str,
                             "amend_adsh": str})
    with open(os.path.join(HERE, "results", "cohort105.json")) as f:
        R["cohort_stage"] = json.load(f)

    linked = coh[coh["y_amend"] == 1].copy()
    num = pd.read_csv(os.path.join(DATA, "num_linked_rows.tsv"),
                      sep="\t", dtype=str, low_memory=False)
    num["value_num"] = pd.to_numeric(num["value"], errors="coerce")
    for c in MATCH_KEY + ["version"]:
        num[c] = num[c].fillna("")
    pairs, ndup = build_pairs(linked, num)
    pairs.to_csv(os.path.join(HERE, "results", "pairs105.csv"), index=False)
    meas = pairs[pairs["matched"] >= 10].copy()
    R["numeric"] = dict(
        num_rows_kept=int(len(num)),
        distinct_adsh_in_num=int(num["adsh"].nunique()),
        linked_pairs=int(len(linked)),
        originals_found_in_num=int(len(set(linked["adsh"]) & set(num["adsh"]))),
        amendments_found_in_num=int(len(set(linked["amend_adsh"]) & set(num["adsh"]))),
        duplicate_key_rows_dropped=ndup, match_key=MATCH_KEY,
        measurable_pairs=int(len(meas)),
        unmeasurable_pairs=int(len(pairs) - len(meas)),
        matched_zero=int((pairs["matched"] == 0).sum()),
        matched_rows_per_pair=quantiles(pairs["matched"].values),
        share_changed_distribution=quantiles(meas["share_changed"].values),
        gap_median_distribution=quantiles(meas["gap_median"].values),
        gap_p90_distribution=quantiles(meas["gap_p90"].values),
        pairs_zero_change=int((meas["share_changed"] == 0).sum()),
        share_pairs_zero_change=float((meas["share_changed"] == 0).mean()) if len(meas) else None,
        by_form={f: dict(pairs=int(len(g)),
                         zero_change=int((g["share_changed"] == 0).sum()),
                         share_zero_change=float((g["share_changed"] == 0).mean()),
                         share_changed_median=float(g["share_changed"].median()),
                         share_changed_mean=float(g["share_changed"].mean()))
                 for f, g in meas.groupby("form")})
    # inert share by latency bin (descriptive)
    bins = [0, 30, 90, 180, 365, 731]
    labels = ["1-30", "31-90", "91-180", "181-365", "366-730"]
    meas_bin = meas.assign(lat_bin=pd.cut(meas["latency"], bins=bins, labels=labels))
    R["numeric"]["by_latency_bin"] = {
        str(k): dict(pairs=int(len(g)),
                     share_zero_change=float((g["share_changed"] == 0).mean()) if len(g) else None,
                     share_changed_median=float(g["share_changed"].median()) if len(g) else None)
        for k, g in meas_bin.groupby("lat_bin", observed=True)}

    # primary outcome
    numeric_units = set(meas.loc[meas["share_changed"] > 0, "unit"])
    unmeas_units = set(pairs.loc[pairs["matched"] < 10, "unit"])
    coh["y_num"] = coh["unit"].isin(numeric_units).astype(int)
    coh["excluded_unmeasurable"] = coh["unit"].isin(unmeas_units).astype(int)
    prim_set = coh[coh["excluded_unmeasurable"] == 0].copy()
    R["rates"] = dict(
        cohort_units=int(len(coh)),
        amendment=dict(events=int(coh["y_amend"].sum()),
                       rate=float(coh["y_amend"].mean()),
                       by_form={f: dict(n=int(len(g)), events=int(g["y_amend"].sum()),
                                        rate=float(g["y_amend"].mean()))
                                for f, g in coh.groupby("form")},
                       by_cohort_quarter={q: dict(n=int(len(g)), events=int(g["y_amend"].sum()),
                                                  rate=float(g["y_amend"].mean()))
                                          for q, g in coh.groupby("quarter")}),
        numeric_change=dict(events=int(coh["y_num"].sum()),
                            rate_all_cohort=float(coh["y_num"].mean()),
                            primary_set_n=int(len(prim_set)),
                            rate_primary_set=float(prim_set["y_num"].mean()),
                            excluded_unmeasurable=int(coh["excluded_unmeasurable"].sum()),
                            excluded_by_side={str(k): int(v) for k, v in
                                              coh.groupby("side")["excluded_unmeasurable"].sum().items()},
                            by_form={f: dict(n=int(len(g)), events=int(g["y_num"].sum()),
                                             rate=float(g["y_num"].mean()))
                                     for f, g in prim_set.groupby("form")},
                            by_cohort_quarter={q: dict(n=int(len(g)), events=int(g["y_num"].sum()),
                                                       rate=float(g["y_num"].mean()))
                                               for q, g in prim_set.groupby("quarter")},
                            by_afs={a: dict(n=int(len(g)), events=int(g["y_num"].sum()),
                                            rate=float(g["y_num"].mean()),
                                            amend_rate=float(g["y_amend"].mean()))
                                    for a, g in prim_set.groupby("afs_cat")}),
        amendments_per_amended_unit=quantiles(linked["n_amendments"].values),
        units_with_2plus_amendments=int((coh["n_amendments"] >= 2).sum()))
    lat = linked
    R["correction_latency_days"] = dict(
        pooled=quantiles(lat["latency"].values),
        by_form={f: quantiles(g["latency"].values) for f, g in lat.groupby("form")},
        share_within_90d=float((lat["latency"] <= 90).mean()),
        share_within_180d=float((lat["latency"] <= 180).mean()),
        share_within_365d=float((lat["latency"] <= 365).mean()))
    lq = {}
    for f, g in prim_set.groupby("form"):
        qs = np.percentile(g["lag"], [25, 50, 75])
        b = np.digitize(g["lag"], qs)
        lq[f] = dict(quartile_cutpoints=[float(x) for x in qs],
                     ns=[int((b == i).sum()) for i in range(4)],
                     numeric_change_rates=[float(g["y_num"].values[b == i].mean()) for i in range(4)],
                     numeric_change_events=[int(g["y_num"].values[b == i].sum()) for i in range(4)],
                     amendment_rates=[float(g["y_amend"].values[b == i].mean()) for i in range(4)])
    R["rates_by_lag_quartile_within_form"] = lq

    # shuffled linkage control (seed 105, fresh stream)
    amend = pd.read_csv(os.path.join(HERE, "amendments105.csv"),
                        dtype={"cik": str, "period": str})
    amend["filed_dt"] = parse_date(amend["filed"].astype(str))
    coh_dates = coh.copy()
    coh_dates["filed_dt"] = parse_date(coh_dates["filed"].astype(str))

    def link_units(amend_df):
        m = amend_df.merge(
            coh_dates[["unit", "cik", "period", "form", "filed_dt"]].rename(
                columns={"form": "base_form", "filed_dt": "orig_filed"}),
            on=["cik", "period", "base_form"], how="inner")
        m["latency"] = (m["filed_dt"] - m["orig_filed"]).dt.days
        m = m[(m["latency"] > 0) & (m["latency"] <= 730)]
        return m["unit"].nunique() / len(coh)

    rng = np.random.default_rng(SEED)
    amend_ciks = amend["cik"].values.copy()
    shuffled_rates = []
    for _ in range(n_perm):
        a = amend.copy()
        a["cik"] = rng.permutation(amend_ciks)
        shuffled_rates.append(link_units(a))
    shuffled_rates = np.array(shuffled_rates)
    true_rate = float(coh["y_amend"].mean())
    R["shuffled_linkage_control"] = dict(
        permutations=n_perm, true_rate=true_rate,
        shuffled_mean=float(shuffled_rates.mean()),
        shuffled_sd=float(shuffled_rates.std(ddof=1)),
        shuffled_p95=float(np.percentile(shuffled_rates, 95)),
        shuffled_max=float(shuffled_rates.max()),
        ratio_true_to_shuffled_mean=float(true_rate / shuffled_rates.mean()),
        empirical_p=float((1 + (shuffled_rates >= true_rate).sum()) / (n_perm + 1)))

    # primary holdout
    train = prim_set[prim_set["side"] == 0].copy()
    test = prim_set[prim_set["side"] == 1].copy()
    R["primary_split"] = dict(
        train_units=int(len(train)), train_registrants=int(train["cik"].nunique()),
        train_events=int(train["y_num"].sum()), train_rate=float(train["y_num"].mean()),
        holdout_units=int(len(test)), holdout_registrants=int(test["cik"].nunique()),
        holdout_events=int(test["y_num"].sum()), holdout_rate=float(test["y_num"].mean()),
        registrant_overlap=int(len(set(train["cik"]) & set(test["cik"]))))
    prim, aux = evaluate(train, test, "y_num")
    score_s, score_f, b_f, Xtr_f, p_tr_f, design, Xte_f = aux
    R["primary_holdout"] = prim

    se, _ = cluster_se(Xtr_f, train["y_num"].values, p_tr_f, train["cik"].values)
    lag_idx = prim["names_full"].index("lag_feature")
    zstat = b_f[lag_idx] / se[lag_idx]
    R["lag_coefficient_training"] = dict(
        beta=float(b_f[lag_idx]), cluster_se=float(se[lag_idx]),
        z=float(zstat), p_two_sided=float(2 * stats.norm.sf(abs(zstat))),
        odds_ratio_per_capped_cell_sd=float(np.exp(b_f[lag_idx])),
        all_beta=dict(zip(prim["names_full"], [float(x) for x in b_f])),
        all_cluster_se=dict(zip(prim["names_full"], [float(x) for x in se])))

    # cluster bootstrap AUC diff (seed 105, fresh stream)
    test_r = test.reset_index(drop=True)
    y_te = test_r["y_num"].values
    form_te = test_r["form"].values
    clusters = test_r.groupby("cik").indices
    cluster_idx = [clusters[k] for k in clusters.keys()]
    rng = np.random.default_rng(SEED)
    boot = {"pooled": [], "10-K": [], "10-Q": []}
    for _ in range(n_boot):
        pick = rng.integers(0, len(cluster_idx), len(cluster_idx))
        idx = np.concatenate([cluster_idx[i] for i in pick])
        boot["pooled"].append(auc(y_te[idx], score_f[idx]) - auc(y_te[idx], score_s[idx]))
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
            share_le_zero=float((v <= 0).mean()),
            p_two_sided=float(2 * min((v <= 0).mean(), (v >= 0).mean())))
    R["cluster_bootstrap_auc_diff"] = boot_res

    # latency-share Spearman + cluster bootstrap (seed 105, fresh stream)
    rho, rho_p_scipy = stats.spearmanr(meas["latency"], meas["share_changed"])
    rho_lag, rho_lag_p = stats.spearmanr(meas["lag"], meas["share_changed"])
    pair_clusters = meas.groupby("cik").indices
    # indices are positional within meas only if meas reset; do it explicitly
    meas_r = meas.reset_index(drop=True)
    pair_clusters = meas_r.groupby("cik").indices
    pair_idx = [pair_clusters[k] for k in pair_clusters.keys()]
    lat_v = meas_r["latency"].values.astype(float)
    share_v = meas_r["share_changed"].values.astype(float)
    rng = np.random.default_rng(SEED)
    boot_rho = []
    for _ in range(n_boot):
        pick = rng.integers(0, len(pair_idx), len(pair_idx))
        idx = np.concatenate([pair_idx[i] for i in pick])
        r_, _ = stats.spearmanr(lat_v[idx], share_v[idx])
        boot_rho.append(r_)
    boot_rho = np.array(boot_rho); boot_rho = boot_rho[~np.isnan(boot_rho)]
    R["latency_share_spearman"] = dict(
        pairs=int(len(meas_r)), registrants=int(meas_r["cik"].nunique()),
        rho=float(rho), scipy_p_two_sided=float(rho_p_scipy),
        cluster_bootstrap=dict(
            resamples=int(len(boot_rho)), mean=float(boot_rho.mean()),
            sd=float(boot_rho.std(ddof=1)),
            ci95=[float(np.percentile(boot_rho, 2.5)), float(np.percentile(boot_rho, 97.5))],
            ci99=[float(np.percentile(boot_rho, 0.5)), float(np.percentile(boot_rho, 99.5))],
            share_le_zero=float((boot_rho <= 0).mean()),
            p_two_sided=float(2 * min((boot_rho <= 0).mean(), (boot_rho >= 0).mean()))),
        lag_vs_share=dict(rho=float(rho_lag), scipy_p_two_sided=float(rho_lag_p)))

    # Holm family of three
    p_family = [boot_res["pooled"]["p_two_sided"],
                R["lag_coefficient_training"]["p_two_sided"],
                R["latency_share_spearman"]["cluster_bootstrap"]["p_two_sided"]]
    p_holm = holm(p_family)
    delta = prim["auc_diff"]
    supported = bool(delta >= 0.02 and np.all(p_holm <= 0.01)
                     and b_f[lag_idx] > 0 and rho > 0)
    R["holm_family_alpha_0.01"] = dict(
        tests=["pooled_auc_diff_numeric_change", "lag_coefficient",
               "latency_share_spearman"],
        p_raw=[float(x) for x in p_family],
        p_holm=[float(x) for x in p_holm],
        delta_auc=float(delta), failure_term_delta_min=0.02,
        delta_passes=bool(delta >= 0.02),
        holm_all_pass=bool(np.all(p_holm <= 0.01)),
        directions_positive=bool(b_f[lag_idx] > 0 and rho > 0),
        supported=supported)

    # shuffled lag control (seed 105, fresh stream)
    lag_col = prim["names_full"].index("lag_feature")
    base_auc_s = auc(y_te, score_s)
    rng = np.random.default_rng(SEED)
    shuf_diffs = []
    test_lag = test_r["lag"].values.copy()
    for _ in range(n_perm):
        perm_lag = test_lag.copy()
        for f in ["10-K", "10-Q"]:
            m = form_te == f
            perm_lag[m] = rng.permutation(test_lag[m])
        df_perm = test_r.copy()
        df_perm["lag"] = perm_lag
        z_perm = lag_feature_values(df_perm, train, "cell_capped")
        Xp = Xte_f.copy()
        # Xte_f rows follow test order; test_r is test reset, same order
        Xp[:, lag_col] = z_perm
        shuf_diffs.append(auc(y_te, Xp @ b_f) - base_auc_s)
    shuf_diffs = np.array(shuf_diffs)
    R["shuffled_lag_control"] = dict(
        permutations=n_perm, true_auc_diff=float(delta),
        shuffled_mean=float(shuf_diffs.mean()),
        shuffled_sd=float(shuf_diffs.std(ddof=1)),
        shuffled_p95=float(np.percentile(shuf_diffs, 95)),
        shuffled_max=float(shuf_diffs.max()),
        empirical_p=float((1 + (shuf_diffs >= delta).sum()) / (n_perm + 1)))

    # held-out R2 for share-changed (descriptive, outside family)
    tr_p = meas_r[meas_r["side"] == 0]; te_p = meas_r[meas_r["side"] == 1]
    r2 = dict(train_pairs=int(len(tr_p)), test_pairs=int(len(te_p)),
              train_registrants=int(tr_p["cik"].nunique()),
              test_registrants=int(te_p["cik"].nunique()))
    def feats(df, cols):
        return np.column_stack([np.ones(len(df))] +
                               [df[c].values.astype(float) for c in cols])
    for label, cols in [("latency_only", ["latency"]), ("lag_only", ["lag"]),
                        ("latency_plus_lag", ["latency", "lag"])]:
        val, beta = ols_r2(feats(tr_p, cols), tr_p["share_changed"].values,
                           feats(te_p, cols), te_p["share_changed"].values)
        r2[label] = dict(r2=val, beta=beta)
    R["heldout_r2_share_changed_descriptive"] = r2

    # exploratory sensitivities (outside family, labelled)
    expl = {}
    for kind in ["cell_uncapped", "form_capped", "log"]:
        res, _ = evaluate(train, test, "y_num", lag_kind=kind)
        expl[f"lag_{kind}"] = {k: res[k] for k in
                               ["auc_simpler", "auc_full", "auc_diff", "by_form"]}
    res, _ = evaluate(train, test, "y_num", use_volume=False)
    expl["competitor_drop_pre_volume"] = {k: res[k] for k in
                                          ["auc_simpler", "auc_full", "auc_diff", "by_form"]}
    # plain amendment outcome, same split/models (comparability with 101)
    train_a = coh[coh["side"] == 0].copy(); test_a = coh[coh["side"] == 1].copy()
    res, _ = evaluate(train_a, test_a, "y_amend")
    expl["plain_amendment_outcome_full_cohort"] = {
        k: res[k] for k in ["auc_simpler", "auc_full", "auc_diff", "by_form"]}
    expl["plain_amendment_outcome_full_cohort"]["holdout_events"] = int(test_a["y_amend"].sum())
    # unmeasurable coded 0
    res, _ = evaluate(train_a, test_a, "y_num")
    expl["unmeasurable_coded_zero"] = {k: res[k] for k in
                                       ["auc_simpler", "auc_full", "auc_diff", "by_form"]}
    # time holdout
    tr_t = prim_set[prim_set["quarter"] == "2022q1"].copy()
    te_t = prim_set[prim_set["quarter"] == "2022q2"].copy()
    res, _ = evaluate(tr_t, te_t, "y_num")
    expl["time_holdout_2022q1_to_2022q2"] = dict(
        train_units=int(len(tr_t)), test_units=int(len(te_t)),
        train_events=int(tr_t["y_num"].sum()), test_events=int(te_t["y_num"].sum()),
        registrant_overlap=int(len(set(tr_t["cik"]) & set(te_t["cik"]))),
        test_registrants=int(te_t["cik"].nunique()),
        **{k: res[k] for k in ["auc_simpler", "auc_full", "auc_diff", "by_form"]})
    R["exploratory"] = expl

    coh.to_csv(os.path.join(HERE, "cohort105_with_outcomes.csv"), index=False)
    with open(os.path.join(HERE, "results", "results105.json"), "w") as f:
        json.dump(R, f, indent=2, default=str)
    print(json.dumps({k: R[k] for k in
                      ["rates", "primary_split", "primary_holdout",
                       "lag_coefficient_training", "cluster_bootstrap_auc_diff",
                       "latency_share_spearman", "holm_family_alpha_0.01",
                       "shuffled_linkage_control", "shuffled_lag_control"]},
                     indent=2, default=str))
    return R


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "final"
    if stage == "cohort":
        build_cohort()
    elif stage == "final":
        run_final()
    else:
        raise SystemExit(f"unknown stage {stage}")
