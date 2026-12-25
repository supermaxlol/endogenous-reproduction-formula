#!/usr/bin/env python3
"""Retest 113 analysis, per PREREGISTRATION_113.md (hashed and pushed before
any member for this study was extracted).

Two stages, both fixed before any outcome in this cohort was examined:
  cohort  -- build cohort + amendment linkage from sub.txt members, write
             cohort113.csv (this determines which num.txt rows are needed;
             no model is fitted here)
  final   -- numeric matching, primary outcome, holdout models, Holm family,
             registered sensitivities, controls, placebo; run once.

Adapted from Study 105's analysis code. Differences, all registered in
advance: thirty-six cohort quarters instead of two (twenty-four in the
registration, extended to thirty-six by Amendment 1 before any num.txt member
was fetched and before any outcome was computed), a rolling pre-period
volume instead of one fixed window, log_nciks dropped from the competitor,
the shuffled-lag control permuted within form by filer-status cells rather
than within form, and an explicit verdict block with the power condition.
"""
import hashlib, json, os, sys
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.environ.get("STUDY113_HOME", os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(HERE, "data")
SEED = 113
DELTA_MIN = 0.02            # registered failure term
EVENTS_FULL_POWER = 900     # registration section 7 condition 5
EVENTS_FLOOR = 700          # below this the result is inconclusive


def qseq(a, b):
    ys, qs = int(a[:4]), int(a[5])
    ye, qe = int(b[:4]), int(b[5])
    out = []
    while (ys, qs) <= (ye, qe):
        out.append(f"{ys}q{qs}")
        qs += 1
        if qs == 5:
            qs = 1
            ys += 1
    return out


COHORT_QUARTERS = qseq("2012q1", "2020q4")      # 36 quarters (Amendment 1)
FOLLOW_QUARTERS = qseq("2012q1", "2022q4")      # amendment window
SUB_QUARTERS = qseq("2011q3", "2022q4")         # two extra for rolling volume
PLACEBO_COHORT = qseq("2012q1", "2018q4")       # 731-1460d window observable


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
    """Registered split: salt 113, so it is independent of Study 105's."""
    return hashlib.sha256(f"113:{cik}".encode()).digest()[0] % 2


# ---------------------------------------------------------------- cohort
def build_cohort():
    R = {"quarters": dict(cohort=COHORT_QUARTERS, follow=FOLLOW_QUARTERS,
                          sub=SUB_QUARTERS, placebo_cohort=PLACEBO_COHORT)}
    subs = {}
    for q in SUB_QUARTERS:
        d = load_sub(q)
        d["period_dt"] = parse_date(d["period"])
        d["filed_dt"] = parse_date(d["filed"])
        subs[q] = d
    R["sub_rows"] = {q: int(len(subs[q])) for q in SUB_QUARTERS}

    # rolling cleaned competitor: non-amended filing count by registrant in
    # the two quarters before the filing's own quarter
    vol = {}
    for q in SUB_QUARTERS:
        d = subs[q]
        nonamend = d[~d["form"].str.contains("/A", na=False)]
        vol[q] = nonamend.groupby("cik").size()
    idx = {q: i for i, q in enumerate(SUB_QUARTERS)}

    def pre_volume(df, q):
        i = idx[q]
        tot = pd.Series(0.0, index=df.index)
        for back in (1, 2):
            if i - back >= 0:
                tot = tot + df["cik"].map(vol[SUB_QUARTERS[i - back]]).fillna(0).values
        return tot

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
    coh = coh[~bad_lag].copy()
    coh = coh.sort_values(["cik", "period", "form", "filed_dt", "adsh"])
    dup = coh.duplicated(subset=["cik", "period", "form"], keep="first")
    flow["duplicates_dropped"] = int(dup.sum())
    coh = coh[~dup].copy().reset_index(drop=True)
    coh["unit"] = np.arange(len(coh))

    parts = []
    for q, g in coh.groupby("quarter"):
        g = g.copy()
        g["pre_volume_raw"] = pre_volume(g, q).values
        parts.append(g)
    coh = pd.concat(parts).sort_values("unit").reset_index(drop=True)
    coh["log_pre_volume"] = np.log1p(coh["pre_volume_raw"])
    nciks_num = pd.to_numeric(coh["nciks"], errors="coerce")
    # recorded for transparency only; registered out of the competitor
    coh["log_nciks_unused"] = np.where(nciks_num > 0, np.log(nciks_num), 0.0)
    coh["afs_cat"] = coh["afs"].fillna("missing").replace("", "missing")
    coh["side"] = coh["cik"].map(split_side)
    flow["final_units"] = int(len(coh))
    flow["final_registrants"] = int(coh["cik"].nunique())
    flow["units_by_form"] = {k: int(v) for k, v in coh["form"].value_counts().items()}
    flow["units_by_cohort_quarter"] = {k: int(v) for k, v in
                                       coh["quarter"].value_counts().sort_index().items()}
    flow["min_cohort_filed"] = str(coh["filed_dt"].min().date())
    flow["max_cohort_filed"] = str(coh["filed_dt"].max().date())
    flow["units_per_registrant"] = quantiles(coh.groupby("cik").size().values)
    flow["pre_volume_zero_share"] = float((coh["pre_volume_raw"] == 0).mean())
    flow["units_by_side"] = {str(k): int(v) for k, v in coh["side"].value_counts().items()}
    R["cohort_flow"] = flow
    R["lag_by_form"] = {f: quantiles(g["lag"].values) for f, g in coh.groupby("form")}
    R["afs_counts"] = {k: int(v) for k, v in coh["afs_cat"].value_counts().items()}

    all_follow = pd.concat([subs[q] for q in FOLLOW_QUARTERS], ignore_index=True)
    amend = all_follow[all_follow["form"].isin(["10-K/A", "10-Q/A"])].copy()
    amend["base_form"] = amend["form"].str.replace("/A", "", regex=False)
    R["amendment_rows_followup"] = {
        "total": int(len(amend)),
        "by_form": {k: int(v) for k, v in amend["form"].value_counts().items()},
        "by_quarter": {k: int(v) for k, v in
                       amend["quarter"].value_counts().sort_index().items()},
        "missing_dates": int((amend["period_dt"].isna() | amend["filed_dt"].isna()).sum())}
    amend = amend[amend["period_dt"].notna() & amend["filed_dt"].notna()].copy()

    m = amend.merge(
        coh[["unit", "cik", "period", "form", "filed_dt"]].rename(
            columns={"form": "base_form", "filed_dt": "orig_filed"}),
        on=["cik", "period", "base_form"], how="inner")
    m["latency"] = (m["filed_dt"] - m["orig_filed"]).dt.days
    R["linkage_diagnostics"] = {
        "amendment_rows_matching_cohort_key_any_date": int(len(m)),
        "matched_filed_on_or_before_original": int((m["latency"] <= 0).sum()),
        "matched_within_730d": int(((m["latency"] > 0) & (m["latency"] <= 730)).sum()),
        "matched_731_to_1460d": int(((m["latency"] > 730) & (m["latency"] <= 1460)).sum()),
        "matched_after_1460d": int((m["latency"] > 1460).sum()),
        "amendment_rows_with_no_cohort_key_match": int(len(amend) - m["adsh"].nunique())}

    def first_in_window(lo, hi, prefix):
        w = m[(m["latency"] > lo) & (m["latency"] <= hi)].copy()
        first = (w.sort_values(["unit", "filed_dt", "adsh"])
                 .groupby("unit").first().reset_index())
        counts = w.groupby("unit").size().rename(f"{prefix}n_amendments")
        out = first[["unit", "adsh", "filed_dt", "latency", "quarter"]].rename(
            columns={"adsh": f"{prefix}amend_adsh",
                     "filed_dt": f"{prefix}amend_filed_dt",
                     "latency": f"{prefix}latency",
                     "quarter": f"{prefix}amend_quarter"})
        return out, counts

    first, counts = first_in_window(0, 730, "")
    coh = coh.merge(first, on="unit", how="left").merge(counts, on="unit", how="left")
    coh["n_amendments"] = coh["n_amendments"].fillna(0).astype(int)
    coh["y_amend"] = (coh["n_amendments"] > 0).astype(int)
    coh["amend_filed"] = coh["amend_filed_dt"].dt.strftime("%Y%m%d")

    pfirst, pcounts = first_in_window(730, 1460, "pl_")
    coh = coh.merge(pfirst, on="unit", how="left").merge(pcounts, on="unit", how="left")
    coh["pl_n_amendments"] = coh["pl_n_amendments"].fillna(0).astype(int)
    coh["y_amend_placebo"] = (coh["pl_n_amendments"] > 0).astype(int)
    coh["pl_amend_filed"] = coh["pl_amend_filed_dt"].dt.strftime("%Y%m%d")

    out = coh[["unit", "adsh", "cik", "form", "period", "filed", "lag",
               "afs_cat", "quarter", "side", "log_pre_volume", "pre_volume_raw",
               "log_nciks_unused", "y_amend", "n_amendments", "amend_adsh",
               "amend_quarter", "amend_filed", "latency",
               "y_amend_placebo", "pl_n_amendments", "pl_amend_adsh",
               "pl_amend_quarter", "pl_amend_filed", "pl_latency"]].copy()
    out.to_csv(os.path.join(HERE, "cohort113.csv"), index=False)
    amend[["adsh", "cik", "form", "base_form", "period", "filed", "quarter"]].to_csv(
        os.path.join(HERE, "amendments113.csv"), index=False)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", "cohort113.json"), "w") as f:
        json.dump(R, f, indent=2, default=str)
    linked = out[out["y_amend"] == 1]
    pl = out[(out["y_amend_placebo"] == 1) & (out["quarter"].isin(PLACEBO_COHORT))]
    summary = {"cohort_flow": flow, "linkage_diagnostics": R["linkage_diagnostics"],
               "linked_units": int(len(linked)),
               "linked_units_placebo_window": int(len(pl)),
               "expected_holdout_amended": int((linked["side"] == 1).sum()),
               "num_quarters_needed": sorted(
                   set(linked["quarter"]) | set(linked["amend_quarter"].dropna()) |
                   set(pl["quarter"]) | set(pl["pl_amend_quarter"].dropna()))}
    print(json.dumps(summary, indent=2, default=str))
    return R


# ---------------------------------------------------------------- numeric
MATCH_KEY = ["tag", "ddate", "qtrs", "uom", "segments", "coreg"]


def build_pairs(linked, num, acol="amend_adsh", latcol="latency"):
    dup = num.duplicated(subset=["adsh"] + MATCH_KEY, keep="first")
    nd = num[~dup]
    by_adsh = {a: g for a, g in nd.groupby("adsh")}
    rows = []
    for r in linked.itertuples():
        o = by_adsh.get(getattr(r, "adsh"))
        a = by_adsh.get(getattr(r, acol))
        rec = dict(unit=r.unit, cik=r.cik, form=r.form, lag=r.lag,
                   latency=getattr(r, latcol), side=r.side,
                   orig_rows=0 if o is None else int(len(o)),
                   amend_rows=0 if a is None else int(len(a)),
                   matched=0, share_changed=np.nan, gap_median=np.nan,
                   gap_p90=np.nan)
        if o is not None and a is not None:
            mm = o.merge(a, on=MATCH_KEY, suffixes=("_o", "_a"))
            mm = mm[mm["value_num_o"].notna() & mm["value_num_a"].notna()]
            mm = mm[mm["value_num_o"].abs() >= 1]
            rec["matched"] = int(len(mm))
            if len(mm) >= 10:
                rel = ((mm["value_num_a"] - mm["value_num_o"]).abs() /
                       np.maximum(mm["value_num_o"].abs(), 1))
                rec["share_changed"] = float((mm["value_num_a"] != mm["value_num_o"]).mean())
                rec["gap_median"] = float(rel.median())
                rec["gap_p90"] = float(rel.quantile(0.9))
        rows.append(rec)
    return pd.DataFrame(rows), int(dup.sum())


# ---------------------------------------------------------------- models
def cell_params(train):
    """Registered standardisation: form by filer-status cells with at least
    50 training rows and positive spread, else the form-level moments."""
    form_stats = {f: (g["lag"].mean(), g["lag"].std(ddof=1))
                  for f, g in train.groupby("form")}
    overall = (train["lag"].mean(), train["lag"].std(ddof=1))
    for f in ["10-K", "10-Q"]:
        form_stats.setdefault(f, overall)
    cell = {}
    for (f, a), g in train.groupby(["form", "afs_cat"]):
        if len(g) >= 50 and g["lag"].std(ddof=1) > 0:
            cell[(f, a)] = (g["lag"].mean(), g["lag"].std(ddof=1))
    return form_stats, cell


def lag_feature_values(df, train, kind="cell_capped", params=None):
    lag = df["lag"].values.astype(float)
    if kind == "log":
        return np.log1p(lag)
    form_stats, cell = params if params is not None else cell_params(train)
    if kind in ("cell_capped", "cell_uncapped"):
        key = list(zip(df["form"].values, df["afs_cat"].values))
        mu = np.array([cell.get(k, form_stats[k[0]])[0] for k in key])
        sd = np.array([cell.get(k, form_stats[k[0]])[1] for k in key])
    elif kind == "form_capped":
        mu = np.array([form_stats[f][0] for f in df["form"].values])
        sd = np.array([form_stats[f][1] for f in df["form"].values])
    else:
        raise ValueError(kind)
    z = (lag - mu) / sd
    if kind in ("cell_capped", "form_capped"):
        z = np.clip(z, -3.0, 3.0)
    return z


def design_builder(train, lag_kind="cell_capped", use_volume=True):
    counts_afs = train["afs_cat"].value_counts()
    kept = [c for c, n in counts_afs.items() if n >= 50]
    has_other = any(n < 50 for n in counts_afs.values)
    cats = kept + (["other"] if has_other else [])
    reference = counts_afs.index[0]
    if reference not in cats:
        reference = cats[0]
    include = {
        "form_10K": train["form"].nunique() > 1,
        "log_pre_volume": bool(use_volume and train["log_pre_volume"].std(ddof=0) > 0),
    }
    params = cell_params(train)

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
        if with_lag:
            cols.append(lag_feature_values(df, train, lag_kind, params))
            names.append("lag_feature")
        return np.column_stack(cols), names
    design.params = params
    return design


def evaluate(train, test, ycol, lag_kind="cell_capped", use_volume=True):
    design = design_builder(train, lag_kind, use_volume)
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
        msk = (test["form"] == f).values
        out["by_form"][f] = dict(
            n=int(msk.sum()), events=int(test[ycol].values[msk].sum()),
            rate=float(test[ycol].values[msk].mean()) if msk.sum() else None,
            auc_simpler=auc(test[ycol].values[msk], score_s[msk]),
            auc_full=auc(test[ycol].values[msk], score_f[msk]))
        out["by_form"][f]["auc_diff"] = (out["by_form"][f]["auc_full"] -
                                         out["by_form"][f]["auc_simpler"])
    return out, (score_s, score_f, b_f, Xtr_f, p_tr_f, design, Xte_f)


def ols_r2(Xtr, ytr, Xte, yte):
    beta, *_ = np.linalg.lstsq(Xtr, ytr, rcond=None)
    pred = Xte @ beta
    return float(1 - np.sum((yte - pred) ** 2) /
                 np.sum((yte - yte.mean()) ** 2)), [float(x) for x in beta]


def auc_diff_bootstrap(y, score_f, score_s, cik, form, n_boot):
    clusters = pd.Series(np.arange(len(y))).groupby(pd.Series(cik)).indices
    cluster_idx = [clusters[k] for k in clusters.keys()]
    rng = np.random.default_rng(SEED)
    boot = {"pooled": [], "10-K": [], "10-Q": []}
    for _ in range(n_boot):
        pick = rng.integers(0, len(cluster_idx), len(cluster_idx))
        idx = np.concatenate([cluster_idx[i] for i in pick])
        boot["pooled"].append(auc(y[idx], score_f[idx]) - auc(y[idx], score_s[idx]))
        for f in ["10-K", "10-Q"]:
            msk = form[idx] == f
            boot[f].append(auc(y[idx][msk], score_f[idx][msk]) -
                           auc(y[idx][msk], score_s[idx][msk]))
    res = {}
    for k, vals in boot.items():
        v = np.array(vals); v = v[~np.isnan(v)]
        res[k] = dict(resamples=int(len(v)), mean=float(v.mean()),
                      sd=float(v.std(ddof=1)),
                      ci95=[float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
                      ci99=[float(np.percentile(v, 0.5)), float(np.percentile(v, 99.5))],
                      share_le_zero=float((v <= 0).mean()),
                      share_le_delta_min=float((v <= DELTA_MIN).mean()),
                      p_two_sided=float(2 * min((v <= 0).mean(), (v >= 0).mean())))
    res["effective_clusters"] = int(len(cluster_idx))
    return res


def verdict(delta, ci99_low, lag_beta, lag_p, rho, p_holm, events):
    """Registration section 7, applied exactly as written."""
    conds = dict(
        delta_above_failure_term=bool(delta > DELTA_MIN),
        ci99_low_above_failure_term=bool(ci99_low > DELTA_MIN),
        lag_positive_and_significant=bool(lag_beta > 0 and lag_p < 0.01),
        rho_positive_and_holm_pass=bool(rho > 0 and max(p_holm) <= 0.01),
        events_at_full_power=bool(events >= EVENTS_FULL_POWER))
    core = all(v for k, v in conds.items() if k != "events_at_full_power")
    if events < EVENTS_FLOOR:
        label = "inconclusive: fewer than 700 held-out numeric-change events"
    elif core and conds["events_at_full_power"]:
        label = "supported"
    elif core:
        label = "supported at reduced power"
    else:
        label = "not supported"
    return dict(conditions=conds, label=label, held_out_events=int(events))


# ---------------------------------------------------------------- final
def run_final(n_boot=2000, n_perm=999):
    R = {"registration": "PREREGISTRATION_113.md",
         "registration_sha256_sections_1_to_11":
             "aadeccf9f362a26e1a54d64dcc75d87481f2ceec951792dfe3369d9567021b58"}
    coh = pd.read_csv(os.path.join(HERE, "cohort113.csv"),
                      dtype={"cik": str, "period": str, "adsh": str,
                             "amend_adsh": str, "pl_amend_adsh": str})
    with open(os.path.join(HERE, "results", "cohort113.json")) as f:
        R["cohort_stage"] = json.load(f)

    num = pd.read_csv(os.path.join(DATA, "num_linked_rows.tsv"),
                      sep="\t", dtype=str, low_memory=False)
    num["value_num"] = pd.to_numeric(num["value"], errors="coerce")
    for c in MATCH_KEY + ["version"]:
        num[c] = num[c].fillna("")

    linked = coh[coh["y_amend"] == 1].copy()
    pairs, ndup = build_pairs(linked, num)
    pairs.to_csv(os.path.join(HERE, "results", "pairs113.csv"), index=False)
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
        originals_with_no_numeric_rows=int((pairs["orig_rows"] == 0).sum()),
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
    bins = [0, 30, 90, 180, 365, 731]
    labels = ["1-30", "31-90", "91-180", "181-365", "366-730"]
    meas_bin = meas.assign(lat_bin=pd.cut(meas["latency"], bins=bins, labels=labels))
    R["numeric"]["by_latency_bin"] = {
        str(k): dict(pairs=int(len(g)),
                     share_zero_change=float((g["share_changed"] == 0).mean()) if len(g) else None,
                     share_changed_median=float(g["share_changed"].median()) if len(g) else None)
        for k, g in meas_bin.groupby("lat_bin", observed=True)}

    # outcome coding, registration section 8
    numeric_units = set(meas.loc[meas["share_changed"] > 0, "unit"])
    unmeas_units = set(pairs.loc[pairs["matched"] < 10, "unit"])
    coh["y_num"] = coh["unit"].isin(numeric_units).astype(int)          # primary
    coh["unmeasurable"] = coh["unit"].isin(unmeas_units).astype(int)
    coh["y_num_alt"] = ((coh["y_num"] == 1) | (coh["unmeasurable"] == 1)).astype(int)
    R["rates"] = dict(
        cohort_units=int(len(coh)), registrants=int(coh["cik"].nunique()),
        amendment=dict(events=int(coh["y_amend"].sum()),
                       rate=float(coh["y_amend"].mean()),
                       by_form={f: dict(n=int(len(g)), events=int(g["y_amend"].sum()),
                                        rate=float(g["y_amend"].mean()))
                                for f, g in coh.groupby("form")},
                       by_cohort_quarter={q: dict(n=int(len(g)), events=int(g["y_amend"].sum()),
                                                  rate=float(g["y_amend"].mean()))
                                          for q, g in coh.groupby("quarter")}),
        numeric_change=dict(events=int(coh["y_num"].sum()),
                            rate=float(coh["y_num"].mean()),
                            unmeasurable=int(coh["unmeasurable"].sum()),
                            events_if_unmeasurable_counted=int(coh["y_num_alt"].sum()),
                            by_form={f: dict(n=int(len(g)), events=int(g["y_num"].sum()),
                                             rate=float(g["y_num"].mean()))
                                     for f, g in coh.groupby("form")},
                            by_cohort_quarter={q: dict(n=int(len(g)), events=int(g["y_num"].sum()),
                                                       rate=float(g["y_num"].mean()))
                                               for q, g in coh.groupby("quarter")},
                            by_afs={a: dict(n=int(len(g)), events=int(g["y_num"].sum()),
                                            rate=float(g["y_num"].mean()),
                                            amend_rate=float(g["y_amend"].mean()))
                                    for a, g in coh.groupby("afs_cat")}),
        amendments_per_amended_unit=quantiles(linked["n_amendments"].values),
        units_with_2plus_amendments=int((coh["n_amendments"] >= 2).sum()))
    R["correction_latency_days"] = dict(
        pooled=quantiles(linked["latency"].values),
        by_form={f: quantiles(g["latency"].values) for f, g in linked.groupby("form")},
        share_within_90d=float((linked["latency"] <= 90).mean()),
        share_within_180d=float((linked["latency"] <= 180).mean()),
        share_within_365d=float((linked["latency"] <= 365).mean()))
    lq = {}
    for f, g in coh.groupby("form"):
        qs = np.percentile(g["lag"], [25, 50, 75])
        b = np.digitize(g["lag"], qs)
        lq[f] = dict(quartile_cutpoints=[float(x) for x in qs],
                     ns=[int((b == i).sum()) for i in range(4)],
                     numeric_change_rates=[float(g["y_num"].values[b == i].mean()) for i in range(4)],
                     numeric_change_events=[int(g["y_num"].values[b == i].sum()) for i in range(4)],
                     amendment_rates=[float(g["y_amend"].values[b == i].mean()) for i in range(4)])
    R["rates_by_lag_quartile_within_form"] = lq

    # ---- primary holdout, registered coding
    train = coh[coh["side"] == 0].copy()
    test = coh[coh["side"] == 1].copy()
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
        training_clusters=int(train["cik"].nunique()),
        all_beta=dict(zip(prim["names_full"], [float(x) for x in b_f])),
        all_cluster_se=dict(zip(prim["names_full"], [float(x) for x in se])))

    test_r = test.reset_index(drop=True)
    y_te = test_r["y_num"].values
    form_te = test_r["form"].values
    R["cluster_bootstrap_auc_diff"] = auc_diff_bootstrap(
        y_te, score_f, score_s, test_r["cik"].values, form_te, n_boot)

    # ---- secondary: latency against share changed
    meas_r = meas.reset_index(drop=True)
    rho, rho_p_scipy = stats.spearmanr(meas_r["latency"], meas_r["share_changed"])
    rho_lag, rho_lag_p = stats.spearmanr(meas_r["lag"], meas_r["share_changed"])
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

    # ---- Holm family of three and the registered verdict
    p_family = [R["cluster_bootstrap_auc_diff"]["pooled"]["p_two_sided"],
                R["lag_coefficient_training"]["p_two_sided"],
                R["latency_share_spearman"]["cluster_bootstrap"]["p_two_sided"]]
    p_holm = holm(p_family)
    delta = prim["auc_diff"]
    ci99_low = R["cluster_bootstrap_auc_diff"]["pooled"]["ci99"][0]
    R["holm_family_alpha_0.01"] = dict(
        tests=["pooled_auc_diff_numeric_change", "lag_coefficient",
               "latency_share_spearman"],
        p_raw=[float(x) for x in p_family], p_holm=[float(x) for x in p_holm])
    R["verdict_registered"] = verdict(delta, ci99_low, b_f[lag_idx],
                                      R["lag_coefficient_training"]["p_two_sided"],
                                      rho, p_holm, test["y_num"].sum())
    R["verdict_registered"]["delta_auc"] = float(delta)
    R["verdict_registered"]["ci99"] = R["cluster_bootstrap_auc_diff"]["pooled"]["ci99"]
    R["verdict_registered"]["ci95"] = R["cluster_bootstrap_auc_diff"]["pooled"]["ci95"]
    R["verdict_registered"]["bootstrap_se"] = R["cluster_bootstrap_auc_diff"]["pooled"]["sd"]
    R["verdict_registered"]["target_se_for_90pct_power"] = DELTA_MIN / 3.858

    # ---- registered sensitivities on the unclear cases (section 8 rule 3)
    sens = {}
    # (a) unmeasurable counted as numeric change
    res_a, aux_a = evaluate(train, test, "y_num_alt")
    boot_a = auc_diff_bootstrap(test_r["y_num_alt"].values, aux_a[1], aux_a[0],
                                test_r["cik"].values, form_te, n_boot)
    se_a, _ = cluster_se(aux_a[3], train["y_num_alt"].values, aux_a[4], train["cik"].values)
    li_a = res_a["names_full"].index("lag_feature")
    z_a = aux_a[2][li_a] / se_a[li_a]
    p_a = float(2 * stats.norm.sf(abs(z_a)))
    ph_a = holm([boot_a["pooled"]["p_two_sided"], p_a,
                 R["latency_share_spearman"]["cluster_bootstrap"]["p_two_sided"]])
    sens["unmeasurable_counted_as_change"] = dict(
        auc_diff=res_a["auc_diff"], ci99=boot_a["pooled"]["ci99"],
        holdout_events=int(test["y_num_alt"].sum()),
        verdict=verdict(res_a["auc_diff"], boot_a["pooled"]["ci99"][0],
                        aux_a[2][li_a], p_a, rho, ph_a, test["y_num_alt"].sum()))
    # (b) unmeasurable units dropped (this is Study 105's registered set)
    drop_tr = train[train["unmeasurable"] == 0].copy()
    drop_te = test[test["unmeasurable"] == 0].copy()
    res_b, aux_b = evaluate(drop_tr, drop_te, "y_num")
    dte = drop_te.reset_index(drop=True)
    boot_b = auc_diff_bootstrap(dte["y_num"].values, aux_b[1], aux_b[0],
                                dte["cik"].values, dte["form"].values, n_boot)
    se_b, _ = cluster_se(aux_b[3], drop_tr["y_num"].values, aux_b[4], drop_tr["cik"].values)
    li_b = res_b["names_full"].index("lag_feature")
    z_b = aux_b[2][li_b] / se_b[li_b]
    p_b = float(2 * stats.norm.sf(abs(z_b)))
    ph_b = holm([boot_b["pooled"]["p_two_sided"], p_b,
                 R["latency_share_spearman"]["cluster_bootstrap"]["p_two_sided"]])
    sens["unmeasurable_dropped"] = dict(
        auc_diff=res_b["auc_diff"], ci99=boot_b["pooled"]["ci99"],
        holdout_events=int(drop_te["y_num"].sum()),
        verdict=verdict(res_b["auc_diff"], boot_b["pooled"]["ci99"][0],
                        aux_b[2][li_b], p_b, rho, ph_b, drop_te["y_num"].sum()))
    labels_seen = {sens[k]["verdict"]["label"] for k in sens}
    sens["flips_the_verdict"] = bool(
        any(lab != R["verdict_registered"]["label"] for lab in labels_seen))
    R["registered_sensitivities"] = sens
    if sens["flips_the_verdict"]:
        R["verdict_final"] = ("inconclusive: a registered sensitivity changes the "
                              "verdict (section 8 rule 3)")
    else:
        R["verdict_final"] = R["verdict_registered"]["label"]

    # ---- controls
    # shuffled lag, permuted within form by filer-status cells (section 9)
    base_auc_s = auc(y_te, score_s)
    z_te = Xte_f[:, lag_idx].copy()
    cell_key = pd.Series(list(zip(test_r["form"].values, test_r["afs_cat"].values)))
    cell_pos = [np.asarray(v) for v in cell_key.groupby(cell_key).indices.values()]
    rng = np.random.default_rng(SEED)
    shuf_diffs = []
    for _ in range(n_perm):
        zp = z_te.copy()
        for pos in cell_pos:
            if len(pos) > 1:
                zp[pos] = rng.permutation(z_te[pos])
        Xp = Xte_f.copy()
        Xp[:, lag_idx] = zp
        shuf_diffs.append(auc(y_te, Xp @ b_f) - base_auc_s)
    shuf_diffs = np.array(shuf_diffs)
    R["shuffled_lag_control"] = dict(
        permutations=n_perm, level="form by filer-status cell",
        cells=int(len(cell_pos)), true_auc_diff=float(delta),
        shuffled_mean=float(shuf_diffs.mean()),
        shuffled_sd=float(shuf_diffs.std(ddof=1)),
        shuffled_p95=float(np.percentile(shuf_diffs, 95)),
        shuffled_max=float(shuf_diffs.max()),
        empirical_p=float((1 + (shuf_diffs >= delta).sum()) / (n_perm + 1)))

    # A stricter form of the same control, added before any value was matched
    # (see ADDENDUM_1_113.md). The registered control scrambles the lag column
    # in the holdout only and keeps the coefficients fitted on the real lag, so
    # its null expectation drifts away from zero when the competitor's AUC sits
    # away from 0.5. Here the lag is permuted within the same cells in both
    # halves and the full model is refitted, so no coefficient fitted on the
    # real lag survives. The registered control stays the one the stop rule
    # reads; this one is reported beside it.
    tr_cell = pd.Series(list(zip(train["form"].values, train["afs_cat"].values)))
    tr_pos = [np.asarray(v) for v in tr_cell.groupby(tr_cell).indices.values()]
    y_tr = train["y_num"].values
    z_tr = Xtr_f[:, lag_idx].copy()
    rng2 = np.random.default_rng(SEED + 1)
    n_refit = min(n_perm, 200)
    refit_diffs = []
    for _ in range(n_refit):
        ztr, zte = z_tr.copy(), z_te.copy()
        for pos in tr_pos:
            if len(pos) > 1:
                ztr[pos] = rng2.permutation(z_tr[pos])
        for pos in cell_pos:
            if len(pos) > 1:
                zte[pos] = rng2.permutation(z_te[pos])
        Xtr_p, Xte_p = Xtr_f.copy(), Xte_f.copy()
        Xtr_p[:, lag_idx] = ztr
        Xte_p[:, lag_idx] = zte
        bp, _ = fit_logistic(Xtr_p, y_tr)
        refit_diffs.append(auc(y_te, Xte_p @ bp) - base_auc_s)
    refit_diffs = np.array(refit_diffs)
    R["shuffled_lag_control_refit"] = dict(
        permutations=int(n_refit), level="form by filer-status cell",
        permuted_in="both halves, model refitted", true_auc_diff=float(delta),
        shuffled_mean=float(refit_diffs.mean()),
        shuffled_sd=float(refit_diffs.std(ddof=1)),
        shuffled_p95=float(np.percentile(refit_diffs, 95)),
        shuffled_max=float(refit_diffs.max()),
        empirical_p=float((1 + (refit_diffs >= delta).sum()) / (n_refit + 1)))

    # shuffled linkage control
    amend = pd.read_csv(os.path.join(HERE, "amendments113.csv"),
                        dtype={"cik": str, "period": str})
    amend["filed_dt"] = parse_date(amend["filed"].astype(str))
    coh_dates = coh.copy()
    coh_dates["filed_dt"] = parse_date(coh_dates["filed"].astype(str))
    keys = coh_dates[["unit", "cik", "period", "form", "filed_dt"]].rename(
        columns={"form": "base_form", "filed_dt": "orig_filed"})

    def link_rate(amend_df):
        m = amend_df.merge(keys, on=["cik", "period", "base_form"], how="inner")
        lat = (m["filed_dt"] - m["orig_filed"]).dt.days
        m = m[(lat > 0) & (lat <= 730)]
        return m["unit"].nunique() / len(coh)

    rng = np.random.default_rng(SEED)
    amend_ciks = amend["cik"].values.copy()
    n_link_perm = min(n_perm, 200)
    shuffled_rates = []
    a = amend.copy()
    for _ in range(n_link_perm):
        a["cik"] = rng.permutation(amend_ciks)
        shuffled_rates.append(link_rate(a))
    shuffled_rates = np.array(shuffled_rates)
    true_rate = float(coh["y_amend"].mean())
    R["shuffled_linkage_control"] = dict(
        permutations=int(n_link_perm), true_rate=true_rate,
        shuffled_mean=float(shuffled_rates.mean()),
        shuffled_sd=float(shuffled_rates.std(ddof=1)),
        shuffled_p95=float(np.percentile(shuffled_rates, 95)),
        shuffled_max=float(shuffled_rates.max()),
        ratio_true_to_shuffled_mean=float(true_rate / shuffled_rates.mean()),
        empirical_p=float((1 + (shuffled_rates >= true_rate).sum()) / (n_link_perm + 1)))

    # placebo window, 731 to 1460 days, on the quarters where it is observable
    pl = coh[coh["quarter"].isin(PLACEBO_COHORT)].copy()
    pl_linked = pl[pl["y_amend_placebo"] == 1].copy()
    pl_pairs, _ = build_pairs(pl_linked, num, acol="pl_amend_adsh", latcol="pl_latency")
    pl_meas = pl_pairs[pl_pairs["matched"] >= 10]
    pl_numeric = set(pl_meas.loc[pl_meas["share_changed"] > 0, "unit"])
    pl["y_num_placebo"] = pl["unit"].isin(pl_numeric).astype(int)
    pl_tr = pl[pl["side"] == 0].copy(); pl_te = pl[pl["side"] == 1].copy()
    if pl_te["y_num_placebo"].sum() >= 20:
        res_p, aux_p = evaluate(pl_tr, pl_te, "y_num_placebo")
        pte = pl_te.reset_index(drop=True)
        boot_p = auc_diff_bootstrap(pte["y_num_placebo"].values, aux_p[1], aux_p[0],
                                    pte["cik"].values, pte["form"].values, n_boot)
        R["placebo_window_731_1460"] = dict(
            cohort_quarters=PLACEBO_COHORT, units=int(len(pl)),
            linked=int(len(pl_linked)), measurable=int(len(pl_meas)),
            holdout_events=int(pl_te["y_num_placebo"].sum()),
            auc_diff=res_p["auc_diff"], ci95=boot_p["pooled"]["ci95"],
            ci99=boot_p["pooled"]["ci99"],
            p_two_sided=boot_p["pooled"]["p_two_sided"])
    else:
        R["placebo_window_731_1460"] = dict(
            cohort_quarters=PLACEBO_COHORT, units=int(len(pl)),
            linked=int(len(pl_linked)), measurable=int(len(pl_meas)),
            holdout_events=int(pl_te["y_num_placebo"].sum()),
            note="too few held-out events to estimate; counts reported only")

    # ---- descriptive and exploratory, outside the family and labelled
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

    expl = {}
    for kind in ["cell_uncapped", "form_capped", "log"]:
        res, _ = evaluate(train, test, "y_num", lag_kind=kind)
        expl[f"lag_{kind}"] = {k: res[k] for k in
                               ["auc_simpler", "auc_full", "auc_diff", "by_form"]}
    res, _ = evaluate(train, test, "y_num", use_volume=False)
    expl["competitor_drop_pre_volume"] = {k: res[k] for k in
                                          ["auc_simpler", "auc_full", "auc_diff", "by_form"]}
    res, _ = evaluate(train, test, "y_amend")
    expl["plain_amendment_outcome"] = {k: res[k] for k in
                                       ["auc_simpler", "auc_full", "auc_diff", "by_form"]}
    expl["plain_amendment_outcome"]["holdout_events"] = int(test["y_amend"].sum())
    # largest-filer decile check (retest plan A1)
    big = coh.assign(dec=pd.qcut(coh["pre_volume_raw"].rank(method="first"),
                                 10, labels=False))
    tr_b = big[(big["side"] == 0) & (big["dec"] == 9)]
    te_b = big[(big["side"] == 1) & (big["dec"] == 9)]
    if te_b["y_num"].sum() >= 20:
        res, _ = evaluate(tr_b, te_b, "y_num")
        expl["largest_filer_decile"] = dict(
            train_units=int(len(tr_b)), test_units=int(len(te_b)),
            holdout_events=int(te_b["y_num"].sum()),
            **{k: res[k] for k in ["auc_simpler", "auc_full", "auc_diff"]})
    else:
        expl["largest_filer_decile"] = dict(
            holdout_events=int(te_b["y_num"].sum()), note="too few events")
    # time holdout: first eighteen quarters train, last six test
    tr_t = coh[coh["quarter"].isin(COHORT_QUARTERS[:24])]
    te_t = coh[coh["quarter"].isin(COHORT_QUARTERS[24:])]
    res, _ = evaluate(tr_t, te_t, "y_num")
    expl["time_holdout_first24_to_last12"] = dict(
        train_units=int(len(tr_t)), test_units=int(len(te_t)),
        train_events=int(tr_t["y_num"].sum()), test_events=int(te_t["y_num"].sum()),
        registrant_overlap=int(len(set(tr_t["cik"]) & set(te_t["cik"]))),
        **{k: res[k] for k in ["auc_simpler", "auc_full", "auc_diff", "by_form"]})
    # per-year replication of the primary estimate, descriptive
    per_year = {}
    for y in sorted({q[:4] for q in COHORT_QUARTERS}):
        qs = [q for q in COHORT_QUARTERS if q.startswith(y)]
        tr_y = coh[(coh["side"] == 0) & (coh["quarter"].isin(qs))]
        te_y = coh[(coh["side"] == 1) & (coh["quarter"].isin(qs))]
        if te_y["y_num"].sum() >= 20 and tr_y["y_num"].sum() >= 20:
            res, _ = evaluate(tr_y, te_y, "y_num")
            per_year[y] = dict(test_units=int(len(te_y)),
                               holdout_events=int(te_y["y_num"].sum()),
                               auc_diff=res["auc_diff"])
        else:
            per_year[y] = dict(holdout_events=int(te_y["y_num"].sum()),
                               note="too few events")
    expl["per_year_auc_diff"] = per_year
    R["exploratory"] = expl

    coh.to_csv(os.path.join(HERE, "cohort113_with_outcomes.csv"), index=False)
    with open(os.path.join(HERE, "results", "results113.json"), "w") as f:
        json.dump(R, f, indent=2, default=str)
    print(json.dumps({k: R[k] for k in
                      ["rates", "primary_split", "primary_holdout",
                       "lag_coefficient_training", "cluster_bootstrap_auc_diff",
                       "latency_share_spearman", "holm_family_alpha_0.01",
                       "verdict_registered", "registered_sensitivities",
                       "verdict_final", "shuffled_lag_control",
                       "shuffled_linkage_control", "placebo_window_731_1460"]},
                     indent=2, default=str))
    return R


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "final"
    if stage == "cohort":
        build_cohort()
    elif stage == "final":
        run_final(n_boot=int(sys.argv[2]) if len(sys.argv) > 2 else 2000,
                  n_perm=int(sys.argv[3]) if len(sys.argv) > 3 else 999)
    else:
        raise SystemExit(f"unknown stage {stage}")
