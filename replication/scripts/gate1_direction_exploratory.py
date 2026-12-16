#!/usr/bin/env python3
"""Gate 1 direction Tier-A EXPLORATORY analysis (labelled, non-confirmatory).

Registration: formula repo REAL_MEASUREMENT_GATE1_DIRECTION_EXPLORATORY.md
(committed with this script's SHA-256 BEFORE this run). Purpose:
size the correction-DIRECTION effect for a future multi-cohort
confirmatory registration. This is exploratory: occurrence outcomes
on this population were already published (successor run), design
choices were made knowing those aggregates, and NO confirmatory
verdict (no Holm/support rule) is computed or claimed.

Frozen exploratory protocol:
  * Loader/extremity: successor module `gate1_successor_holdout`
    imported unchanged for load_cohorts/factorize/make_logreg; the
    stage-1 residualisation + judge-extremity construction below is
    copied verbatim from its analyze() (successor train mask, seed
    20261215) so the feature is byte-identical in definition.
  * Population: successor C-primary appeals (within3) with
    correction==1 (codes {REM,SUS,BCR}), per arm (respondent A on
    adverse; government I on favourable), 2020-22 completions.
  * Outcome (direction): 1 if dec_code in {REM,BCR} (remand-type;
    BCR is a remand subtype per successor D1), 0 if SUS.
  * Split: NEW proceeding hash md5('20261219:<pid>')[:8] % 2
    (0=train), independent of the successor split.
  * Models: simple (custody one-hot + absentia + represented) vs
    simple+extremity, successor make_logreg (C=1.0 L2 lbfgs).
  * Metrics: test logloss improvement (simple-fuller) with
    judge-clustered CR1 SE (descriptive z only), AUC simple/fuller,
    direction base rates, by-completion-year improvements.
No permutations, no IPW, no verdict field by design.

Usage: gate1_direction_exploratory.py <nov.zip> <out.json>
       gate1_direction_exploratory.py --self-test <out.json>
"""
import hashlib
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate1_successor_holdout as succ

NEW_SEED = "20261219"
REMAND_CODES = {"REM", "BCR"}


def auc_rank(scores, labels):
    pairs = sorted(zip(scores, labels))
    n_pos = sum(labels); n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        return None
    ranks = [0.0] * len(pairs)
    i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg = (i + 1 + j + 1) / 2.0
        for k in range(i, j + 1):
            ranks[k] = avg
        i = j + 1
    rank_sum_pos = sum(r for r, (_s, y) in zip(ranks, pairs) if y == 1)
    return (rank_sum_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def analyse_exploratory(procs, appeals):
    import numpy as np
    from sklearn.preprocessing import OneHotEncoder
    from scipy import sparse

    judge_idx, judge_map = succ.factorize([p["judge"] for p in procs])
    court_idx, _ = succ.factorize([p["court"] for p in procs])
    nat_idx, _ = succ.factorize([p["nat"] for p in procs])
    lang_idx, _ = succ.factorize([p["lang"] for p in procs])
    judge_idx = np.asarray(judge_idx, dtype=np.int64)
    court_idx = np.asarray(court_idx, dtype=np.int64)
    year_arr = np.array([p["year"] for p in procs], dtype=np.int64)
    custody_arr = np.array([p["custody"] for p in procs], dtype=np.int64)
    absentia_arr = np.array([p["absentia"] for p in procs], dtype=np.float64)
    represented_arr = np.array([p["represented"] for p in procs], dtype=np.float64)
    y_arr = np.array([p["y"] for p in procs], dtype=np.float64)
    train_mask = np.array([p["train"] for p in procs], dtype=bool)
    nat_idx = np.asarray(nat_idx, dtype=np.int64)
    lang_idx = np.asarray(lang_idx, dtype=np.int64)
    J = int(judge_idx.max()) + 1 if len(judge_idx) else 0

    # --- stage-1 residualisation + extremity: verbatim successor block ---
    Xcat_all = np.column_stack([court_idx, year_arr, custody_arr,
                                nat_idx, lang_idx])
    enc = OneHotEncoder(sparse_output=True, handle_unknown="ignore")
    Xcat_tr = enc.fit_transform(Xcat_all[train_mask])
    X_tr = sparse.hstack([Xcat_tr, sparse.csr_matrix(
        np.column_stack([absentia_arr[train_mask],
                         represented_arr[train_mask]]))]).tocsr()
    stage1 = succ.make_logreg()
    stage1.fit(X_tr, y_arr[train_mask])
    p_tr = stage1.predict_proba(X_tr)[:, 1]
    resid_tr_full = np.zeros(len(procs))
    resid_tr_full[train_mask] = y_arr[train_mask] - p_tr

    def extremity_from_labels(labels):
        lt = labels[train_mask]
        S = np.bincount(lt, weights=resid_tr_full[train_mask], minlength=J)
        nn = np.bincount(lt, minlength=J).astype(np.float64)
        e = np.where(nn > 0, S / (nn + 50.0), np.nan)
        seen = nn > 0
        mu = float(np.nanmean(e[seen]))
        sd = float(np.nanstd(e[seen], ddof=1)) if seen.sum() > 1 else 1.0
        if sd == 0:
            sd = 1.0
        z_by = np.where(seen, (e - mu) / sd, 0.0)
        s_i = S[labels]
        n_i = nn[labels]
        e_loo = (s_i - resid_tr_full) / ((n_i - 1.0) + 50.0)
        z_loo = (e_loo - mu) / sd
        return z_by, z_loo, (mu, sd), int(seen.sum())

    z_by_label, z_loo_all, (mu_e, sd_e), n_judges_train = extremity_from_labels(judge_idx)
    extremity_proc = np.where(train_mask, z_loo_all, z_by_label[judge_idx])

    # --- NEW direction split (independent hash, exploratory) ---
    new_train = np.array([
        int(hashlib.md5(f"{NEW_SEED}:{p['pid']}".encode()).hexdigest()[:8], 16) % 2 == 0
        for p in procs], dtype=bool)

    def fit_eval_dir(arm):
        rows = [a for a in appeals
                if a["arm"] == arm and a["within3"] and a["correction"] == 1]
        idx = np.array([a["proc_idx"] for a in rows], dtype=np.int64)
        ydir = np.array([1 if a["dec_code"] in REMAND_CODES else 0 for a in rows],
                        dtype=np.float64)
        tr = new_train[idx]
        out = {"n_corrected_within3": int(len(rows)),
               "n_train": int(tr.sum()), "n_test": int((~tr).sum()),
               "base_rate_train": float(ydir[tr].mean()) if tr.sum() else None,
               "base_rate_test": float(ydir[~tr].mean()) if (~tr).sum() else None,
               "n_remandtype": int(ydir.sum()),
               "n_sustain": int(len(ydir) - ydir.sum())}
        if tr.sum() == 0 or (~tr).sum() == 0 or len(set(ydir[tr].tolist())) < 2:
            out["fit"] = None
            return out
        enc_c = OneHotEncoder(sparse_output=True, handle_unknown="ignore")
        Xtr_s = enc_c.fit_transform(custody_arr[idx[tr]].reshape(-1, 1))
        Xtr_s = sparse.hstack([Xtr_s, sparse.csr_matrix(
            np.column_stack([absentia_arr[idx[tr]],
                             represented_arr[idx[tr]]]))]).tocsr()
        Xho_s = enc_c.transform(custody_arr[idx[~tr]].reshape(-1, 1))
        Xho_s = sparse.hstack([Xho_s, sparse.csr_matrix(
            np.column_stack([absentia_arr[idx[~tr]],
                             represented_arr[idx[~tr]]]))]).tocsr()
        m_s = succ.make_logreg().fit(Xtr_s, ydir[tr])
        p_s = np.clip(m_s.predict_proba(Xho_s)[:, 1], 1e-15, 1 - 1e-15)
        Xtr_f = sparse.hstack([Xtr_s, sparse.csr_matrix(
            extremity_proc[idx[tr]].reshape(-1, 1))]).tocsr()
        Xho_f = sparse.hstack([Xho_s, sparse.csr_matrix(
            extremity_proc[idx[~tr]].reshape(-1, 1))]).tocsr()
        m_f = succ.make_logreg().fit(Xtr_f, ydir[tr])
        p_f = np.clip(m_f.predict_proba(Xho_f)[:, 1], 1e-15, 1 - 1e-15)
        yho = ydir[~tr]
        ll_s = -(yho * np.log(p_s) + (1 - yho) * np.log(1 - p_s))
        ll_f = -(yho * np.log(p_f) + (1 - yho) * np.log(1 - p_f))
        d = ll_s - ll_f
        imp = float(d.mean())
        wd = d - imp
        cl = judge_idx[idx[~tr]]
        sums = np.bincount(cl, weights=wd, minlength=J)
        G = int((np.bincount(cl, minlength=J) > 0).sum())
        var = (G / (G - 1.0)) * float((sums ** 2).sum()) / (len(d) ** 2) if G > 1 else float("nan")
        se = math.sqrt(var) if var == var else float("nan")
        by_year = {}
        yrs_ho = year_arr[idx[~tr]]
        for yr in sorted(set(yrs_ho.tolist())):
            m_ = yrs_ho == yr
            by_year[str(int(yr))] = {"n_holdout": int(m_.sum()),
                                     "mean_diff": float(d[m_].mean())}
        out["fit"] = {
            "improvement_logloss": imp, "se_clustered": float(se),
            "z_descriptive_only": float(imp / se) if se and se > 0 else None,
            "mean_logloss_simpler": float(ll_s.mean()),
            "mean_logloss_fuller": float(ll_f.mean()),
            "auc_simpler": auc_rank(p_s.tolist(), yho.astype(int).tolist()),
            "auc_fuller": auc_rank(p_f.tolist(), yho.astype(int).tolist()),
            "n_judge_clusters_holdout": G,
            "improvement_by_completion_year": by_year,
        }
        return out

    return {
        "exploratory": True,
        "note": "Tier-A exploratory direction sizing only; no confirmatory verdict computed.",
        "n_judges_train_extremity": n_judges_train,
        "extremity_shrunk_mean": mu_e, "extremity_shrunk_sd": sd_e,
        "arms": {a: fit_eval_dir(a) for a in ("respondent", "government")},
    }


def self_test(out_path):
    import random
    rng = random.Random(11)
    procs, appeals = [], []
    courts = ["ATL", "BAL", "CHI"]
    for i in range(600):
        judge = f"J{rng.randrange(12)}"
        y = 1 if rng.random() < 0.4 + (int(judge[1:]) % 3 == 0) * 0.3 else 0
        procs.append({"pid": str(200000 + i), "case": str(i),
                      "comp": f"202{1 + i % 2}-0{1 + i % 8}-15",
                      "year": 2021 + (i % 2), "y": y, "dec": "X" if y else "R",
                      "judge": judge, "court": rng.choice(courts),
                      "custody": rng.choice([0, 1, 2]),
                      "absentia": rng.randrange(2),
                      "nat": rng.choice(["MX", "HT", "GT"]),
                      "lang": rng.choice(["ES", "EN", "HT"]),
                      "train": (i % 2 == 0),
                      "represented": rng.randrange(2)})
    for j, p in enumerate(procs):
        if rng.random() < 0.5:
            strong = int(p["judge"][1:]) % 3 == 0
            code = "REM" if rng.random() < (0.85 if strong else 0.25) else "SUS"
            appeals.append({"proc_idx": j,
                            "arm": "respondent" if p["y"] == 1 else "government",
                            "decided": True, "decided_snapshot": True,
                            "within3": True, "filed": "2021-06-01",
                            "dec_date": "2022-06-01",
                            "correction": 1, "bcr": 0,
                            "year": p["year"], "dec_code": code})
    res = analyse_exploratory(procs, appeals)
    r = res["arms"]["respondent"]
    assert r["fit"] is not None and r["n_corrected_within3"] > 0, r
    assert math.isfinite(r["fit"]["improvement_logloss"])
    a = auc_rank([0.1, 0.4, 0.35, 0.8], [0, 0, 1, 1])
    assert abs(a - 0.75) < 1e-12, a
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"self_test": "PASS",
                   "respondent_fit": r["fit"]}, fh, indent=2)
    print("SELF-TEST PASS", r["fit"]["improvement_logloss"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    procs, appeals, info = succ.load_cohorts(args[0])
    res = analyse_exploratory(procs, appeals)
    res["load_info"] = info
    res["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
    res["successor_script_sha256"] = hashlib.sha256(
        open(succ.__file__, "rb").read()).hexdigest()
    with open(args[1], "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False, default=str)
    print(json.dumps(res, indent=2, default=str)[:12000])
    print("WROTE", args[1])


if __name__ == "__main__":
    main()
