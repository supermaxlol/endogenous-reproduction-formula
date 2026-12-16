#!/usr/bin/env python3
"""Gate 1 Family 1 holdout — RECONSTRUCTION from the fixed specification in
REAL_MEASUREMENT_GATE1_EOIR.md / REAL_MEASUREMENT_NEXT_TESTS_PREREGISTRATION.md
Family A (the original gate1_holdout.py / GATE1_PLAN.md are not in either
GitHub repo). Every reconstruction choice is enumerated in this docstring and
in REAL_MEASUREMENT_GATE1_HOLDOUT_RECONSTRUCTION.md (formula repo), which was
committed with this script's SHA-256 BEFORE this script was run on outcomes.

Frozen specification (from the registrations):
  * Population: RMV proceedings completed 2015-2019.
    Adverse DEC_CODE in {X,E,Z,V}; favourable in {R,T,U} (Gate 1 doc verbatim).
  * Extremity: FIRST-stage penalised logistic (y=adverse) on court, year,
    custody, presence (in absentia), nationality, language, representation
    at completion; training-split mean residual per immigration judge (IJ_CODE),
    shrunk by adding 50 to the judge's training count, standardised across
    judges, leave-one-out for training rows.
  * Split: 50/50 proceeding split by fixed hash, seed 20261215.
  * Correction cohort: appeals filed 0-90 days after completion; respondent
    arm = adverse proceedings, government arm = favourable proceedings.
    Correction = BIA remand or sustain among DECIDED appeals; undecided
    share reported by completion year.
  * Simpler competitor: correction ~ custody + presence + representation.
  * Primary quantity: held-out mean log-loss improvement of
    simpler+extremity over simpler; judge-clustered SE; one-sided.
  * Holm across respondent + government arms at family alpha 0.01.
  * 200 shuffled judge-label permutations within court-year = empirical null.
  * Support requires (NEXT_TESTS): respondent Holm p < 0.01 AND improvement
    > 95th percentile of respondent shuffled null AND government-arm
    improvement not >= respondent improvement.
  * Remand is correction of process, not final relief; extremity is a
    labelled proxy (not capture).

Reconstruction choices (only where the surviving spec is silent):
  * DEC_CODE/ABSENTIA/CUSTODY per EOIR code key + archive lookup tables
    (tblLookupFiledBy: A=Alien, I=DHS, B=Both, ...; custody D/N/R).
  * Respondent appeals: strAppealCategory='IJ', strAppealType='Case Appeal'
    (case-insensitive), strFiledBy='A'. Government: strFiledBy='I'.
    'Both' joint filings excluded from both arms (documented a priori here).
  * Decided: datBIADecision present AND strBIADecision present.
    Correction: strBIADecision in {REM, SUS} exactly ('Background Check
    Remand' BCR coded 0 and counted/reported, per literal remand-or-sustain).
  * Multiple qualifying appeals per proceeding kept as appeal-level rows;
    the held-out split is inherited from the proceeding (no split leakage).
  * Representation at completion: exists representatives row for the case
    with STRATTYTYPE='ALIEN', STRATTYLEVEL='COURT', E_28_DATE present and
    <= COMP_DATE (Gate 1 doc definition; per-case minimum E_28 used).
  * Presence covariate: in_absentia = (ABSENTIA == 'Y'); model feature is
    this flag (sign is coding only).
  * Penalised logistic: sklearn LogisticRegression(C=1.0, L2, lbfgs,
    max_iter=1000) on one-hot categoricals (spec says 'penalised', strength
    unspecified; C=1.0 frozen here pre-outcome). make_logreg() falls back
    to the kwarg-free constructor on scikit-learn versions that removed
    penalty= (engineering fix after self-test run 49621444323, pre-outcome).
  * Extremity standardisation: mean/SD (ddof=1) across judges with >=1
    training proceeding; judges unseen in training get z=0 on holdout rows;
    empty IJ_CODE treated as its own pooled label (count reported).
  * Split hash: int(md5('20261215:<IDNPROCEEDING>')[:8], 16) % 2 (0=train).
  * Permutations: proceeding-level shuffle of IJ_CODE within (court, year)
    strata over train+holdout proceedings; first-stage residuals held fixed;
    extremity recomputed per permutation; both correction arms refit per
    permutation; seed 20261215+b. 95th percentile = numpy percentile (linear).
  * Judge-clustered SE: CR1 cluster sandwich on per-appeal log-loss
    differences, clusters = IJ_CODE.
Dataset: September archived-original bridge population (2026-10-01 archive),
NOT the October primary file (gate evidence only) — per hybrid decision
GATE1_DECISION.json (holdout_dataset = september_bridge_extract_unchanged,
rebuilt here member-for-member from that archive).
No row-level data are written out; aggregates only.
"""
import csv
import hashlib
import io
import json
import math
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import date

csv.field_size_limit(min(sys.maxsize, 2**31 - 1))

ADVERSE = {"X", "E", "Z", "V"}
FAVOURABLE = {"R", "T", "U"}
CUSTODY_CODE = {"D": 0, "N": 1, "R": 2, "": 3}
SEED = "20261215"


def clean(v):
    return "" if v is None else v.replace("\x00", "").strip()


def parse_iso(s):
    s = clean(s)
    if len(s) >= 10 and s[4] == "-" and s[7] == "-":
        iso = s[:10]
        try:
            y, m, d = int(iso[0:4]), int(iso[5:7]), int(iso[8:10])
            date(y, m, d)
            return iso
        except ValueError:
            return None
    for fmt in ("%m/%d/%Y", "%Y/%m/%d", "%m/%d/%y"):
        try:
            from datetime import datetime
            return datetime.strptime(s[:11], fmt).date().isoformat()
        except ValueError:
            continue
    return None


def open_text(zf, name):
    return io.TextIOWrapper(zf.open(name, "r"), encoding="utf-8",
                            errors="surrogateescape", newline="")


def colmap(header):
    return {h.upper().strip(): i for i, h in enumerate(header)}


def load_cohorts(zip_path):
    """Stdlib-only loading. Returns proceedings list-of-dicts (cohort only),
    representation dict, and appeal rows joined to cohort proceedings."""
    procs = []
    pid_to_idx = {}
    dup_pid = 0
    with zipfile.ZipFile(zip_path) as zf:
        by_base = {i.filename.rsplit("/", 1)[-1]: i.filename
                   for i in zf.infolist()}

        with open_text(zf, by_base["B_TblProceeding.csv"]) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r)
            ci = colmap(header)
            need = ["IDNPROCEEDING", "IDNCASE", "COMP_DATE", "CASE_TYPE",
                    "DEC_CODE", "IJ_CODE", "BASE_CITY_CODE", "CUSTODY",
                    "ABSENTIA", "NAT", "LANG"]
            for row in r:
                def g(c, row=row):
                    i = ci.get(c)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                if g("CASE_TYPE").upper() != "RMV":
                    continue
                comp = parse_iso(g("COMP_DATE"))
                if comp is None or not ("2015-01-01" <= comp <= "2019-12-31"):
                    continue
                dec = g("DEC_CODE").upper()
                if dec in ADVERSE:
                    y = 1
                elif dec in FAVOURABLE:
                    y = 0
                else:
                    continue
                pid = g("IDNPROCEEDING")
                if pid in pid_to_idx:
                    dup_pid += 1
                    continue
                split_train = (
                    int(hashlib.md5(f"{SEED}:{pid}".encode()).hexdigest()[:8], 16) % 2 == 0)
                pid_to_idx[pid] = len(procs)
                procs.append({
                    "pid": pid, "case": g("IDNCASE"), "comp": comp,
                    "year": int(comp[0:4]), "y": y, "dec": dec,
                    "judge": g("IJ_CODE"), "court": g("BASE_CITY_CODE"),
                    "custody": CUSTODY_CODE.get(g("CUSTODY").upper(), 3),
                    "absentia": 1 if g("ABSENTIA").upper() == "Y" else 0,
                    "nat": g("NAT").upper(), "lang": g("LANG").upper(),
                    "train": split_train,
                })

        case_set = {p["case"] for p in procs}
        min_e28 = {}
        with open_text(zf, by_base["tbl_RepsAssigned.csv"]) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r)
            ci = colmap(header)
            for row in r:
                def g(c, row=row):
                    i = ci.get(c)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                if g("STRATTYTYPE").upper() != "ALIEN":
                    continue
                if g("STRATTYLEVEL").upper() != "COURT":
                    continue
                case = g("IDNCASE")
                if case not in case_set:
                    continue
                e28 = parse_iso(g("E_28_DATE"))
                if e28 is None:
                    continue
                prev = min_e28.get(case)
                if prev is None or e28 < prev:
                    min_e28[case] = e28
        for p in procs:
            m = min_e28.get(p["case"])
            p["represented"] = 1 if (m is not None and m <= p["comp"]) else 0

        appeals = []  # dicts with proc_idx, arm, decided, correction, bcr, year
        with open_text(zf, by_base["tblAppeal.csv"]) as fh:
            r = csv.reader(fh, delimiter="\t", strict=False)
            header = next(r)
            ci = colmap(header)
            for row in r:
                def g(c, row=row):
                    i = ci.get(c)
                    return clean(row[i]) if i is not None and i < len(row) else ""
                if g("STRAPPEALCATEGORY").upper() != "IJ":
                    continue
                if " ".join(g("STRAPPEALTYPE").upper().split()) != "CASE APPEAL":
                    continue
                filed_by = g("STRFILEDBY").upper()
                if filed_by not in ("A", "I"):
                    continue
                idx = pid_to_idx.get(g("IDNPROCEEDING"))
                if idx is None:
                    continue
                proc = procs[idx]
                arm = "respondent" if filed_by == "A" else "government"
                if arm == "respondent" and proc["y"] != 1:
                    continue
                if arm == "government" and proc["y"] != 0:
                    continue
                filed = parse_iso(g("DATAPPEALFILED"))
                if filed is None:
                    continue
                delta = (date.fromisoformat(filed) - date.fromisoformat(proc["comp"])).days
                if not (0 <= delta <= 90):
                    continue
                code = g("STRBIADECISION").upper()
                decided = bool(g("DATBIADECISION")) and bool(code)
                appeals.append({
                    "proc_idx": idx, "arm": arm, "decided": decided,
                    "correction": 1 if code in ("REM", "SUS") else 0,
                    "bcr": 1 if code == "BCR" else 0,
                    "year": proc["year"], "dec_code": code,
                })
    info = {"n_dup_proceeding_ids_in_cohort_scan": dup_pid,
            "n_cases_with_alien_court_e28": len(min_e28)}
    return procs, appeals, info


def make_logreg():
    """Frozen choice: C=1.0, L2, lbfgs. Newer scikit-learn dropped the
    explicit penalty= kwarg (C finite implies L2 there); fall back."""
    from sklearn.linear_model import LogisticRegression
    try:
        return LogisticRegression(C=1.0, penalty="l2", solver="lbfgs",
                                  max_iter=1000)
    except TypeError:
        return LogisticRegression(C=1.0, solver="lbfgs", max_iter=1000)


def factorize(values):
    uniq = sorted(set(values))
    m = {v: i for i, v in enumerate(uniq)}
    return [m[v] for v in values], m


def analyze(procs, appeals, n_perm=200, seed_base=20261215):
    """Full pipeline on loaded cohorts. Returns results dict (aggregates)."""
    import numpy as np
    import sklearn
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import OneHotEncoder
    from scipy import sparse

    # --- arrays over proceedings ---
    judge_idx, judge_map = factorize([p["judge"] for p in procs])
    court_idx, _ = factorize([p["court"] for p in procs])
    nat_idx, _ = factorize([p["nat"] for p in procs])
    lang_idx, _ = factorize([p["lang"] for p in procs])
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

    # --- first-stage residualisation (train only) ---
    Xcat_all = np.column_stack([court_idx, year_arr, custody_arr,
                                nat_idx, lang_idx])
    enc = OneHotEncoder(sparse_output=True, handle_unknown="ignore")
    Xcat_tr = enc.fit_transform(Xcat_all[train_mask])
    X_tr = sparse.hstack([Xcat_tr, sparse.csr_matrix(
        np.column_stack([absentia_arr[train_mask],
                         represented_arr[train_mask]]))]).tocsr()
    stage1 = make_logreg()
    stage1.fit(X_tr, y_arr[train_mask])
    p_tr = stage1.predict_proba(X_tr)[:, 1]
    resid_tr_full = np.zeros(len(procs))
    resid_tr_full[train_mask] = y_arr[train_mask] - p_tr

    def extremity_from_labels(labels):
        """labels: judge idx per proceeding (combined array).
        Returns (z_by_label with 0 for unseen, z_per_proceeding_loo_for_train
        aligned to full array, mean_sd_of_e)."""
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
        # LOO z per training proceeding
        s_i = S[labels]
        n_i = nn[labels]
        e_loo = (s_i - resid_tr_full) / ((n_i - 1.0) + 50.0)
        z_loo = (e_loo - mu) / sd
        return z_by, z_loo, (mu, sd), int(seen.sum())

    z_by_label, z_loo_all, (mu_e, sd_e), n_judges_train = extremity_from_labels(judge_idx)
    extremity_proc = np.where(train_mask, z_loo_all, z_by_label[judge_idx])

    # --- appeals arrays per arm (decided only for models) ---
    def arm_arrays(arm):
        rows = [a for a in appeals if a["arm"] == arm]
        idx = np.array([a["proc_idx"] for a in rows], dtype=np.int64)
        decided = np.array([a["decided"] for a in rows], dtype=bool)
        # undecided share by year over all filed cohort rows
        und_by_year = {}
        for yr in range(2015, 2020):
            m = np.array([a["year"] == yr for a in rows])
            if m.sum():
                und_by_year[str(yr)] = {
                    "n_filed_cohort": int(m.sum()),
                    "n_undecided": int((~decided[m]).sum()),
                    "undecided_share": float((~decided[m]).mean())}
        drows = [a for a in rows if a["decided"]]
        didx = np.array([a["proc_idx"] for a in drows], dtype=np.int64)
        return {
            "rows": rows, "idx": didx,
            "y_corr": np.array([a["correction"] for a in drows], dtype=np.float64),
            "n_bcr_decided": int(sum(a["bcr"] for a in drows)),
            "train": train_mask[didx],
            "judge": judge_idx[didx],
            "und_by_year": und_by_year,
            "n_filed": len(rows), "n_decided": len(drows),
        }

    def simple_features(idxs):
        return np.column_stack([
            custody_arr[idxs].astype(np.float64),
            absentia_arr[idxs], represented_arr[idxs]])

    def fit_eval(arm_data, ext_all):
        """ext_all: extremity per proceeding (combined array).
        Returns improvement, se, z, p_one_sided, n_holdout."""
        idx, ycorr, tr = arm_data["idx"], arm_data["y_corr"], arm_data["train"]
        if tr.sum() == 0 or (~tr).sum() == 0 or len(set(ycorr[tr])) < 2:
            return None
        enc_c = OneHotEncoder(sparse_output=True, handle_unknown="ignore")
        Xtr_s = enc_c.fit_transform(custody_arr[idx[tr]].reshape(-1, 1))
        Xtr_s = sparse.hstack([Xtr_s, sparse.csr_matrix(
            np.column_stack([absentia_arr[idx[tr]],
                             represented_arr[idx[tr]]]))]).tocsr()
        Xho_s = enc_c.transform(custody_arr[idx[~tr]].reshape(-1, 1))
        Xho_s = sparse.hstack([Xho_s, sparse.csr_matrix(
            np.column_stack([absentia_arr[idx[~tr]],
                             represented_arr[idx[~tr]]]))]).tocsr()
        m_s = make_logreg().fit(Xtr_s, ycorr[tr])
        p_s = np.clip(m_s.predict_proba(Xho_s)[:, 1], 1e-15, 1 - 1e-15)
        Xtr_f = sparse.hstack([Xtr_s, sparse.csr_matrix(
            ext_all[idx[tr]].reshape(-1, 1))]).tocsr()
        Xho_f = sparse.hstack([Xho_s, sparse.csr_matrix(
            ext_all[idx[~tr]].reshape(-1, 1))]).tocsr()
        m_f = make_logreg().fit(Xtr_f, ycorr[tr])
        p_f = np.clip(m_f.predict_proba(Xho_f)[:, 1], 1e-15, 1 - 1e-15)
        yho = ycorr[~tr]
        ll_s = -(yho * np.log(p_s) + (1 - yho) * np.log(1 - p_s))
        ll_f = -(yho * np.log(p_f) + (1 - yho) * np.log(1 - p_f))
        d = ll_s - ll_f
        imp = float(d.mean())
        # CR1 judge-clustered SE
        cl = arm_data["judge"][~tr]
        sums = np.bincount(cl, weights=d - imp, minlength=J)
        G = int((np.bincount(cl, minlength=J) > 0).sum())
        N = len(d)
        var = (G / (G - 1.0)) * float((sums ** 2).sum()) / (N ** 2) if G > 1 else float("nan")
        se = math.sqrt(var) if var == var else float("nan")
        z = imp / se if se and se > 0 else float("nan")
        p1 = 0.5 * math.erfc(z / math.sqrt(2.0)) if z == z else float("nan")
        return {"improvement": imp, "se": float(se), "z": float(z),
                "p_one_sided": float(p1), "n_holdout": int(N),
                "mean_logloss_simpler": float(ll_s.mean()),
                "mean_logloss_fuller": float(ll_f.mean()),
                "n_judge_clusters_holdout": G}

    arms = {a: arm_arrays(a) for a in ("respondent", "government")}
    results = {}
    for a, ad in arms.items():
        r = fit_eval(ad, extremity_proc)
        results[a] = {"n_filed_cohort": ad["n_filed"],
                      "n_decided": ad["n_decided"],
                      "n_bcr_decided": ad["n_bcr_decided"],
                      "undecided_by_year": ad["und_by_year"],
                      "primary": r}

    # --- permutations: shuffle IJ_CODE within (court, year), residuals fixed ---
    strata = defaultdict(list)
    key_arr = court_idx * 100 + (year_arr - 2010)
    for i, k in enumerate(key_arr):
        strata[int(k)].append(i)
    strata_idx = [np.asarray(v, dtype=np.int64) for v in strata.values()]
    rng_master = np.random.default_rng(seed_base)
    perm_imp = {"respondent": [], "government": []}
    for b in range(n_perm):
        perm_labels = judge_idx.copy()
        for idxs in strata_idx:
            if len(idxs) > 1:
                perm_labels[idxs] = rng_master.permutation(judge_idx[idxs])
        zb, zloo, _, _ = extremity_from_labels(perm_labels)
        ext_perm = np.where(train_mask, zloo, zb[perm_labels])
        for a in ("respondent", "government"):
            r = fit_eval(arms[a], ext_perm)
            if r is not None:
                perm_imp[a].append(r["improvement"])
    for a in ("respondent", "government"):
        arr = np.array(perm_imp[a], dtype=np.float64)
        results[a]["permutation"] = {
            "n": int(len(arr)),
            "p95": float(np.percentile(arr, 95)) if len(arr) else None,
            "median": float(np.median(arr)) if len(arr) else None,
            "max": float(arr.max()) if len(arr) else None}

    # --- Holm across the two arms ---
    ps = []
    for a in ("respondent", "government"):
        r = results[a]["primary"]
        ps.append((a, r["p_one_sided"] if r else float("nan")))
    ps_sorted = sorted(ps, key=lambda t: t[1])
    adj = {}
    running = 0.0
    m = len(ps)
    for rank, (a, p) in enumerate(ps_sorted):
        v = min(1.0, (m - rank) * p) if p == p else float("nan")
        running = max(running, v)
        adj[a] = float(min(1.0, running))
    for a in ("respondent", "government"):
        if results[a]["primary"] is not None:
            results[a]["primary"]["p_holm"] = adj[a]

    r = results["respondent"]["primary"]
    g = results["government"]["primary"]
    p95 = results["respondent"]["permutation"]["p95"]
    support = bool(r and g and r["p_holm"] < 0.01 and p95 is not None
                   and r["improvement"] > p95
                   and g["improvement"] < r["improvement"])
    falsified = bool(not support)  # per NEXT_TESTS: any failed term falsifies in domain
    out = {
        "cohort_proceedings": int(len(procs)),
        "n_train_proceedings": int(train_mask.sum()),
        "n_holdout_proceedings": int((~train_mask).sum()),
        "n_missing_judge_label": int((np.array([p["judge"] == "" for p in procs])).sum()),
        "n_judges_train": int(n_judges_train),
        "extremity_shrunk_mean": mu_e, "extremity_shrunk_sd": sd_e,
        "libraries": {"numpy": np.__version__, "sklearn": sklearn.__version__},
        "arms": results,
        "support": support,
        "falsified_in_domain": falsified,
        "note": ("Bridge quantities 0/6 extremities etc are not outcomes; "
                 "extremity is a labelled proxy, remand is correction of process."),
    }
    return out


def self_test(out_path):
    """Synthetic arrays through the full pipeline (small n_perm)."""
    import random
    rng = random.Random(7)
    procs, appeals = [], []
    courts = ["ATL", "BAL", "CHI"]
    for i in range(600):
        judge = f"J{rng.randrange(12)}"
        y = 1 if rng.random() < 0.4 + (int(judge[1:]) % 3 == 0) * 0.3 else 0
        procs.append({"pid": str(100000 + i), "case": str(i),
                      "comp": f"201{rng.randrange(5)}-0{rng.randrange(1,9)}-15",
                      "year": 2015 + (i % 5), "y": y, "dec": "X" if y else "R",
                      "judge": judge, "court": rng.choice(courts),
                      "custody": rng.choice([0, 1, 2]),
                      "absentia": rng.randrange(2),
                      "nat": rng.choice(["MX", "HT", "GT"]),
                      "lang": rng.choice(["ES", "EN", "HT"]),
                      "train": (i % 2 == 0),
                      "represented": rng.randrange(2)})
    pid_idx = {p["pid"]: j for j, p in enumerate(procs)}
    for j, p in enumerate(procs):
        if rng.random() < 0.35:
            appeals.append({"proc_idx": j,
                            "arm": "respondent" if p["y"] == 1 else "government",
                            "decided": True,
                            "correction": 1 if rng.random() < 0.3 else 0,
                            "bcr": 0, "year": p["year"], "dec_code": "REM"})
    res = analyze(procs, appeals, n_perm=10)
    assert res["cohort_proceedings"] == 600
    assert res["arms"]["respondent"]["primary"] is not None
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"self_test": "PASS", "respondent_primary":
                   res["arms"]["respondent"]["primary"]}, fh, indent=2)
    print("SELF-TEST PASS")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1])
        return
    zip_path, out_path = args[0], args[1]
    n_perm = int(args[2]) if len(args) > 2 else 200
    procs, appeals, info = load_cohorts(zip_path)
    res = analyze(procs, appeals, n_perm=n_perm)
    res["load_info"] = info
    res["n_perm"] = n_perm
    res["script_sha256"] = hashlib.sha256(
        open(__file__, "rb").read()).hexdigest()
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False, default=str)
    print(json.dumps(res, indent=2, default=str)[:12000])
    print("WROTE", out_path)


if __name__ == "__main__":
    main()
