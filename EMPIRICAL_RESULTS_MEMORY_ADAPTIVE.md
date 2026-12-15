# Empirical Results — Study 110 (T7): adaptive-weight dual memory

**Status: complete. Registered verdict FAIL (C1 not met).** Expert-
weighted (by recent next-cue accuracy) dual-rate memory does not beat
single-rate EMA where regimes persist — it loses at D = 100 and
D = 250 on net score, and trails even the fixed equal-weight dual
from Study 109 at those cells. The weighting does move toward the
slow store as persistence grows (mean tail \(w_{slow}\): 0.11 at
D = 10 → 0.79 at D = 1000, hidden arm), but next-cue accuracy barely
discriminates the stores (cue noise dominates both), so adaptation
arrives too weak and too late. Stale-tail (C2) and
observable-redundancy (C3) controls pass. Together with Study 109,
this closes the frozen dual-rate line *in single-timescale
environments*; a mixed-timescale environment is a different claim
requiring its own registration (see §4).

| Item | Value |
|---|---|
| Registration | `PREREGISTRATION_MEMORY_ADAPTIVE.md` (frozen 2026-12-15, before the run; includes the pre-freeze synthetic-pattern fix disclosure) |
| Script | `eoir-data/scripts/memory_adaptive_sweep.py` SHA-256 `47ef16e2454513dc812c3cd15582014684ee0a830475df6ec225978f2bbe6a9a` @ commit `d9336ee` |
| Run | GitHub Actions `49672952224` (success; synthetic self-test passed in-run) |
| Evidence | `eoir-data/evidence/memory_adaptive_results.json` (+ hash, self-test) |

## Abstract

Study 109 falsified fixed equal-weight dual-rate EMA (fast α = 0.3 +
slow α = 0.02) against single α = 0.1 at D ≥ 25, gross and net.
Study 110 tested the natural repair: weight the stores by each
store's recent next-cue prediction accuracy (decayed counts, sigmoid
temperature 0.02, frozen a priori). The repair fails its registered
criterion: adaptive − single = −0.0538 [−0.0554, −0.0522] at D = 100
and −0.0466 [−0.0482, −0.0450] at D = 250 (net), and adaptive also
trails fixeddual at those cells (0.1072 vs 0.1197; 0.1465 vs 0.1546).
Mean tail slow-weight rises with persistence (hidden: 0.11 @ D=10,
0.34 @ D=100, 0.58 @ D=250, 0.79 @ D=1000) — the mechanism moves the
intended way — but next-cue accuracy separates the stores too weakly
under 0.75 cue accuracy for the weighting to overcome the fast
store's noise injection and doubled upkeep. C2/C3 pass. **Verdict:
FAIL as registered.**

## 1. Background

Study 108: single-EMA benefit monotone in regime persistence \(D\)
(hidden arm −0.180 @ D=2 → +0.213 @ D=1000; observable ≤ 0).
Study 109: fixed 0.5/0.5 dual (α_fast = 0.3, α_slow = 0.02, upkeep
0.04) loses to single at D ≥ 25 gross and net — the fast store's
noise, equally weighted, outweighs the slow store's filtering.
Study 110 freezes the expert-weighting repair: each store's
accuracy EMA (\(a_i\leftarrow0.99a_i+0.01\mathbf1[\text{action}_{i,t-1}=X_t]\),
init 0.5) sets \(w_{slow}=\sigma((a_{slow}-a_{fast})/0.02)\) each
step. All other design elements identical to Studies 108/109
(environment, grid, 200 paired episodes/cell, master seed 20261218).

## 2. Methods

Full frozen protocol in `PREREGISTRATION_MEMORY_ADAPTIVE.md`
(environment equations, policy update order, criteria, seeds).
Policies: reactive; single (α = 0.1, upkeep 0.02); fixeddual
(Study 109 arm, descriptive); adaptdual (above, upkeep 0.04).
Criteria: **C1** hidden D ∈ {100,250}: adaptdual net > single net
with paired 95% CI excluding 0 above; **C2** adaptdual benefit(D=2)
< benefit(D=100); **C3** observable D ∈ {100,250}: adaptdual benefit
≤ 0.005. Synthetic self-test (bursty persistent cues → \(w_{slow}\)
tail > 0.5 and adaptive gross > reactive; block-2 exact regimes →
\(w_{slow}\) tail < 0.5) passed locally (0.530 / 0.196) and
in-workflow. Manipulation check reported per cell: mean tail
\(w_{slow}\).

## 3. Results

**Table 1.** Net benefits vs reactive; paired adaptdual − single.

| Cell | Reactive | Single | Fixeddual | Adaptdual (net / gross) | Adapt − single [95% CI] | Mean \(w_{slow}\) |
|---|---:|---:|---:|---:|---:|---:|
| Hidden D=2 | 0.7491 | −0.1772 | −0.1366 | −0.1603 / −0.1203 | +0.0169 [+0.0150, +0.0189] | 0.505 |
| Hidden D=5 | 0.7513 | −0.1133 | −0.0681 | −0.0659 / −0.0259 | +0.0474 [+0.0458, +0.0490] | 0.191 |
| Hidden D=10 | 0.7500 | −0.0438 | −0.0119 | −0.0048 / +0.0352 | +0.0390 [+0.0374, +0.0407] | 0.110 |
| Hidden D=25 | 0.7513 | +0.0523 | +0.0492 | +0.0504 / +0.0904 | −0.0020 [−0.0041, +0.0002] | 0.117 |
| Hidden D=50 | 0.7501 | +0.1169 | +0.0880 | +0.0799 / +0.1199 | −0.0370 [−0.0387, −0.0353] | 0.202 |
| Hidden D=100 | 0.7498 | +0.1610 | +0.1197 | +0.1072 / +0.1472 | **−0.0538 [−0.0554, −0.0522]** | 0.342 |
| Hidden D=250 | 0.7508 | +0.1931 | +0.1546 | +0.1465 / +0.1865 | **−0.0466 [−0.0482, −0.0450]** | 0.581 |
| Hidden D=1000 | 0.7496 | +0.2127 | +0.1822 | +0.1861 / +0.2261 | −0.0265 [−0.0279, −0.0251] | 0.793 |
| Observable D=100 | 1.0000 | −0.0725 | −0.0729 | −0.0528 / −0.0128 | +0.0197 [+0.0183, +0.0211] | 0.052 |
| Observable D=250 | 1.0000 | −0.0426 | −0.0575 | −0.0472 / −0.0072 | −0.0046 [−0.0054, −0.0037] | 0.175 |

**Criteria:** C1 **FAIL** (D=100, D=250 adapt < single, CIs below 0).
C2 **pass** (−0.160 < +0.107). C3 **pass** (observable adapt
−0.053, −0.047 ≤ 0.005). **Verdict: FAIL.** Adaptdual also trails
fixeddual at both C1 cells — adaptation as implemented is worse
than doing nothing adaptive, in the regime it was built for.

### Reading (bounded)

- The manipulation works directionally: \(w_{slow}\) rises with
  persistence (hidden 0.11 → 0.79 across D = 10 → 1000) and collapses
  toward the fast store under fast switching (0.11–0.20 at
  D = 5…50). But next-cue accuracy is a weak expert signal at cue
  accuracy 0.75: both stores predict \(X_{t}\) at similar rates
  (regime persistence makes recent cues predictive for either
  store), so weights stay mid-range exactly where full slow weight
  would be needed (D = 100: \(w_{slow}=0.34\)).
- Where adaptation helps (D ≤ 10, +0.02…+0.05 vs single), single
  memory is harmful anyway; where single helps (D ≥ 25), adaptive
  dual never catches it. Single α = 0.1 remains unbeaten in this
  task family across Studies 108–110.
- This does not falsify two-timescale memory in environments that
  actually mix timescales within an episode (single-D episodes give
  the slow store no second regularity to exploit). That is a
  different, separately registrable claim — see §4. It also does not
  touch Study 108's single-rate result or T3's dilution derivation.

## 4. Decision recorded

The fixed-environment dual-rate line (Studies 109–110) is **closed**
after two registered failures with different combination rules
(equal weights; expert weights). No further weight/rate tuning on
this grid will be run — that would be fitting the benchmark. A
mixed-timescale-environment study (regime persistence itself
switching between fast and slow epochs within episodes) is the only
derived successor with a distinct mechanism; it requires a fresh
registration with fresh seeds and is **not** started here.

## 5. Limitations

1. Single frozen expert scheme (decay 0.99, temperature 0.02,
   next-cue accuracy). Other adaptation signals (regime-change
   detection, hazard estimation) are different policies, untested.
2. Cue accuracy 0.75 fixed; at higher cue accuracy the expert signal
   strengthens and results could differ (untested; would need new
   registration, not a rerun).
3. Binary geometric regimes; EMA class only; simulation only.

## 6. Reproducibility

- Rerun: `python3 scripts/memory_adaptive_sweep.py evidence/memory_adaptive_results.json`
  at commit `d9336ee` (standard library only, integer seeds).
- Evidence (run 49672952224): results JSON, script hash, self-test.
- Registration: `PREREGISTRATION_MEMORY_ADAPTIVE.md` (commit
  `df47e27`, frozen before dispatch, incl. pre-freeze synthetic fix).

Study 110 does not alter Studies 108/109, H10, or T3.
