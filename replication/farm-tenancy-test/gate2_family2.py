"""Gate 2 (payment contingency) and, only if the gate passes, the
preregistered Family 2 holdout. SAT India only; East India excluded
in advance (its recorded rent failed the bridge as post-harvest
transfer).

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Gate (REAL_MEASUREMENT_BETTER_DATA_PREREGISTRATION.md, Family 2):
merge the cultivation input module for cost-sharing and input
margins; count same-subplot contract switching; characterise the
village-merge unmatched share. The preregistration states no
numeric gate threshold; the operational criteria applied here,
fixed before any outcome was estimated, are: input-module merge
coverage at least 95 percent of SAT leased-in units; village
known or recoverable for at least 95 percent of SAT leased-in
units; both contract types present in enough villages for a
state-stratified village holdout. Switching is counted and
reported (it governs plot fixed-effect feasibility; no minimum
is required by the preregistration). If the gate fails, no
outcome is estimated.

Outcome family (only on gate pass): log retained income per acre
(output minus payment, per the bridge definition) on share
contract interacted with the centred leave-one-out village-year
common shock, fixed-rent comparator, reweighted within
year-season strata to a common mean payment (exponential tilting,
effective sample size reported), villages split once stratified
by state, interaction estimated on training villages and
evaluated on held-out villages. Registered direction: retained
income under share contracts falls less in common bad shocks, so
with the shock coded as good-times village-year mean log output
the interaction is expected negative. Companion: residual
variance of log retained income by contract within village-year.
Simpler competitors: contract main effect with no interaction;
village-year mean output alone. Controls: owned plots (payment
covariation at fixed-rent level; owned-by-shock interaction as
specificity arm), shuffled contract labels within
village-year-season, rainfall shock proxy cross-check. Holm
correction within the family at alpha 0.01 over four tests:
primary interaction, companion variance, rainfall interaction,
owned-arm interaction. Cluster-robust (village) standard errors
with a wild cluster bootstrap p-value for the primary.
"""

import hashlib
import io
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
RNG = np.random.default_rng(20261215)
SEED = 20261215


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def clean(s):
    s = pd.to_numeric(s, errors="coerce")
    return s.where(s >= 0)


def load_sat_cropping():
    df = pd.read_excel(DATA / "raw" /
                       "Data on Cropping Pattern and Output of SAT India.xlsx")
    df.columns = [c.strip().lower() for c in df.columns]
    df["ow"] = df["ow_stat"].astype(str).str.strip().str.upper()
    df["season_n"] = df["season"].astype(str).str.strip().str.title()
    df["plot_code_n"] = df["plot_code"].astype(str).str.strip().str.upper()
    df["vdsid_hhid"] = df["vdsid_hhid"].astype(str).str.strip()
    df["rent_for_n"] = df["rent_for"].astype(str).str.strip().str.title()
    for c in ["plot_area", "prct_area", "rent_val", "op_main_prod_qty",
              "op_main_prod_rate", "op_by_prod_qty", "op_by_prod_rate",
              "irri_area"]:
        df[c] = clean(df[c])
    df["out_val"] = ((df["op_main_prod_qty"] * df["op_main_prod_rate"]).fillna(0)
                     + (df["op_by_prod_qty"] * df["op_by_prod_rate"]).fillna(0))
    df["crop_area"] = df["plot_area"] * df["prct_area"] / 100.0
    sub = df[df["ow"].isin(["OW", "LI", "SI"])].copy()
    agg = (sub.groupby(["vdsid_hhid", "sur_yr", "plot_code_n", "season_n", "ow"],
                       as_index=False)
           .agg(out_val=("out_val", "sum"), crop_area=("crop_area", "sum"),
                plot_area=("plot_area", "first"), irri_area=("irri_area", "first"),
                rent_val=("rent_val", "first"), rent_for_n=("rent_for_n", "first"),
                n_crop_rows=("out_val", "size")))
    agg["out_acre"] = agg["out_val"] / agg["crop_area"].replace(0, np.nan)
    agg["pay_acre"] = agg["rent_val"]
    agg["retained_acre"] = agg["out_acre"] - agg["pay_acre"]
    return agg


def load_village(agg):
    comp = pd.read_csv(DATA / "icrisat_file_8992", sep="\t",
                       usecols=["vdsid_hhid", "sur_yr", "village", "state",
                                "rain_annual_mm"], dtype=str)
    for c in comp.columns:
        comp[c] = comp[c].astype(str).str.strip(' "')
    comp["sur_yr"] = pd.to_numeric(comp["sur_yr"], errors="coerce")
    comp["rain_mm"] = pd.to_numeric(comp["rain_annual_mm"], errors="coerce")
    # Household village/state consistency and village-year rainfall
    # uniqueness, checked before any recovery is used.
    hh = comp.groupby("vdsid_hhid").agg(nvill=("village", "nunique"),
                                        nstate=("state", "nunique"),
                                        village_hh=("village", "first"),
                                        state_hh=("state", "first"))
    vy_rain = (comp.groupby(["village", "sur_yr"])
               .agg(nrain=("rain_mm", "nunique"), rain_mm=("rain_mm", "first"))
               .reset_index())
    loc = comp.drop_duplicates(["vdsid_hhid", "sur_yr"])[
        ["vdsid_hhid", "sur_yr", "village", "state"]]
    out = agg.merge(loc, on=["vdsid_hhid", "sur_yr"], how="left")
    out["village_direct"] = out["village"]
    out = out.merge(hh[["village_hh", "state_hh"]], left_on="vdsid_hhid",
                    right_index=True, how="left")
    out["village_recovered"] = out["village"].isna() & out["village_hh"].notna()
    out["village"] = out["village"].fillna(out["village_hh"])
    out["state"] = out["state"].fillna(out["state_hh"])
    out = out.merge(vy_rain[["village", "sur_yr", "rain_mm"]],
                    on=["village", "sur_yr"], how="left")
    checks = {
        "compiled_rows": int(len(comp)),
        "compiled_households": int(comp["vdsid_hhid"].nunique()),
        "households_multiple_villages": int((hh["nvill"] > 1).sum()),
        "households_multiple_states": int((hh["nstate"] > 1).sum()),
        "village_year_cells": int(len(vy_rain)),
        "village_year_max_distinct_rainfall": int(vy_rain["nrain"].max()),
    }
    return out, checks


def load_inputs():
    """Cultivation Input Details, SAT India, from inside file 6590
    (6. Cultivation.zip) in deposit doi:10.21421/D2/HDEUKU."""
    z = zipfile.ZipFile(DATA / "icrisat_file_6590")
    nested_name = "6. Cultivation/Data on Cultivation Input Details of SAT India.zip"
    nested = z.read(nested_name)
    zz = zipfile.ZipFile(io.BytesIO(nested))
    csv_name = zz.namelist()[0]
    with zz.open(csv_name) as fh:
        inp = pd.read_csv(fh, low_memory=False)
    meta = {
        "deposit_doi": "10.21421/D2/HDEUKU",
        "dataverse_file_id": 6590,
        "nested_member": nested_name,
        "nested_zip_sha256": hashlib.sha256(nested).hexdigest(),
        "csv_member": csv_name,
        "csv_bytes_uncompressed": int(zz.getinfo(csv_name).file_size),
        "rows": int(len(inp)),
        "columns": list(inp.columns),
    }
    inp.columns = [c.strip().lower() for c in inp.columns]
    inp["vdsid_hhid"] = inp["vdsid_hhid"].astype(str).str.strip()
    inp["plot_code_n"] = inp["plot_code"].astype(str).str.strip().str.upper()
    inp["season_n"] = inp["season"].astype(str).str.strip().str.title()
    inp["lab_type_n"] = inp["lab_type"].astype(str).str.strip().str.upper()
    for c in ["work_hr", "wage", "qty_mat", "rate_mat", "val_mat", "plot_area"]:
        inp[c] = clean(inp[c])
    # Deposit data-management program (file 8995): lab_cost = sum(wage),
    # mat_cost = sum(val_mat). Wage is the row labour value, not a rate.
    inp["fam_lab_val"] = np.where(
        inp["lab_type_n"].isin(["FC", "FM", "FF", "EF", "EM"]), inp["wage"], 0.0)
    inp["hired_lab_val"] = np.where(
        inp["lab_type_n"].isin(["HF", "HM", "HC"]), inp["wage"], 0.0)
    inp["source_n"] = inp["source_mat"].astype(str).str.strip()
    for code, lab in [("1", "own"), ("2", "purchased"), ("3", "loan_credit"),
                      ("4", "hired"), ("5", "other_gift_exchange")]:
        inp[f"mat_val_src_{lab}"] = np.where(inp["source_n"] == code,
                                             inp["val_mat"].fillna(0), 0.0)
    g = (inp.groupby(["vdsid_hhid", "sur_yr", "plot_code_n", "season_n"],
                     as_index=False)
         .agg(n_input_rows=("val_mat", "size"), mat_val=("val_mat", "sum"),
              mat_rows=("val_mat", "count"), lab_val=("wage", "sum"),
              fam_lab_val=("fam_lab_val", "sum"),
              hired_lab_val=("hired_lab_val", "sum"),
              work_hr=("work_hr", "sum"), inp_plot_area=("plot_area", "first"),
              **{f"mat_val_src_{lab}": (f"mat_val_src_{lab}", "sum")
                 for lab in ["own", "purchased", "loan_credit", "hired",
                             "other_gift_exchange"]}))
    meta["input_units"] = int(len(g))
    meta["years"] = {int(k): int(v) for k, v in
                     inp["sur_yr"].value_counts().sort_index().items()}
    meta["households"] = int(inp["vdsid_hhid"].nunique())
    meta["lab_type_counts"] = {str(k): int(v) for k, v in
                               inp["lab_type_n"].value_counts().head(16).items()}
    meta["source_mat_counts"] = {str(k): int(v) for k, v in
                                 inp["source_n"].value_counts().head(8).items()}
    meta["remarks_share_mentions"] = int(
        inp["remarks"].astype(str).str.contains("share", case=False).sum())
    meta["remarks_landlord_mentions"] = int(
        inp["remarks"].astype(str).str.contains("landlord", case=False).sum())
    return g, meta


def desc(s):
    s = pd.Series(s).dropna()
    if len(s) == 0:
        return {"n": 0}
    return {"n": int(len(s)), "mean": float(s.mean()),
            "median": float(s.median()),
            "p25": float(s.quantile(0.25)), "p75": float(s.quantile(0.75))}


def gate(agg):
    leased = agg[agg["ow"].isin(["LI", "SI"])]
    g = {}
    g["sat_units"] = int(len(agg))
    g["sat_units_by_contract"] = {k: int(v) for k, v in
                                  agg["ow"].value_counts().items()}
    # Input merge coverage.
    g["input_merge_share_all"] = float(agg["n_input_rows"].notna().mean())
    g["input_merge_share_by_contract"] = {
        k: float(v) for k, v in
        agg.groupby("ow")["n_input_rows"].apply(lambda s: s.notna().mean()).items()}
    g["input_merge_share_leased"] = float(leased["n_input_rows"].notna().mean())
    g["input_merge_share_leased_by_year"] = {
        int(k): float(v) for k, v in
        leased.groupby("sur_yr")["n_input_rows"]
        .apply(lambda s: s.notna().mean()).items()}
    both_area = agg[agg["inp_plot_area"].notna() & agg["plot_area"].notna()]
    g["input_vs_cropping_plot_area_equal_share"] = float(
        (np.abs(both_area["inp_plot_area"] - both_area["plot_area"]) < 1e-9).mean())
    # Input margins per acre by contract (gate descriptives).
    a = agg.copy()
    for c in ["mat_val", "lab_val", "fam_lab_val", "hired_lab_val", "work_hr"]:
        a[c + "_acre"] = a[c] / a["plot_area"].replace(0, np.nan)
    a["input_val_acre"] = a["mat_val_acre"] + a["lab_val_acre"]
    a["hired_share_lab_val"] = a["hired_lab_val"] / a["lab_val"].replace(0, np.nan)
    margins = {}
    for ow, sub in a.groupby("ow"):
        margins[ow] = {c: desc(sub[c]) for c in
                       ["mat_val_acre", "lab_val_acre", "input_val_acre",
                        "work_hr_acre", "hired_share_lab_val"]}
        src_tot = sub[[f"mat_val_src_{lab}" for lab in
                       ["own", "purchased", "loan_credit", "hired",
                        "other_gift_exchange"]]].sum()
        margins[ow]["material_value_source_shares"] = {
            lab: float(src_tot[f"mat_val_src_{lab}"] / src_tot.sum())
            if src_tot.sum() > 0 else None
            for lab in ["own", "purchased", "loan_credit", "hired",
                        "other_gift_exchange"]}
    g["input_margins_by_contract"] = margins
    # Switching.
    sw = {}
    for keys, label in [(["vdsid_hhid", "plot_code_n"], "household_plot"),
                        (["vdsid_hhid", "plot_code_n", "season_n"],
                         "household_plot_season")]:
        s = agg.groupby(keys).agg(
            n=("ow", "size"), years=("sur_yr", "nunique"),
            contracts=("ow", lambda x: tuple(sorted(set(x)))))
        sw[label] = {
            "subplots": int(len(s)),
            "multi_year_subplots": int((s["years"] > 1).sum()),
            "leased_ever_subplots": int(
                s["contracts"].apply(lambda t: "LI" in t or "SI" in t).sum()),
            "both_LI_SI_ever": int(
                s["contracts"].apply(lambda t: "LI" in t and "SI" in t).sum()),
            "any_contract_change": int(
                s["contracts"].apply(lambda t: len(t) > 1).sum()),
            "contract_set_counts": {"+".join(k): int(v) for k, v in
                                    s["contracts"].value_counts().items()},
        }
    a2 = agg.sort_values(["vdsid_hhid", "plot_code_n", "season_n", "sur_yr"])
    a2["prev_ow"] = a2.groupby(["vdsid_hhid", "plot_code_n", "season_n"])["ow"].shift()
    tr = a2[a2["prev_ow"].notna()]
    sw["transitions_household_plot_season"] = {
        "consecutive_observation_pairs": int(len(tr)),
        "matrix_prev_to_current": {
            f"{p}->{c}": int(n) for (p, c), n in
            tr.groupby(["prev_ow", "ow"]).size().items()},
        "LI_SI_transitions_either_direction": int(
            (((tr["prev_ow"] == "LI") & (tr["ow"] == "SI")) |
             ((tr["prev_ow"] == "SI") & (tr["ow"] == "LI"))).sum()),
    }
    g["switching"] = sw
    # Village-merge unmatched characterisation (SAT; the 9.7 percent
    # figure in the bridge pooled SAT and East).
    un = agg[agg["village_direct"].isna()]
    g["village_direct_match_share_sat"] = float(agg["village_direct"].notna().mean())
    g["village_direct_match_share_by_contract"] = {
        k: float(v) for k, v in
        agg.groupby("ow")["village_direct"].apply(lambda s: s.notna().mean()).items()}
    g["village_unmatched_by_year"] = {
        int(k): {"n": int(len(v)), "unmatched": int(v["village_direct"].isna().sum()),
                 "share": float(v["village_direct"].isna().mean())}
        for k, v in agg.groupby("sur_yr")}
    g["village_unmatched_leased"] = {
        "n": int(len(un[un["ow"].isin(["LI", "SI"])])),
        "by_contract": {k: int(v) for k, v in
                        un[un["ow"].isin(["LI", "SI"])]["ow"].value_counts().items()},
        "share_of_leased": float(
            len(un[un["ow"].isin(["LI", "SI"])]) / max(len(leased), 1)),
    }
    g["unmatched_households"] = int(un["vdsid_hhid"].nunique())
    g["sat_households"] = int(agg["vdsid_hhid"].nunique())
    g["unmatched_recovered_via_household_other_year_share"] = float(
        un["village_recovered"].mean()) if len(un) else None
    g["village_known_after_recovery_share"] = float(agg["village"].notna().mean())
    g["village_known_after_recovery_share_leased"] = float(
        leased["village"].notna().mean())
    g["still_unmatched_units"] = int(agg["village"].isna().sum())
    g["still_unmatched_households"] = int(
        agg.loc[agg["village"].isna(), "vdsid_hhid"].nunique())
    g["still_unmatched_by_contract"] = {
        k: int(v) for k, v in
        agg.loc[agg["village"].isna(), "ow"].value_counts().items()}
    for lab, sub in [("direct_matched", agg[agg["village_direct"].notna()]),
                     ("direct_unmatched", un)]:
        g[f"characteristics_{lab}"] = {
            c: desc(sub[c]) for c in ["pay_acre", "out_acre", "plot_area"]}
    g["sat_villages"] = int(agg["village"].nunique())
    g["sat_villages_by_state"] = {
        k: int(v) for k, v in agg.groupby("state")["village"].nunique().items()}
    vill_contract = (leased.dropna(subset=["village"])
                     .groupby("village")["ow"].nunique())
    g["villages_with_both_leased_contracts"] = int((vill_contract == 2).sum())
    g["villages_with_any_leased"] = int(len(vill_contract))
    g["cost_sharing_payer_field_present"] = False
    g["cost_sharing_note"] = (
        "The input module records operation, labour type, material, "
        "quantity, value and material source (own/purchased/loan-credit/"
        "hired/other) at household-plot-season level. It has no field "
        "for who bore the cost as between landlord and tenant, and no "
        "contractual share rate. Cost-sharing therefore remains "
        "unrecorded, as named in the preregistration confounds; input "
        "margins themselves are measurable at subplot-season level.")
    g["criteria"] = {
        "input_merge_leased_at_least_0.95":
            bool(g["input_merge_share_leased"] >= 0.95),
        "village_known_or_recoverable_leased_at_least_0.95":
            bool(g["village_known_after_recovery_share_leased"] >= 0.95),
        "both_contracts_in_at_least_8_villages":
            bool(g["villages_with_both_leased_contracts"] >= 8),
    }
    g["gate_pass"] = bool(all(g["criteria"].values()))
    return g


# ---- outcome machinery (called only if the gate passes) ----

def tilt_weights(df, group_col, target_col="pay_acre"):
    """Exponential tilting within year-season strata: each contract
    group's weighted mean payment equals the stratum pooled mean."""
    w = np.ones(len(df))
    pay = df[target_col].to_numpy(float) / 1000.0
    strata = (df["sur_yr"].astype(str) + "|" + df["season_n"]).to_numpy()
    grp = df[group_col].to_numpy()
    diag = []
    for st in sorted(set(strata)):
        idx_st = np.where(strata == st)[0]
        target = pay[idx_st].mean()
        for gv in sorted(set(grp[idx_st])):
            idx = idx_st[grp[idx_st] == gv]
            x = pay[idx] - target
            if len(idx) < 3 or np.all(x == 0) or x.min() >= 0 or x.max() <= 0:
                lam = 0.0
                ok = bool(len(idx) >= 1 and abs(x.mean()) < 1e-12)
            else:
                lo, hi = -50.0, 50.0
                for _ in range(200):
                    lam = 0.5 * (lo + hi)
                    ww = np.exp(lam * x - np.max(lam * x))
                    m = np.average(x, weights=ww)
                    if m > 0:
                        hi = lam
                    else:
                        lo = lam
                ok = abs(np.average(x, weights=np.exp(lam * x))) < 1e-6
            ww = np.exp(lam * x)
            ww = ww / ww.mean()
            w[idx] = ww
            diag.append({"stratum": st, "group": str(gv), "n": int(len(idx)),
                         "lambda_per_1000rs": float(lam), "converged": bool(ok),
                         "ess": float(ww.sum() ** 2 / (ww ** 2).sum()),
                         "max_weight": float(ww.max())})
    return w, diag


def design(df, treat, shock, interaction=True, main=True, shock_main=True,
           fe_cols=("year_season",)):
    cols = [np.ones(len(df))]
    names = ["const"]
    t = df[treat].to_numpy(float)
    s = df[shock].to_numpy(float)
    if main:
        cols.append(t); names.append(treat)
    if shock_main:
        cols.append(s); names.append(shock)
    if interaction:
        cols.append(t * s); names.append(f"{treat}x{shock}")
    for fe in fe_cols:
        vals = df[fe].astype(str)
        for lev in sorted(vals.unique())[1:]:
            cols.append((vals == lev).to_numpy(float))
            names.append(f"{fe}={lev}")
    return np.column_stack(cols), names


def wls_cluster(X, y, w, clusters):
    sw = np.sqrt(w)
    Xw, yw = X * sw[:, None], y * sw
    XtX_inv = np.linalg.pinv(Xw.T @ Xw)
    beta = XtX_inv @ (Xw.T @ yw)
    resid = y - X @ beta
    meat = np.zeros((X.shape[1], X.shape[1]))
    uniq = pd.unique(clusters)
    for gv in uniq:
        idx = np.where(np.asarray(clusters) == gv)[0]
        score = X[idx].T @ (w[idx] * resid[idx])
        meat += np.outer(score, score)
    G, N, K = len(uniq), len(y), X.shape[1]
    corr = (G / max(G - 1, 1)) * ((N - 1) / max(N - K, 1))
    vcov = corr * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(np.maximum(np.diag(vcov), 0))
    ybar = np.average(y, weights=w)
    r2 = 1 - np.average(resid ** 2, weights=w) / np.average((y - ybar) ** 2,
                                                             weights=w)
    return beta, se, resid, float(r2), G


def fit_report(df, treat, shock, ycol="log_retained", interaction=True,
               main=True, shock_main=True, fe_cols=("year_season",),
               wild_bootstrap=False):
    X, names = design(df, treat, shock, interaction, main, shock_main, fe_cols)
    y = df[ycol].to_numpy(float)
    w = df["weight"].to_numpy(float)
    beta, se, resid, r2, G = wls_cluster(X, y, w, df["village"].to_numpy())
    out = {"n": int(len(df)), "clusters_villages": int(G),
           "weighted_r2": r2, "coefficients": {}}
    for i, nm in enumerate(names):
        if nm.startswith("year_season=") or nm.startswith("vys="):
            continue
        tstat = beta[i] / se[i] if se[i] > 0 else np.nan
        out["coefficients"][nm] = {
            "estimate": float(beta[i]), "cluster_se": float(se[i]),
            "t": float(tstat),
            "p_cluster_t_Gminus1": float(2 * stats.t.sf(abs(tstat), max(G - 1, 1))),
            "ci95_cluster": [float(beta[i] - stats.t.ppf(0.975, max(G - 1, 1)) * se[i]),
                             float(beta[i] + stats.t.ppf(0.975, max(G - 1, 1)) * se[i])],
        }
    if wild_bootstrap and interaction:
        j = names.index(f"{treat}x{shock}")
        Xr = np.delete(X, j, axis=1)
        br, _, rr, _, _ = wls_cluster(Xr, y, w, df["village"].to_numpy())
        fitted_r = Xr @ br
        villages = df["village"].to_numpy()
        uniq = pd.unique(villages)
        t_obs = beta[j] / se[j]
        count = 0
        B = 999
        for _ in range(B):
            signs = {v: RNG.choice([-1.0, 1.0]) for v in uniq}
            y_star = fitted_r + rr * np.array([signs[v] for v in villages])
            b_star, se_star, _, _, _ = wls_cluster(X, y_star, w, villages)
            if se_star[j] > 0 and abs(b_star[j] / se_star[j]) >= abs(t_obs):
                count += 1
        out["wild_cluster_bootstrap"] = {
            "reps": B, "p_two_sided": float((count + 1) / (B + 1)),
            "null_imposed": True, "weights": "Rademacher by village"}
    return out


def holm(pvals, alpha=0.01):
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj, running = {}, 0.0
    for i, (k, p) in enumerate(items):
        running = max(running, (m - i) * p)
        adj[k] = min(running, 1.0)
    return {k: {"p_raw": float(pvals[k]), "p_holm": float(adj[k]),
                "reject_at_family_alpha": bool(adj[k] <= alpha)}
            for k in pvals}


def outcomes(agg):
    a = agg.dropna(subset=["village"]).copy()
    # Leave-one-out village-year common shock from all contract types.
    pos = a[a["out_acre"] > 0].copy()
    pos["log_out"] = np.log(pos["out_acre"])
    grp = pos.groupby(["village", "sur_yr"])["log_out"]
    pos["shock_loo"] = ((grp.transform("sum") - pos["log_out"]) /
                        (grp.transform("size") - 1))
    a = a.merge(pos[["vdsid_hhid", "sur_yr", "plot_code_n", "season_n", "ow",
                     "shock_loo"]],
                on=["vdsid_hhid", "sur_yr", "plot_code_n", "season_n", "ow"],
                how="left")
    rain_vy = a.drop_duplicates(["village", "sur_yr"])["rain_mm"]
    a["rain_z"] = (a["rain_mm"] - rain_vy.mean()) / rain_vy.std()
    a["year_season"] = a["sur_yr"].astype(str) + "|" + a["season_n"]
    a["vys"] = a["village"] + "|" + a["year_season"]

    leased_all = a[a["ow"].isin(["LI", "SI"])].copy()
    flow = {"leased_units_village_known": int(len(leased_all))}
    elig = leased_all[(leased_all["out_acre"] > 0) & (leased_all["pay_acre"] > 0)
                      & leased_all["shock_loo"].notna()].copy()
    flow["positive_output_payment_shock"] = int(len(elig))
    flow["retained_nonpositive_excluded_by_contract"] = {
        k: int(v) for k, v in
        elig[elig["retained_acre"] <= 0]["ow"].value_counts().items()}
    elig = elig[elig["retained_acre"] > 0].copy()
    flow["primary_eligible_log_retained"] = int(len(elig))
    flow["primary_eligible_by_contract"] = {
        k: int(v) for k, v in elig["ow"].value_counts().items()}
    shock_centre = float(elig["shock_loo"].mean())
    elig["shock_c"] = elig["shock_loo"] - shock_centre
    elig["log_retained"] = np.log(elig["retained_acre"])
    elig["SI"] = (elig["ow"] == "SI").astype(float)

    # Village holdout split once, stratified by state.
    vill = (elig.drop_duplicates(["village", "state"])
            [["village", "state"]].sort_values(["state", "village"]))
    holdout_villages = []
    for state, sub in vill.groupby("state"):
        vs = sub["village"].tolist()
        perm = RNG.permutation(len(vs))
        k = len(vs) // 2
        holdout_villages += [vs[i] for i in perm[:k]]
    elig["split"] = np.where(elig["village"].isin(holdout_villages),
                             "holdout", "training")
    split_info = {
        "seed": SEED, "holdout_villages": sorted(holdout_villages),
        "training_villages": sorted(set(vill["village"]) - set(holdout_villages)),
        "villages_by_state": {k: sorted(v["village"].tolist())
                              for k, v in vill.groupby("state")},
        "units_by_split_contract": {
            f"{s}|{o}": int(n) for (s, o), n in
            elig.groupby(["split", "ow"]).size().items()},
        "shock_centre_loo_log_output": shock_centre,
        "rainfall_village_year_mean_mm": float(rain_vy.mean()),
        "rainfall_village_year_sd_mm": float(rain_vy.std()),
    }

    res = {"flow": flow, "split": split_info}
    fits = {}
    weight_diag = {}
    for split in ["training", "holdout"]:
        d = elig[elig["split"] == split].copy()
        w, diag = tilt_weights(d, "ow")
        d["weight"] = w
        weight_diag[split] = {
            "strata_groups": diag,
            "ess_by_contract": {
                o: float(d.loc[d["ow"] == o, "weight"].sum() ** 2 /
                         (d.loc[d["ow"] == o, "weight"] ** 2).sum())
                for o in ["LI", "SI"]},
            "n_by_contract": {o: int((d["ow"] == o).sum()) for o in ["LI", "SI"]},
            "mean_pay_raw_by_contract": {
                o: float(d.loc[d["ow"] == o, "pay_acre"].mean())
                for o in ["LI", "SI"]},
            "mean_pay_weighted_by_contract": {
                o: float(np.average(d.loc[d["ow"] == o, "pay_acre"],
                                    weights=d.loc[d["ow"] == o, "weight"]))
                for o in ["LI", "SI"]},
            "max_weight": float(d["weight"].max()),
            "nonconverged_strata_groups": int(
                sum(1 for x in diag if not x["converged"])),
        }
        fits[split] = fit_report(d, "SI", "shock_c",
                                 wild_bootstrap=(split == "holdout"))
        if split == "holdout":
            hold = d
    res["matched_mean_reweighting"] = weight_diag
    res["primary_training"] = fits["training"]
    res["primary_holdout"] = fits["holdout"]

    # Simpler competitors, holdout.
    res["competitor_main_effect_no_interaction_holdout"] = fit_report(
        hold, "SI", "shock_c", interaction=False)
    res["competitor_shock_alone_holdout"] = fit_report(
        hold, "SI", "shock_c", interaction=False, main=False)

    # Rainfall cross-check, holdout.
    res["rainfall_interaction_holdout"] = fit_report(hold, "SI", "rain_z")

    # Companion: residual variance within village-year, holdout.
    h = hold.copy()
    h["lr_dm"] = h["log_retained"] - h.groupby(["village", "sur_yr"])[
        "log_retained"].transform("mean")

    def wvar(sub):
        return float(np.average(sub["lr_dm"] ** 2, weights=sub["weight"]))
    var_si = wvar(h[h["ow"] == "SI"]); var_li = wvar(h[h["ow"] == "LI"])
    obs = np.log(var_si / var_li)
    labels = h["ow"].to_numpy().copy()
    cells = (h["village"] + "|" + h["sur_yr"].astype(str)).to_numpy()
    lr2 = (h["lr_dm"] ** 2).to_numpy(); wt = h["weight"].to_numpy()
    count = 0; B = 999
    for _ in range(B):
        lab = labels.copy()
        for cell in pd.unique(cells):
            idx = np.where(cells == cell)[0]
            lab[idx] = RNG.permutation(lab[idx])
        v_si = np.average(lr2[lab == "SI"], weights=wt[lab == "SI"])
        v_li = np.average(lr2[lab == "LI"], weights=wt[lab == "LI"])
        if abs(np.log(v_si / v_li)) >= abs(obs):
            count += 1
    res["companion_residual_variance_holdout"] = {
        "var_SI": var_si, "var_LI": var_li, "ratio_SI_over_LI": float(var_si / var_li),
        "log_ratio": float(obs),
        "permutation_p_two_sided_labels_within_village_year":
            float((count + 1) / (B + 1)), "permutations": B,
        "n_SI": int((h["ow"] == "SI").sum()), "n_LI": int((h["ow"] == "LI").sum()),
    }

    # Owned-plot control: within village-year payment covariation in
    # holdout villages, and owned-by-shock interaction vs fixed rent.
    own_all = a[a["village"].isin(holdout_villages) &
                (a["out_acre"] > 0) & (a["pay_acre"] > 0) &
                a["shock_loo"].notna()].copy()
    own_all["lp"] = np.log(own_all["pay_acre"])
    own_all["lo"] = np.log(own_all["out_acre"])
    corrs = {}
    for ow, sub in own_all.groupby("ow"):
        s = sub.copy()
        for c in ["lp", "lo"]:
            s[c + "_dm"] = s[c] - s.groupby(["village", "sur_yr"])[c].transform("mean")
        corrs[ow] = {"n": int(len(s)),
                     "within_village_year_log_corr": float(
                         s["lp_dm"].corr(s["lo_dm"]))}
    res["owned_control_payment_covariation_holdout"] = corrs

    owli = a[a["ow"].isin(["OW", "LI"]) & a["village"].isin(holdout_villages) &
             (a["out_acre"] > 0) & (a["pay_acre"] > 0) &
             (a["retained_acre"] > 0) & a["shock_loo"].notna()].copy()
    owli["shock_c"] = owli["shock_loo"] - shock_centre
    owli["log_retained"] = np.log(owli["retained_acre"])
    owli["OW"] = (owli["ow"] == "OW").astype(float)
    w_ow, _ = tilt_weights(owli, "ow")
    owli["weight"] = w_ow
    res["owned_arm_interaction_holdout"] = fit_report(owli, "OW", "shock_c")

    # Shuffled contract labels within village-year-season, holdout.
    X, names = design(hold, "SI", "shock_c")
    j = names.index("SIxshock_c")
    y = hold["log_retained"].to_numpy(float)
    wt = hold["weight"].to_numpy(float)
    si = hold["SI"].to_numpy(float)
    shock = hold["shock_c"].to_numpy(float)
    vys = hold["vys"].to_numpy()
    perm_betas = []
    for _ in range(999):
        lab = si.copy()
        for cell in pd.unique(vys):
            idx = np.where(vys == cell)[0]
            lab[idx] = RNG.permutation(lab[idx])
        Xp = X.copy(); Xp[:, names.index("SI")] = lab; Xp[:, j] = lab * shock
        b, _, _, _, _ = wls_cluster(Xp, y, wt, hold["village"].to_numpy())
        perm_betas.append(b[j])
    perm_betas = np.array(perm_betas)
    obs_beta = res["primary_holdout"]["coefficients"]["SIxshock_c"]["estimate"]
    res["shuffled_labels_control_holdout"] = {
        "permutations": 999,
        "perm_interaction_mean": float(perm_betas.mean()),
        "perm_interaction_sd": float(perm_betas.std()),
        "perm_interaction_p2.5_p97.5": [float(np.quantile(perm_betas, 0.025)),
                                        float(np.quantile(perm_betas, 0.975))],
        "share_abs_perm_ge_abs_observed": float(
            (np.abs(perm_betas) >= abs(obs_beta)).mean()),
        "observed_interaction": float(obs_beta),
    }

    # Secondary sensitivities (cannot rescue a failed primary).
    sec = {}
    d_season = hold[hold["rent_for_n"] == "Season"].copy()
    if d_season["ow"].nunique() == 2 and len(d_season) > 30:
        w_s, _ = tilt_weights(d_season, "ow")
        d_season["weight"] = w_s
        sec["season_rent_period_only_holdout"] = fit_report(
            d_season, "SI", "shock_c")
    d_net = hold.copy()
    d_net["net_retained_acre"] = (d_net["retained_acre"] -
                                  d_net["mat_val"] / d_net["plot_area"])
    d_net = d_net[d_net["net_retained_acre"] > 0].copy()
    d_net["log_net_retained"] = np.log(d_net["net_retained_acre"])
    sec["net_of_material_cost_holdout"] = fit_report(
        d_net, "SI", "shock_c", ycol="log_net_retained")
    sec["village_year_season_fe_holdout"] = fit_report(
        hold, "SI", "shock_c", fe_cols=("vys",))
    res["secondary_sensitivities"] = sec

    # Holm family at alpha 0.01. Primary p: wild cluster bootstrap
    # (few held-out village clusters); others as labelled.
    pvals = {
        "primary_SI_x_shock_holdout":
            res["primary_holdout"]["wild_cluster_bootstrap"]["p_two_sided"],
        "companion_residual_variance":
            res["companion_residual_variance_holdout"]
               ["permutation_p_two_sided_labels_within_village_year"],
        "rainfall_interaction":
            res["rainfall_interaction_holdout"]["coefficients"]
               ["SIxrain_z"]["p_cluster_t_Gminus1"],
        "owned_arm_interaction_control":
            res["owned_arm_interaction_holdout"]["coefficients"]
               ["OWxshock_c"]["p_cluster_t_Gminus1"],
    }
    res["holm_family_alpha_0.01"] = holm(pvals, 0.01)
    prim = res["primary_holdout"]["coefficients"]["SIxshock_c"]
    res["verdict"] = {
        "registered_direction": "interaction negative (share retained "
                                "income falls less in bad common shocks)",
        "primary_estimate": prim["estimate"],
        "primary_direction_matches": bool(prim["estimate"] < 0),
        "primary_holm_reject_0.01": bool(
            res["holm_family_alpha_0.01"]["primary_SI_x_shock_holdout"]
               ["reject_at_family_alpha"]),
    }
    res["verdict"]["claim_supported"] = bool(
        res["verdict"]["primary_direction_matches"] and
        res["verdict"]["primary_holm_reject_0.01"])
    return res


def main():
    agg = load_sat_cropping()
    agg, village_checks = load_village(agg)
    inputs, input_meta = load_inputs()
    agg = agg.merge(inputs, on=["vdsid_hhid", "sur_yr", "plot_code_n",
                                "season_n"], how="left")
    results = {
        "author": "Shehzad Ahmed, Dhaka, 15 December 2026",
        "family": "Family 2 payment contingency, SAT India only",
        "input_module": input_meta,
        "village_merge_checks": village_checks,
        "gate": gate(agg),
    }
    if results["gate"]["gate_pass"]:
        results["outcomes"] = outcomes(agg)
    else:
        results["outcomes"] = None
        results["outcome_note"] = "Gate failed; no outcome estimated."
    with open(HERE / "gate2_family2_results.json", "w") as fh:
        json.dump(results, fh, indent=2, default=str)
    print(json.dumps({
        "gate_pass": results["gate"]["gate_pass"],
        "criteria": results["gate"]["criteria"],
        "input_merge_leased": results["gate"]["input_merge_share_leased"],
        "village_known_leased":
            results["gate"]["village_known_after_recovery_share_leased"],
        "switching_both_LI_SI_household_plot":
            results["gate"]["switching"]["household_plot"]["both_LI_SI_ever"],
        "verdict": results.get("outcomes", {}).get("verdict")
        if results.get("outcomes") else None,
    }, indent=2))


if __name__ == "__main__":
    main()
