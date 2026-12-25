#!/usr/bin/env python3
"""Synthetic end-to-end test of analysis113 (no real data, no real outcome).

Run before the single real run. Two passes: one with a planted lag effect,
which the pipeline should find, and one with no effect, which it should not.
The point is to catch code faults and miscoded verdicts before the one run the
registration allows, not to learn anything about the SEC data.

Usage: synth_test113.py
"""
import json, os, shutil, sys
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
COLS = ["adsh", "cik", "afs", "form", "period", "filed", "prevrpt", "nciks"]
NUM_COLS = ["quarter", "adsh", "tag", "version", "ddate", "qtrs", "uom",
            "segments", "coreg", "value"]


def quarter_of(ts):
    return f"{ts.year}q{(ts.month - 1) // 3 + 1}"


def period_for(q):
    y, qq = int(q[:4]), int(q[5])
    end = {1: "0331", 2: "0630", 3: "0930", 4: "1231"}[qq]
    return f"{y}{end}"


def build(scratch, effect, seed):
    """effect=True plants a lag->amendment relationship; False plants none."""
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    os.makedirs(os.path.join(scratch, "data"))
    os.makedirs(os.path.join(scratch, "results"))
    os.environ["STUDY113_HOME"] = scratch
    for m in [k for k in list(sys.modules) if k == "analysis113"]:
        del sys.modules[m]
    sys.path.insert(0, HERE)
    import analysis113 as A

    rng = np.random.default_rng(seed)
    rows = {q: [] for q in A.SUB_QUARTERS}
    num_rows = []
    counter = [0]

    def adsh():
        counter[0] += 1
        return f"{counter[0]:010d}-13-{counter[0]:06d}"

    for cik in range(1000, 1800):
        afs = rng.choice(["1-LAF", "2-ACC", "4-NON"], p=[.35, .15, .5])
        for q in A.SUB_QUARTERS:
            if q not in A.COHORT_QUARTERS:
                # pre-period filings only, for the rolling volume control
                if rng.random() < 0.7:
                    rows[q].append([adsh(), cik, afs, "10-Q", period_for(q),
                                    (pd.Timestamp(period_for(q)) +
                                     pd.Timedelta(days=45)).strftime("%Y%m%d"), "0", 1])
                continue
            if rng.random() > 0.55:
                continue
            form = "10-K" if q.endswith("q1") else "10-Q"
            base_lag = 60 if form == "10-K" else 40
            period = period_for(q)
            lag = int(np.clip(rng.normal(base_lag, 15), 5, 200))
            filed = pd.Timestamp(period) + pd.Timedelta(days=lag)
            if quarter_of(filed) != q:
                filed = pd.Timestamp(period) + pd.Timedelta(days=min(lag, 80))
            a0 = adsh()
            rows[q].append([a0, cik, afs, form, period,
                            filed.strftime("%Y%m%d"), "0", 1])
            # a few extra filings so the pre-period volume control varies
            p_amend = 0.03 + (max(lag - base_lag, 0) * 0.004 if effect else 0.0)
            if rng.random() < p_amend:
                lat = int(rng.integers(10, 700))
                afiled = filed + pd.Timedelta(days=lat)
                aq = quarter_of(afiled)
                if aq in rows:
                    a1 = adsh()
                    rows[aq].append([a1, cik, afs, form + "/A", period,
                                     afiled.strftime("%Y%m%d"), "0", 1])
                    changed = rng.random() < 0.55
                    share = min(0.9, lat / 800) if changed else 0.0
                    ntags = 50 if rng.random() > 0.08 else 4   # some unmeasurable
                    for t in range(ntags):
                        v = 1000 + t
                        num_rows.append([q, a0, f"Tag{t}", "us-gaap/2012",
                                         period, 0, "USD", "", "", v])
                        v2 = v + 5 if t < share * ntags else v
                        num_rows.append([aq, a1, f"Tag{t}", "us-gaap/2013",
                                         period, 0, "USD", "", "", v2])
            # placebo-window amendment, planted with no lag relationship
            if rng.random() < 0.02:
                lat = int(rng.integers(760, 1400))
                afiled = filed + pd.Timedelta(days=lat)
                aq = quarter_of(afiled)
                if aq in rows:
                    a2 = adsh()
                    rows[aq].append([a2, cik, afs, form + "/A", period,
                                     afiled.strftime("%Y%m%d"), "0", 1])
                    share = 0.4 if rng.random() < 0.5 else 0.0
                    for t in range(50):
                        v = 1000 + t
                        num_rows.append([q, a0, f"Tag{t}", "us-gaap/2012",
                                         period, 0, "USD", "", "", v])
                        v2 = v + 5 if t < share * 50 else v
                        num_rows.append([aq, a2, f"Tag{t}", "us-gaap/2013",
                                         period, 0, "USD", "", "", v2])

    for q in A.SUB_QUARTERS:
        pd.DataFrame(rows[q], columns=COLS).to_csv(
            os.path.join(scratch, "data", f"{q}_sub.txt"), sep="\t", index=False)
    num = pd.DataFrame(num_rows, columns=NUM_COLS).drop_duplicates(
        subset=["adsh", "tag", "ddate", "qtrs", "uom", "segments", "coreg"])
    num.to_csv(os.path.join(scratch, "data", "num_linked_rows.tsv"),
               sep="\t", index=False)
    return A


def run(effect, seed, scratch_name):
    scratch = os.path.join(HERE, scratch_name)
    A = build(scratch, effect, seed)
    A.build_cohort()
    R = A.run_final(n_boot=120, n_perm=60)
    v = R["verdict_registered"]
    out = dict(effect_planted=effect,
               units=R["rates"]["cohort_units"],
               amended=R["rates"]["amendment"]["events"],
               numeric_events=R["rates"]["numeric_change"]["events"],
               unmeasurable=R["rates"]["numeric_change"]["unmeasurable"],
               holdout_events=v["held_out_events"],
               auc_diff=round(v["delta_auc"], 4),
               ci99=[round(x, 4) for x in v["ci99"]],
               label=v["label"], final=R["verdict_final"],
               sens_labels={k: R["registered_sensitivities"][k]["verdict"]["label"]
                            for k in ["unmeasurable_counted_as_change",
                                      "unmeasurable_dropped"]},
               shuffled_lag_mean=round(R["shuffled_lag_control"]["shuffled_mean"], 4),
               shuffled_lag_p=R["shuffled_lag_control"]["empirical_p"],
               competitor_auc=round(R["primary_holdout"]["auc_simpler"], 4),
               refit_mean=round(R["shuffled_lag_control_refit"]["shuffled_mean"], 4),
               refit_p=R["shuffled_lag_control_refit"]["empirical_p"],
               linkage_p=R["shuffled_linkage_control"]["empirical_p"],
               placebo=R["placebo_window_731_1460"].get("auc_diff",
                                                        R["placebo_window_731_1460"].get("note")),
               holm=[round(x, 4) for x in R["holm_family_alpha_0.01"]["p_holm"]],
               per_year_keys=len(R["exploratory"]["per_year_auc_diff"]))
    shutil.rmtree(scratch)
    return out


def main():
    res = {}
    res["with_effect"] = run(True, 7, "scratch_synth_effect")
    res["no_effect"] = run(False, 11, "scratch_synth_null")
    print(json.dumps(res, indent=2))
    checks = []
    a, b = res["with_effect"], res["no_effect"]
    checks.append(("planted effect is found positive", a["auc_diff"] > 0.01))
    checks.append(("planted effect beats its own shuffles", a["shuffled_lag_p"] <= 0.05))
    # The registered control keeps the real coefficients and scrambles the
    # holdout column, so its null mean drifts with the competitor's distance
    # from 0.5 (see ADDENDUM_1_113.md). Check the drift has the sign that
    # explanation predicts, and that the refit control, which has no such
    # drift, does centre near zero.
    drift_ok = (a["shuffled_lag_mean"] - 0.0) * (0.5 - a["competitor_auc"]) >= 0
    checks.append(("registered control drifts in the direction the addendum "
                   "predicts", drift_ok))
    checks.append(("refit control centres near zero, effect run",
                   abs(a["refit_mean"]) < 0.02))
    checks.append(("refit control centres near zero, null run",
                   abs(b["refit_mean"]) < 0.02))
    checks.append(("refit control also rejects on the planted effect",
                   a["refit_p"] <= 0.05))
    checks.append(("null run does not clear the failure term",
                   not b["label"].startswith("supported")))
    checks.append(("verdict labels are from the registered set",
                   all(r["label"].split(":")[0] in
                       ("supported", "supported at reduced power",
                        "not supported", "inconclusive")
                       for r in (a, b))))
    checks.append(("both sensitivities report a verdict",
                   all(len(r["sens_labels"]) == 2 for r in (a, b))))
    checks.append(("unmeasurable pairs were produced", a["unmeasurable"] > 0))
    checks.append(("linkage control runs", 0 < a["linkage_p"] <= 1))
    checks.append(("nine cohort years are reported", a["per_year_keys"] == 9))
    bad = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(("PASS  " if ok else "FAIL  ") + name)
    print("synthetic test:", "all checks pass" if not bad else f"{len(bad)} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
