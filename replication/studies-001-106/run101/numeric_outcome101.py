#!/usr/bin/env python3
"""Exploratory: lag predicting amendment-with-numeric-change (188 units),
same registrant holdout and models as primary. Post-registration."""
import json, os
import numpy as np
import pandas as pd
from analysis101 import auc, fit_logistic, load_sub

HERE = os.path.dirname(os.path.abspath(__file__))
coh = pd.read_csv(os.path.join(HERE, "cohort101.csv"), dtype={"cik": str})
pairs = pd.read_csv(os.path.join(HERE, "results", "gap_pairs101.csv"))
coh["y_num"] = coh["unit"].isin(
    set(pairs.loc[pairs["share_changed"] > 0, "unit"])).astype(int)
raw = pd.concat([load_sub("2023q1"), load_sub("2023q2")], ignore_index=True)
coh["vol_all"] = np.log1p(coh["cik"].map(raw.groupby("cik").size()).astype(float))
coh["vol_nonamend"] = np.log1p(coh["cik"].map(
    raw[~raw["form"].str.contains("/", na=False)].groupby("cik").size()
).fillna(0).astype(float))


def design(df, train, volume_col, with_lag):
    counts = train["afs_cat"].value_counts()
    reference = counts.index[0]
    lag_stats = {f: (g["lag"].mean(), g["lag"].std(ddof=1))
                 for f, g in train.groupby("form")}
    cols = [np.ones(len(df))]
    for c in counts.index:
        if c != reference:
            cols.append((df["afs_cat"] == c).astype(float).values)
    cols.append((df["form"] == "10-K").astype(float).values)
    cols.append(df[volume_col].values)
    if with_lag:
        cols.append(np.array([(r.lag - lag_stats[r.form][0]) /
                              lag_stats[r.form][1] for r in df.itertuples()]))
    return np.column_stack(cols)


train = coh[coh["side"] == 0]; test = coh[coh["side"] == 1]
R = {"numeric_change_units": int(coh["y_num"].sum()),
     "rate": float(coh["y_num"].mean()),
     "by_form": {f: dict(n=int(len(g)), events=int(g["y_num"].sum()),
                         rate=float(g["y_num"].mean()))
                 for f, g in coh.groupby("form")},
     "holdout_events": int(test["y_num"].sum())}
for vol in ["vol_all", "vol_nonamend"]:
    bs, _ = fit_logistic(design(train, train, vol, False), train["y_num"].values)
    bf, _ = fit_logistic(design(train, train, vol, True), train["y_num"].values)
    ss = design(test, train, vol, False) @ bs
    sf = design(test, train, vol, True) @ bf
    out = dict(auc_simpler=float(auc(test["y_num"], ss)),
               auc_full=float(auc(test["y_num"], sf)),
               beta_lag=float(bf[-1]), by_form={})
    out["auc_diff"] = out["auc_full"] - out["auc_simpler"]
    for f in ["10-K", "10-Q"]:
        m = (test["form"] == f).values
        out["by_form"][f] = dict(
            n=int(m.sum()), events=int(test["y_num"].values[m].sum()),
            auc_simpler=float(auc(test["y_num"].values[m], ss[m])),
            auc_full=float(auc(test["y_num"].values[m], sf[m])))
        out["by_form"][f]["auc_diff"] = (out["by_form"][f]["auc_full"] -
                                         out["by_form"][f]["auc_simpler"])
    R[vol] = out
json.dump(R, open(os.path.join(HERE, "results", "numeric_outcome101.json"), "w"),
          indent=2)
print(json.dumps(R, indent=2))
