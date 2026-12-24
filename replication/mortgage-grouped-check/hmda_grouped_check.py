#!/usr/bin/env python3
"""Error ranges by whole lender and county for the three mortgage tests.

Plan: PLAN.md in this folder (fixed before this
script was run on any real file).

The three original scripts are not edited. Each is read from disk, its
SHA-256 is checked, and its own code is executed up to the line where its
row-by-row bootstrap begins. That gives the original predictions, outcomes
and strata. Only the resampling that follows is new.

Usage:
  hmda_grouped_check.py run  REPO DATA_DIR OUT.json
  hmda_grouped_check.py self-test REPO WORK_DIR OUT.json
"""
import hashlib
import json
import math
import sys
import types
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, t as student_t

N_BOOT = 5000
SEED = 20261225
ALPHA = 0.01
FLOOR_CROSS, FLOOR_GLOBAL = 0.02, 0.01
TERMS = ("crossover", "global_auc", "local_auc", "calibration")

TESTS = {
    "102": {
        "script": "replication/studies-001-106/run102/analyze_102.py",
        "sha": "937efcf4647f5928822465daaf8ee2cd4a4cc118944c2a7d4e2cbe89d7cbad62",
        "func": "main",
        "stop": "    # Bootstrap AUC differences within primary strata.",
        "files": {
            "hmda_vt_wy_2022.csv": "2ad7a03696c5a7fc98cc15a854f165360b051727cf529f811758dbed8578d24e",
            "hmda_vt_wy_2023.csv": "62fffbfb3ca879e8c6aa5962df5d756b82a894364f8a845ea18452f8cc3b1073"},
        "terms": ("crossover", "global_auc", "local_auc"),
        "shuffle_p": 0.0196078431372549,
        "recorded": {"n_test": 26227, "denials_test": 5551,
                     "global": (5572, 880, 0.6814477495543672, 0.6989820681236921),
                     "local": (7070, 1666, 0.7977342491400705, 0.7826687114520123)},
        "row_se": {"crossover": 0.0102788675784625, "global_auc": 0.009805446457683942,
                   "local_auc": 0.0034604759478734427},
        "passed_before": ("crossover", "local_auc"),
        "tol": 1e-4},
    "104": {
        "script": "replication/studies-001-106/run104/analyze_104.py",
        "sha": "cfd8812f6f0be64281cb61d128e49f4c94aec7249da6ddef52c53ef4fa5a787d",
        "func": "main",
        "stop": "    # Bootstrap within primary strata: AUC differences in both strata",
        "files": {
            "hmda_me_mt_2023.csv": "653326b032aba9df5060f73275b56caacf8402b8444dc653a248fe79f8d747ae",
            "hmda_me_mt_2024.csv": "cba22a8b1117700fc5317c4bd43f2537cee8dad3f05f2dd402b563a52996b4a8"},
        "terms": TERMS,
        "shuffle_p": 0.000999000999000999,
        "recorded": {"n_test": 65206, "denials_test": 14056,
                     "global": (16621, 2363, 0.6887970534186301, 0.7244713928262471),
                     "local": (16302, 4304, 0.7893009371605305, 0.7721760260074325)},
        "row_se": {"crossover": 0.0054806099072235055, "global_auc": 0.00511312437444787,
                   "local_auc": 0.0020875120754043647, "calibration": 0.0019784590997571462},
        "passed_before": TERMS,
        "tol": 1e-6},
    "F8": {
        "script": "replication/scripts/hmda104_replication.py",
        "sha": "eaa89647aabaed8d752256b0984a22b1ca9e35f5a55bedd67262526ccd10e6dc",
        "func": "analyse",
        "stop": "    # bootstrap within primary strata (predictions fixed)",
        "files": {
            "hmda_nh_id_2024.csv": "044fdcd98e148c1abc166befee8185380b94219f91cb6d502ece71eb000fb1fa",
            "hmda_nh_id_2025.csv": "358a49f47d8dbea54f6ac105af3ab6f1a0fe560ceceeb39bda0dde905392c874"},
        "terms": TERMS,
        "shuffle_p": 0.0001999600079984003,
        "recorded": {"n_test": 114712, "denials_test": None,
                     "global": (27563, 3894, 0.6781605854393618, 0.6863338882168847),
                     "local": (28821, 6728, 0.7715278950246696, 0.7668182309051031)},
        "row_se": {"crossover": 0.0038625068236018694, "global_auc": 0.003635500715487766,
                   "local_auc": 0.0013776378928409081, "calibration": 0.0013833923278398093},
        "passed_before": ("crossover", "local_auc"),
        "tol": 1e-6},
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def original_fit(repo, key, paths):
    """Run the original script up to its bootstrap; return what is needed."""
    spec = TESTS[key]
    path = Path(repo) / spec["script"]
    if sha256(path) != spec["sha"]:
        raise SystemExit(f"{key}: original script does not match its hash")
    text = path.read_text()
    if text.count(spec["stop"]) != 1:
        raise SystemExit(f"{key}: stop line not found exactly once")
    head = text[:text.index(spec["stop"])]
    mod = types.ModuleType(f"original_{key}")
    mod.__file__ = str(path)
    exec(compile(head + "    return locals()\n", str(path), "exec"), mod.__dict__)
    if spec["func"] == "main":
        keep = sys.argv
        sys.argv = [str(path)] + [str(p) for p in paths]
        try:
            v = mod.main()
        finally:
            sys.argv = keep
        return {"y": v["yte"], "flat": v["p_f"], "nested": v["p_n"],
                "stratum": v["stratum"].astype(str),
                "lender": v["test"]["lei"].to_numpy(str),
                "county": v["test"]["county"].to_numpy(str)}
    v = mod.analyse(*[str(p) for p in paths])
    return {"y": v["y_te"], "flat": v["p_flat"], "nested": v["p_nest"],
            "stratum": v["strata_te"].astype(str),
            "lender": v["test"]["lei"].astype(str),
            "county": v["test"]["county"].astype(str)}


class WeightedAUC:
    """AUC with a whole-number weight per row; ties count one half."""

    def __init__(self, score, y):
        self.order = np.argsort(score, kind="mergesort")
        s = score[self.order]
        self.start = np.flatnonzero(np.r_[True, s[1:] != s[:-1]])
        self.y = y[self.order]

    def __call__(self, w):
        w = w[self.order]
        pos = np.add.reduceat(w * self.y, self.start)
        neg = np.add.reduceat(w * (1.0 - self.y), self.start)
        p, n = pos.sum(), neg.sum()
        if p == 0 or n == 0:
            return float("nan")
        below = np.cumsum(neg) - neg
        return float((pos * (below + 0.5 * neg)).sum() / (p * n))


class Problem:
    def __init__(self, d):
        self.rows = {s: np.flatnonzero(d["stratum"] == s) for s in ("global", "local")}
        y = np.asarray(d["y"], float)
        self.auc = {}
        for s, ix in self.rows.items():
            self.auc[s] = (WeightedAUC(d["flat"][ix], y[ix]),
                           WeightedAUC(d["nested"][ix], y[ix]))
        ix = self.rows["global"]

        def loss(p):
            p = np.clip(p[ix], 1e-15, 1 - 1e-15)
            return -(y[ix] * np.log(p) + (1 - y[ix]) * np.log(1 - p))
        self.gain = loss(d["flat"]) - loss(d["nested"])

    def stats(self, w):
        g, l = self.rows["global"], self.rows["local"]
        wg, wl = w[g], w[l]
        dg = self.auc["global"][1](wg) - self.auc["global"][0](wg)
        dl = self.auc["local"][1](wl) - self.auc["local"][0](wl)
        cal = float((wg * self.gain).sum() / wg.sum()) if wg.sum() else float("nan")
        return np.array([dg - dl, dg, -dl, cal])


def cluster_draws(prob, codes, n_boot, rng):
    k = int(codes.max()) + 1
    out = np.empty((n_boot, 4))
    for b in range(n_boot):
        mult = np.bincount(rng.integers(0, k, size=k), minlength=k).astype(float)
        out[b] = prob.stats(mult[codes])
    ok = np.isfinite(out).all(axis=1)
    return out[ok], int((~ok).sum())


def holm(p):
    p = np.asarray(p, float)
    order, adj, run = np.argsort(p), np.empty(len(p)), 0.0
    for i, j in enumerate(order):
        run = max(run, (len(p) - i) * p[j])
        adj[j] = min(1.0, run)
    return adj


def group_facts(codes, rows):
    n = np.bincount(codes[rows])
    n = n[n > 0]
    return {"groups": int(len(n)), "largest_share": float(n.max() / n.sum()),
            "effective_groups": float(n.sum() ** 2 / (n.astype(float) ** 2).sum())}


def grouped(d, spec, n_boot=N_BOOT, seed=SEED):
    prob = Problem(d)
    n = len(d["y"])
    est = prob.stats(np.ones(n))
    lender = np.unique(d["lender"], return_inverse=True)[1].ravel()
    county = np.unique(d["county"], return_inverse=True)[1].ravel()
    cell = np.unique(lender.astype(np.int64) * (county.max() + 1) + county,
                     return_inverse=True)[1].ravel()
    codes = {"lender": lender, "county": county, "lender_by_county": cell}
    draws, dropped = {}, {}
    for i, (name, c) in enumerate(codes.items()):
        draws[name], dropped[name] = cluster_draws(
            prob, c, n_boot, np.random.default_rng([seed, i]))
    var = {k: v.var(axis=0, ddof=1) for k, v in draws.items()}
    two_way = var["lender"] + var["county"] - var["lender_by_county"]
    row = np.array([spec["row_se"].get(t, 0.0) for t in TERMS])
    # Never narrower than either single grouping or the recorded row error.
    se = np.sqrt(np.maximum.reduce([two_way, var["lender"], var["county"], row ** 2]))
    used = np.concatenate([prob.rows["global"], prob.rows["local"]])
    df = min(len(np.unique(lender[used])), len(np.unique(county[used]))) - 1
    crit = student_t.ppf(0.975, df)
    terms = [t for t in TERMS if t in spec["terms"]]
    ix = [TERMS.index(t) for t in terms]
    raw = [float(student_t.sf(est[i] / se[i], df)) for i in ix]
    adj = holm(raw + [spec["shuffle_p"]])
    out = {"n_boot": n_boot, "dropped_draws": dropped, "df": int(df), "terms": {}}
    for t, i, p, a in zip(terms, ix, raw, adj):
        out["terms"][t] = {
            "estimate": float(est[i]), "row_se_recorded": float(row[i]),
            "se_lender": float(math.sqrt(var["lender"][i])),
            "se_county": float(math.sqrt(var["county"][i])),
            "se_two_way": float(math.sqrt(max(two_way[i], 0.0))),
            "se_used": float(se[i]), "ratio_to_row_se": float(se[i] / row[i]) if row[i] else None,
            "ci95_used": [float(est[i] - crit * se[i]), float(est[i] + crit * se[i])],
            "percentile95_lender": np.quantile(draws["lender"][:, i], [.025, .975]).tolist(),
            "percentile95_county": np.quantile(draws["county"][:, i], [.025, .975]).tolist(),
            "p_one_sided": p, "p_holm": float(a), "passes": bool(a < ALPHA),
            "passed_before": t in spec["passed_before"]}
    out["shuffle_p_recorded"], out["shuffle_p_holm"] = spec["shuffle_p"], float(adj[-1])
    out["groups"] = {s: {g: group_facts(codes[g], prob.rows[s]) for g in ("lender", "county")}
                     for s in ("global", "local")}
    loo = {}
    for g in ("lender", "county"):
        c = codes[g]
        v = np.array([prob.stats((c != k).astype(float))[0] for k in np.unique(c[used])])
        loo[g] = [float(np.nanmin(v)), float(np.nanmax(v))]
    out["crossover_leaving_out_one"] = loo
    out["reading"] = reading(out, spec, est)
    return out


def reading(out, spec, est):
    t = out["terms"]
    lost = [k for k in t if t[k]["passed_before"] and not t[k]["passes"]]
    if not lost:
        word = "every term that passed before still passes"
    elif "crossover" in lost:
        word = "the crossover does not survive grouping"
    else:
        word = "the crossover survives; other terms are lost"
    why = {k: ("interval includes zero: cannot tell" if t[k]["ci95_used"][0] <= 0
               else "above zero, but short of the registered threshold") for k in lost}
    return {"summary": word, "lost": why,
            "full_pass": bool(set(t) == set(TERMS) and all(v["passes"] for v in t.values())
                              and out["shuffle_p_holm"] < ALPHA
                              and est[0] >= FLOOR_CROSS and est[1] >= FLOOR_GLOBAL)}


def reproduce(d, spec, hashes_match):
    """Rebuilt fit against the recorded one. Returns (ok, details)."""
    y = np.asarray(d["y"], float)
    prob, rec = Problem(d), spec["recorded"]
    det, ok_exact, ok_close = {}, len(y) == rec["n_test"], True
    if rec["denials_test"] is not None:
        ok_exact &= int(y.sum()) == rec["denials_test"]
    for s in ("global", "local"):
        ix, (n, pos, af, an) = prob.rows[s], rec[s]
        w = np.ones(len(ix))
        got = (len(ix), int(y[ix].sum()), prob.auc[s][0](w), prob.auc[s][1](w))
        det[s] = {"recorded": [n, pos, af, an], "rebuilt": list(got)}
        ok_exact &= got[0] == n and got[1] == pos and \
            abs(got[2] - af) < spec["tol"] and abs(got[3] - an) < spec["tol"]
        ok_close &= abs((got[3] - got[2]) - (an - af)) < 0.002
    det["exact"], det["close"] = bool(ok_exact), bool(ok_close)
    return bool(ok_exact if hashes_match else ok_close), det


def run(repo, data, out_path):
    result = {"numpy": np.__version__, "pandas": pd.__version__, "tests": {}}
    for key, spec in TESTS.items():
        paths = [Path(data) / f for f in spec["files"]]
        got = {p.name: sha256(p) for p in paths}
        match = got == spec["files"]
        use = paths
        if key == "102":  # the original read one file holding both years
            both = Path(data) / "hmda_vt_wy_2022plus2023.csv"
            pd.concat([pd.read_csv(p, dtype=str, keep_default_na=False) for p in paths]) \
                .to_csv(both, index=False)
            use = [both]
        d = original_fit(repo, key, use)
        if key == "102":
            both.unlink()  # our own temporary joined copy
        ok, det = reproduce(d, spec, match)
        entry = {"data_hashes": got, "hashes_match": match, "reproduction": det,
                 "went_ahead": ok}
        if ok:
            entry.update(grouped(d, spec))
        result["tests"][key] = entry
        print(key, "hashes match:", match, "| rebuilt:", det["exact"], "| went ahead:", ok, flush=True)
    a, b = result["tests"]["104"], result["tests"]["F8"]
    if a["went_ahead"] and b["went_ahead"]:
        x, z = a["terms"]["crossover"], b["terms"]["crossover"]
        diff = x["estimate"] - z["estimate"]
        se = math.hypot(x["se_used"], z["se_used"])
        result["drop_104_to_F8"] = {"difference": diff, "se": se, "z": diff / se,
                                    "reading": "larger than grouped noise" if abs(diff / se) > 1.96
                                    else "cannot tell"}
    Path(out_path).write_text(json.dumps(result, indent=1) + "\n")


# ---------------------------------------------------------------- self-test
def fake_file(path, states, year, n, rng, lenders, effect):
    """Made-up applications in the public file's layout."""
    L = rng.choice(len(lenders), size=n, p=(np.arange(1, len(lenders) + 1) ** -1.0)
                   / (np.arange(1, len(lenders) + 1) ** -1.0).sum())
    st = rng.integers(0, 2, n)
    co = rng.integers(0, 15, n)
    inc = np.exp(rng.normal(4.3, .6, n) + .25 * effect[L, 0])
    loan = np.exp(rng.normal(12, .6, n) + .25 * effect[L, 1])
    dti = np.clip(rng.normal(38, 9, n) + 4 * effect[L, 2], 5, 80)
    ltv = np.clip(rng.normal(75, 15, n), 5, 120)
    z = -1.6 + .05 * (dti - 38) - .5 * (np.log(inc) - 4.3) + .8 * effect[L, 3]
    y = rng.random(n) < 1 / (1 + np.exp(-z))
    pd.DataFrame({
        "activity_year": year, "lei": [lenders[i] for i in L],
        "state_code": [states[i] for i in st],
        "county_code": [f"{s:02d}{c:03d}" for s, c in zip(st, co)],
        "action_taken": np.where(y, 3, 1), "income": np.round(inc),
        "loan_amount": np.round(loan), "property_value": np.round(loan / ltv * 100),
        "loan_to_value_ratio": np.round(ltv, 1), "debt_to_income_ratio": np.round(dti).astype(int),
        "applicant_age": rng.choice(["25-34", "35-44", "45-54", "55-64"], n),
        "loan_term": 360, "loan_type": rng.integers(1, 5, n),
        "loan_purpose": rng.choice([1, 2, 31, 32, 4], n),
        "lien_status": rng.integers(1, 3, n), "occupancy_type": rng.integers(1, 4, n),
    }).to_csv(path, index=False)


def self_test(repo, work, out_path):
    rng = np.random.default_rng(7)
    checks = {}
    # 1. weighted AUC equals the ordinary AUC on physically repeated rows
    s, y = np.round(rng.random(400), 2), (rng.random(400) < .3).astype(float)
    w = rng.integers(0, 4, 400).astype(float)
    S, Y = np.repeat(s, w.astype(int)), np.repeat(y, w.astype(int))
    r, a, b = rankdata(S), Y.sum(), (1 - Y).sum()
    checks["weighted_auc"] = abs(WeightedAUC(s, y)(w) - (r[Y == 1].sum() - a * (a + 1) / 2) / (a * b)) < 1e-12
    # 2. all three originals run up to their bootstrap on made-up files
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    lenders = [f"L{i:04d}" for i in range(120)]
    eff = rng.normal(size=(120, 4))
    sizes, fits = 6000, {}
    for key, states, years in (("102", ("VT", "WY"), (2022, 2023)),
                               ("104", ("ME", "MT"), (2023, 2024)),
                               ("F8", ("NH", "ID"), (2024, 2025))):
        ps = [work / f"{key}_{yr}.csv" for yr in years]
        for p, yr in zip(ps, years):
            fake_file(p, states, yr, sizes, rng, lenders, eff)
        if key == "102":
            both = work / "102_both.csv"
            pd.concat([pd.read_csv(p, dtype=str) for p in ps]).to_csv(both, index=False)
            ps = [both]
        fits[key] = original_fit(repo, key, ps)
        d = fits[key]
        checks[f"{key}_fit"] = bool(len(d["y"]) == sizes and np.isfinite(d["flat"]).all()
                                    and (d["stratum"] == "global").sum() > 100
                                    and (d["stratum"] == "local").sum() > 100)
    # 3. every row its own group gives the ordinary row bootstrap error
    d, prob = fits["104"], Problem(fits["104"])
    own, _ = cluster_draws(prob, np.arange(sizes), 600, np.random.default_rng(1))
    g = prob.rows["global"]
    yy, f, m = np.asarray(d["y"])[g], d["flat"][g], d["nested"][g]
    r2, plain = np.random.default_rng(2), []
    for _ in range(600):
        k = r2.integers(0, len(g), len(g))
        o = np.ones(len(g))
        plain.append(WeightedAUC(m[k], yy[k])(o) - WeightedAUC(f[k], yy[k])(o))
    ratio = own[:, 1].std(ddof=1) / np.std(plain, ddof=1)
    checks["row_groups_match_row_bootstrap"] = bool(0.88 < ratio < 1.12)
    # 4. a mean with a known lender effect: grouped error matches the truth
    k, m_ = 200, 20
    def mean_se(rr):
        c = np.repeat(np.arange(k), m_)
        x = rr.normal(size=k)[c] + rr.normal(size=k * m_)
        sums = np.bincount(c, x)
        return x.mean(), np.std([sums[rr.integers(0, k, k)].sum() / (k * m_) for _ in range(300)])
    sims = np.array([mean_se(rng) for _ in range(300)])
    truth = math.sqrt(1 / k + 1 / (k * m_))
    checks["known_group_effect"] = bool(abs(sims[:, 1].mean() / truth - 1) < .06
                                        and abs(sims[:, 0].std() / truth - 1) < .15)
    # 4b. two crossed effects: lender + county - cell matches the truth
    est2, var2, true2 = [], [], []
    for _ in range(200):
        a_, b_ = rng.integers(0, 60, 3000), rng.integers(0, 40, 3000)
        x = rng.normal(size=60)[a_] + rng.normal(size=40)[b_] + rng.normal(size=3000)
        cell = np.unique(a_ * 40 + b_, return_inverse=True)[1].ravel()
        vs = []
        for c in (a_, b_, cell):
            G = c.max() + 1
            tot, cnt = np.bincount(c, x, G), np.bincount(c, minlength=G)
            pick = rng.integers(0, G, (200, G))
            vs.append(np.var(tot[pick].sum(1) / cnt[pick].sum(1), ddof=1))
        est2.append(x.mean())
        var2.append(vs[0] + vs[1] - vs[2])
        true2.append((np.bincount(a_) ** 2.).sum() / 9e6 + (np.bincount(b_) ** 2.).sum() / 9e6 + 1 / 3000)
    two_way_ratio = float(np.sqrt(np.mean(var2) / np.mean(true2)))
    checks["known_two_way_effect"] = bool(abs(two_way_ratio - 1) < .06)
    # 5. the whole grouped step runs and never reports less than the row error
    res = grouped(fits["104"], TESTS["104"], n_boot=300)
    checks["never_narrower"] = all(v["se_used"] >= v["row_se_recorded"] for v in res["terms"].values())
    checks["holm"] = np.allclose(holm([.01, .04, .03]), [.03, .06, .06])
    checks = {k: bool(v) for k, v in checks.items()}
    checks["all"] = all(checks.values())
    Path(out_path).write_text(json.dumps({"made_up_data_only": True, "checks": checks,
                                          "row_group_ratio": float(ratio),
                                          "two_way_ratio": two_way_ratio}, indent=1) + "\n")
    print(json.dumps(checks, indent=1))


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] in ("run", "self-test"):
        (run if sys.argv[1] == "run" else self_test)(*sys.argv[2:])
    else:
        raise SystemExit(__doc__)
