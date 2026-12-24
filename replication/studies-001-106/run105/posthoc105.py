#!/usr/bin/env python3
"""Post-hoc defect checks for Study 105, run after the registered final
analysis and labelled exploratory. Does not replace any registered result.
1. log(nciks) separation: no numeric-change events among nciks>1 units,
   so its registered coefficient diverges; sensitivity dropping it.
2. cell_uncapped exploratory variant in the registered run was capped
   by a string-suffix bug ('cell_uncapped'.endswith('capped')); corrected.
3. Shuffled-lag control distribution replicated (seed 105) and with a
   second seed, to verify the heavy tail is in the procedure, not a bug.
"""
import json, os
import numpy as np
import pandas as pd
from analysis105 import evaluate, lag_feature_values, auc, cluster_se
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
coh = pd.read_csv(os.path.join(HERE, "cohort105_with_outcomes.csv"),
                  dtype={"cik": str})
train = coh[coh["side"] == 0].copy()
test = coh[coh["side"] == 1].copy()
R = {}

R["nciks_separation"] = {
    str(side): dict(n=int(len(g)), nciks_gt1=int((g["log_nciks"] > 0).sum()),
                    events_nciks_gt1=int(g.loc[g["log_nciks"] > 0, "y_num"].sum()),
                    amend_nciks_gt1=int(g.loc[g["log_nciks"] > 0, "y_amend"].sum()))
    for side, g in coh.groupby("side")}

for label, kw in [("drop_log_nciks", dict(use_nciks=False)),
                  ("drop_volume_and_nciks", dict(use_volume=False, use_nciks=False)),
                  ("cell_uncapped_corrected", dict(lag_kind="cell_uncapped"))]:
    res, aux = evaluate(train, test, "y_num", **kw)
    entry = {k: res[k] for k in ["names_full", "beta_full", "auc_simpler",
                                 "auc_full", "auc_diff", "by_form"]}
    # lag coefficient with cluster SE for the drop-nciks variant
    _, _, b_f, Xtr_f, p_tr_f, _, _ = aux
    se, _ = cluster_se(Xtr_f, train["y_num"].values, p_tr_f, train["cik"].values)
    i = res["names_full"].index("lag_feature")
    entry["lag_beta"] = float(b_f[i])
    entry["lag_cluster_se"] = float(se[i])
    entry["lag_p_two_sided"] = float(2 * stats.norm.sf(abs(b_f[i] / se[i])))
    R[label] = entry

# plain amendment outcome without nciks too
res, _ = evaluate(train, test, "y_amend", use_nciks=False)
R["plain_amendment_drop_log_nciks"] = {k: res[k] for k in
                                       ["auc_simpler", "auc_full", "auc_diff", "by_form"]}

# shuffled-lag replication
prim, aux = evaluate(train, test, "y_num")
score_s, score_f, b_f, Xtr_f, p_tr_f, design, Xte_f = aux
test_r = test.reset_index(drop=True)
y_te = test_r["y_num"].values
form_te = test_r["form"].values
lag_col = prim["names_full"].index("lag_feature")
base = auc(y_te, score_s)
for seed in [105, 999]:
    rng = np.random.default_rng(seed)
    diffs = []
    test_lag = test_r["lag"].values.copy()
    for _ in range(999):
        perm_lag = test_lag.copy()
        for f in ["10-K", "10-Q"]:
            m = form_te == f
            perm_lag[m] = rng.permutation(test_lag[m])
        df_perm = test_r.copy()
        df_perm["lag"] = perm_lag
        Xp = Xte_f.copy()
        Xp[:, lag_col] = lag_feature_values(df_perm, train, "cell_capped")
        diffs.append(auc(y_te, Xp @ b_f) - base)
    d = np.array(diffs)
    R[f"shuffled_lag_seed{seed}"] = dict(
        mean=float(d.mean()), sd=float(d.std(ddof=1)),
        p50=float(np.percentile(d, 50)), p95=float(np.percentile(d, 95)),
        p99=float(np.percentile(d, 99)), max=float(d.max()),
        n_ge_true=int((d >= prim["auc_diff"]).sum()),
        true_auc_diff=float(prim["auc_diff"]))

# Corrected shuffled-lag control: permute within form x afs cell.
# The registered within-form permutation is not exchangeable for a
# cell-standardised predictor: it breaks the lag-afs association, so
# shuffled z carries afs information (events are disproportionately
# 4-NON), giving a heavy right tail (one of 999 at +0.058, next +0.011).
for seed in [105, 999]:
    rng = np.random.default_rng(seed)
    diffs = []
    test_lag = test_r["lag"].values.copy()
    cells = list(test_r.groupby(["form", "afs_cat"]).indices.values())
    for _ in range(999):
        perm_lag = test_lag.copy()
        for idx in cells:
            perm_lag[idx] = rng.permutation(test_lag[idx])
        df_perm = test_r.copy()
        df_perm["lag"] = perm_lag
        Xp = Xte_f.copy()
        Xp[:, lag_col] = lag_feature_values(df_perm, train, "cell_capped")
        diffs.append(auc(y_te, Xp @ b_f) - base)
    d = np.array(diffs)
    R[f"shuffled_lag_within_cell_seed{seed}"] = dict(
        mean=float(d.mean()), sd=float(d.std(ddof=1)),
        p50=float(np.percentile(d, 50)), p95=float(np.percentile(d, 95)),
        p99=float(np.percentile(d, 99)), max=float(d.max()),
        n_ge_true=int((d >= prim["auc_diff"]).sum()),
        empirical_p=float((1 + (d >= prim["auc_diff"]).sum()) / 1000),
        true_auc_diff=float(prim["auc_diff"]))

with open(os.path.join(HERE, "results", "posthoc105.json"), "w") as f:
    json.dump(R, f, indent=2, default=str)
print(json.dumps(R, indent=2, default=str))
