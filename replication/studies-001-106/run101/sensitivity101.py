#!/usr/bin/env python3
"""Exploratory sensitivities for Study 101 (post-registration, labelled as such).

1. Volume-leakage check: registered volume counts all submissions by the
   registrant in 2023Q1-Q2, including any amendment filed in those quarters
   (i.e. part of the outcome for early amendments). Variants exclude amended
   forms, or count cohort units only.
2. Lag tail: winsorised within-form z, top-quartile indicator, excluding
   lag > 180 days.
Same registrant holdout split and model family as the primary analysis.
"""
import json, os
import numpy as np
import pandas as pd
from analysis101 import auc, fit_logistic, load_sub, parse_date

HERE = os.path.dirname(os.path.abspath(__file__))
coh = pd.read_csv(os.path.join(HERE, "cohort101.csv"),
                  dtype={"cik": str, "period": str, "filed": str})
coh["filed_dt"] = parse_date(coh["filed"])
coh["amend_filed_dt"] = coh["filed_dt"] + pd.to_timedelta(coh["latency"], unit="D")

raw = pd.concat([load_sub("2023q1"), load_sub("2023q2")], ignore_index=True)
vol_all = raw.groupby("cik").size()
vol_nonamend = raw[~raw["form"].str.contains("/", na=False)].groupby("cik").size()
vol_units = coh.groupby("cik").size()
coh["vol_all"] = np.log1p(coh["cik"].map(vol_all).astype(float))
coh["vol_nonamend"] = np.log1p(coh["cik"].map(vol_nonamend).fillna(0).astype(float))
coh["vol_units"] = np.log1p(coh["cik"].map(vol_units).astype(float))

R = {}
amended = coh[coh["y"] == 1]
R["amendments_filed_within_cohort_quarters"] = int(
    (amended["amend_filed_dt"] <= "2023-06-30").sum())
R["amended_units"] = int(len(amended))
R["volume_raw_distribution"] = {
    str(k): int(v) for k, v in
    coh["cik"].map(vol_all).value_counts().sort_index().items()}
R["amendment_rate_by_volume_raw"] = {
    str(k): dict(n=int(len(g)), rate=float(g["y"].mean()))
    for k, g in coh.groupby(coh["cik"].map(vol_all))}


def design(df, train, volume_col, lag_mode):
    counts = train["afs_cat"].value_counts()
    reference = counts.index[0]
    cats = [c for c in counts.index if c != reference]
    lag_stats = {f: (g["lag"].mean(), g["lag"].std(ddof=1))
                 for f, g in train.groupby("form")}
    q75 = {f: np.percentile(g["lag"], 75) for f, g in train.groupby("form")}
    cols = [np.ones(len(df))]
    for c in cats:
        cols.append((df["afs_cat"] == c).astype(float).values)
    cols.append((df["form"] == "10-K").astype(float).values)
    cols.append(df[volume_col].values)
    if lag_mode is not None:
        z = np.array([(r.lag - lag_stats[r.form][0]) / lag_stats[r.form][1]
                      for r in df.itertuples()])
        if lag_mode == "z":
            feat = z
        elif lag_mode == "z_cap3":
            feat = np.clip(z, -3, 3)
        elif lag_mode == "z_cap2":
            feat = np.clip(z, -2, 2)
        elif lag_mode == "top_quartile":
            feat = np.array([1.0 if r.lag > q75[r.form] else 0.0
                             for r in df.itertuples()])
        elif lag_mode == "log":
            feat = np.log1p(df["lag"].values.astype(float))
        cols.append(feat)
    return np.column_stack(cols)


def run(train, test, volume_col, lag_mode):
    Xs_tr = design(train, train, volume_col, None)
    Xf_tr = design(train, train, volume_col, lag_mode)
    Xs_te = design(test, train, volume_col, None)
    Xf_te = design(test, train, volume_col, lag_mode)
    bs, _ = fit_logistic(Xs_tr, train["y"].values)
    bf, _ = fit_logistic(Xf_tr, train["y"].values)
    ss, sf = Xs_te @ bs, Xf_te @ bf
    out = dict(auc_simpler=float(auc(test["y"], ss)),
               auc_full=float(auc(test["y"], sf)),
               beta_lag=float(bf[-1]), by_form={})
    out["auc_diff"] = out["auc_full"] - out["auc_simpler"]
    for f in ["10-K", "10-Q"]:
        m = (test["form"] == f).values
        out["by_form"][f] = dict(
            auc_simpler=float(auc(test["y"].values[m], ss[m])),
            auc_full=float(auc(test["y"].values[m], sf[m])))
        out["by_form"][f]["auc_diff"] = (out["by_form"][f]["auc_full"] -
                                         out["by_form"][f]["auc_simpler"])
    return out


train = coh[coh["side"] == 0]
test = coh[coh["side"] == 1]
R["variants_holdout"] = {}
for vol in ["vol_all", "vol_nonamend", "vol_units"]:
    for lag_mode in ["z", "z_cap3", "z_cap2", "top_quartile", "log"]:
        R["variants_holdout"][f"{vol}+{lag_mode}"] = run(train, test, vol, lag_mode)
# exclude extreme lag
tr2 = train[train["lag"] <= 180]; te2 = test[test["lag"] <= 180]
R["exclude_lag_gt180"] = dict(
    train_n=int(len(tr2)), test_n=int(len(te2)),
    test_amended=int(te2["y"].sum()),
    **run(tr2, te2, "vol_nonamend", "z"))
R["exclude_lag_gt180_registered_volume"] = run(tr2, te2, "vol_all", "z")
# no volume at all in simpler model
coh["vol_zero"] = 0.0
train = coh[coh["side"] == 0]; test = coh[coh["side"] == 1]
R["no_volume_z"] = run(train, test, "vol_zero", "z")

with open(os.path.join(HERE, "results", "sensitivity101.json"), "w") as f:
    json.dump(R, f, indent=2)
print(json.dumps(R, indent=2))
