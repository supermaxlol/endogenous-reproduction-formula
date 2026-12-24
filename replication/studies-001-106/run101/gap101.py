#!/usr/bin/env python3
"""Secondary num.txt gap analysis per PREREGISTRATION_101.md, with one
logged deviation: the registered match key included taxonomy `version`,
which rolls annually (us-gaap/2022 -> us-gaap/2023) and equals the filing
identifier for custom tags, making pairs unmeasurable mechanically.
Corrected key drops `version` and adds `segments` (dropped in the first
extraction pass, causing duplicate keys). Registered-key and
consolidated-only results are reported as sensitivities."""
import json, os
import numpy as np
import pandas as pd
from scipy import stats
from analysis101 import quantiles

HERE = os.path.dirname(os.path.abspath(__file__))


def ols_r2(Xtr, ytr, Xte, yte):
    beta, *_ = np.linalg.lstsq(Xtr, ytr, rcond=None)
    pred = Xte @ beta
    return float(1 - np.sum((yte - pred) ** 2) /
                 np.sum((yte - yte.mean()) ** 2)), beta.tolist()


def build_pairs(linked, num, key):
    dup = num.duplicated(subset=["adsh"] + key, keep="first")
    nd = num[~dup]
    by_adsh = {a: g for a, g in nd.groupby("adsh")}
    rows = []
    for r in linked.itertuples():
        o = by_adsh.get(r.adsh); a = by_adsh.get(r.amend_adsh)
        rec = dict(unit=r.unit, cik=r.cik, form=r.form, lag=r.lag,
                   latency=r.latency, side=r.side,
                   orig_rows=0 if o is None else len(o),
                   amend_rows=0 if a is None else len(a),
                   matched=0, gap_median=np.nan, share_changed=np.nan,
                   gap_mean=np.nan, gap_p90=np.nan, any_change=np.nan)
        if o is not None and a is not None:
            m = o.merge(a, on=key, suffixes=("_o", "_a"))
            m = m[m["value_num_o"].notna() & m["value_num_a"].notna()]
            m = m[m["value_num_o"].abs() >= 1]
            rec["matched"] = int(len(m))
            if len(m) >= 10:
                rel = ((m["value_num_a"] - m["value_num_o"]).abs() /
                       np.maximum(m["value_num_o"].abs(), 1))
                rec["gap_median"] = float(rel.median())
                rec["gap_mean"] = float(rel.mean())
                rec["gap_p90"] = float(rel.quantile(0.9))
                rec["share_changed"] = float(
                    (m["value_num_a"] != m["value_num_o"]).mean())
                rec["any_change"] = float(
                    (m["value_num_a"] != m["value_num_o"]).any())
        rows.append(rec)
    return pd.DataFrame(rows), int(dup.sum())


def summarise(pairs):
    meas = pairs[pairs["matched"] >= 10].copy()
    R = dict(pairs=int(len(pairs)),
             measurable=int(len(meas)),
             unmeasurable=int(len(pairs) - len(meas)),
             matched_zero=int((pairs["matched"] == 0).sum()),
             matched_rows_per_pair=quantiles(pairs["matched"].values))
    if not len(meas):
        return R, meas
    R["gap_median_distribution"] = quantiles(meas["gap_median"].values)
    R["gap_mean_distribution"] = quantiles(meas["gap_mean"].values)
    R["share_changed_distribution"] = quantiles(meas["share_changed"].values)
    R["pairs_zero_change"] = int((meas["share_changed"] == 0).sum())
    R["share_pairs_zero_change"] = float((meas["share_changed"] == 0).mean())
    R["by_form"] = {f: dict(pairs=int(len(g)),
                            zero_change=int((g["share_changed"] == 0).sum()),
                            share_changed_median=float(g["share_changed"].median()),
                            gap_median_median=float(g["gap_median"].median()))
                    for f, g in meas.groupby("form")}
    for name, x in [("latency", meas["latency"]), ("lag", meas["lag"])]:
        for outcome in ["gap_median", "share_changed", "gap_mean"]:
            rho, p = stats.spearmanr(x, meas[outcome])
            R[f"spearman_{name}_vs_{outcome}"] = dict(rho=float(rho), p=float(p))
    meas["log_gap"] = np.log1p(meas["gap_median"])
    tr = meas[meas["side"] == 0]; te = meas[meas["side"] == 1]
    R["split"] = dict(train_pairs=int(len(tr)), test_pairs=int(len(te)),
                      train_registrants=int(tr["cik"].nunique()),
                      test_registrants=int(te["cik"].nunique()))
    def feats(df, cols):
        return np.column_stack([np.ones(len(df))] +
                               [df[c].values.astype(float) for c in cols])
    for outcome in ["log_gap", "share_changed"]:
        for label, cols in [("latency_only", ["latency"]),
                            ("lag_only", ["lag"]),
                            ("latency_plus_lag", ["latency", "lag"])]:
            r2, beta = ols_r2(feats(tr, cols), tr[outcome].values,
                              feats(te, cols), te[outcome].values)
            R[f"heldout_r2_{outcome}_{label}"] = dict(r2=r2, beta=beta)
    return R, meas


def main():
    coh = pd.read_csv(os.path.join(HERE, "cohort101.csv"),
                      dtype={"cik": str, "period": str})
    linked = coh[coh["y"] == 1].copy()
    num = pd.read_csv(os.path.join(HERE, "data", "num_linked_rows.tsv"),
                      sep="\t", dtype=str, low_memory=False)
    num["value_num"] = pd.to_numeric(num["value"], errors="coerce")
    for c in ["tag", "version", "ddate", "qtrs", "uom", "segments", "coreg"]:
        num[c] = num[c].fillna("")
    R = {"num_rows_kept": int(len(num)),
         "distinct_adsh_in_num": int(num["adsh"].nunique()),
         "linked_pairs": int(len(linked)),
         "originals_found_in_num":
             int(len(set(linked["adsh"]) & set(num["adsh"]))),
         "amendments_found_in_num":
             int(len(set(linked["amend_adsh"]) & set(num["adsh"]))),
         "rows_with_segments": int((num["segments"] != "").sum())}
    variants = {
        "corrected_key_no_version_with_segments":
            (num, ["tag", "ddate", "qtrs", "uom", "segments", "coreg"]),
        "registered_key_with_version_and_segments":
            (num, ["tag", "version", "ddate", "qtrs", "uom", "segments", "coreg"]),
        "consolidated_only_corrected_key":
            (num[num["segments"] == ""],
             ["tag", "ddate", "qtrs", "uom", "coreg"]),
    }
    for name, (df, key) in variants.items():
        pairs, ndup = build_pairs(linked, df, key)
        summary, meas = summarise(pairs)
        summary["duplicate_key_rows_dropped"] = ndup
        summary["match_key"] = key
        R[name] = summary
        if name.startswith("corrected"):
            pairs.to_csv(os.path.join(HERE, "results", "gap_pairs101.csv"),
                         index=False)
    with open(os.path.join(HERE, "results", "gap101.json"), "w") as f:
        json.dump(R, f, indent=2)
    print(json.dumps(R, indent=2))


if __name__ == "__main__":
    main()
