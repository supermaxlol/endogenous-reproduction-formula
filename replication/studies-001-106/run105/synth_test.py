#!/usr/bin/env python3
"""Synthetic end-to-end test of analysis105 (no real data). Run before extraction."""
import os, shutil, sys
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.path.join(HERE, "scratch_synth")
if os.path.exists(SCRATCH):
    shutil.rmtree(SCRATCH)
os.makedirs(os.path.join(SCRATCH, "data"))
os.makedirs(os.path.join(SCRATCH, "results"))
os.environ["STUDY105_HOME"] = SCRATCH
sys.path.insert(0, HERE)
import analysis105 as A

rng = np.random.default_rng(7)
cols = ["adsh", "cik", "afs", "form", "period", "filed", "prevrpt", "nciks"]
quarters = A.ALL_SUB_QUARTERS
rows = {q: [] for q in quarters}
num_rows = []
adsh_n = [0]
def adsh():
    adsh_n[0] += 1
    return f"{adsh_n[0]:010d}-22-{adsh_n[0]:06d}"

for cik in range(1000, 1600):
    afs = rng.choice(["1-LAF", "2-ACC", "4-NON"], p=[.35, .15, .5])
    # pre-period filings
    for q, filed in [("2021q3", "20211101"), ("2021q4", "20220201")]:
        if rng.random() < 0.8:
            rows[q].append([adsh(), cik, afs, "10-Q", "20210930", filed, "0", 1])
    # cohort 10-K in 2022q1, 10-Q in 2022q2
    for q, form, period, base_lag in [("2022q1", "10-K", "20211231", 60),
                                      ("2022q2", "10-Q", "20220331", 40)]:
        lag = int(np.clip(rng.normal(base_lag, 15), 5, 200))
        filed = (pd.Timestamp(period) + pd.Timedelta(days=lag)).strftime("%Y%m%d")
        a0 = adsh()
        rows[q].append([a0, cik, afs, form, period, filed, "0", 1])
        p_amend = 0.02 + max(lag - base_lag, 0) * 0.004
        if rng.random() < p_amend:
            lat = int(rng.integers(10, 400))
            afiled = pd.Timestamp(filed) + pd.Timedelta(days=lat)
            aq = f"{afiled.year}q{(afiled.month - 1) // 3 + 1}"
            if aq in rows:
                a1 = adsh()
                rows[aq].append([a1, cik, afs, form + "/A", period,
                                 afiled.strftime("%Y%m%d"), "0", 1])
                share = min(0.9, lat / 500) if rng.random() < 0.6 else 0.0
                for t in range(50):
                    v = 1000 + t
                    num_rows.append([q, a0, f"Tag{t}", "us-gaap/2021",
                                     period, 0, "USD", "", "", v])
                    v2 = v + 5 if t < share * 50 else v
                    num_rows.append([aq, a1, f"Tag{t}", "us-gaap/2022",
                                     period, 0, "USD", "", "", v2])
for q in quarters:
    pd.DataFrame(rows[q], columns=cols).to_csv(
        os.path.join(SCRATCH, "data", f"{q}_sub.txt"), sep="\t", index=False)
pd.DataFrame(num_rows, columns=["quarter", "adsh", "tag", "version", "ddate",
                                "qtrs", "uom", "segments", "coreg", "value"]).to_csv(
    os.path.join(SCRATCH, "data", "num_linked_rows.tsv"), sep="\t", index=False)

A.build_cohort()
R = A.run_final(n_boot=60, n_perm=49)
assert R["primary_split"]["registrant_overlap"] == 0
assert R["holm_family_alpha_0.01"]["delta_auc"] == R["primary_holdout"]["auc_diff"]
assert len(R["holm_family_alpha_0.01"]["p_holm"]) == 3
print("SYNTH OK", R["rates"]["numeric_change"], R["holm_family_alpha_0.01"])
shutil.rmtree(SCRATCH)
