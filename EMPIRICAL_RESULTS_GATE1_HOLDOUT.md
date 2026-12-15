# Empirical Results — Gate 1 / Family 1 EOIR Holdout (one-shot)

Date: 2026-12-16. Gate: hybrid (a)+(b) recorded outcome-blind in
`REAL_MEASUREMENT_GATE1_DECISION.json` before this run. Reconstruction
frozen pre-outcome in `REAL_MEASUREMENT_GATE1_HOLDOUT_RECONSTRUCTION.md`
(script SHA-256 `328a6d79…d91`, eoir-data commit `dcda0b6`, Amendment 1
for a pre-outcome engineering fix after self-test run 49621444323 failed
on a removed scikit-learn kwarg — no outcome had been computed then).
Run: `eoir-data` 49622340979 (success; self-test passed in-run first).
Dataset: September archived-original bridge population (whole-archive
SHA-256 `a1d0394d…a7d2f` verified in-run), rebuilt member-for-member.
Libraries: numpy 2.5.5, scikit-learn 1.10.0. Full machine-readable
results: `eoir-data` repo `evidence/gate1_holdout_results.json`
(also run artifact gate1-holdout-49622340979).

## Verdict: FALSIFIED IN DOMAIN (registered criteria)

Contestability-as-registered — that residualised immigration-judge
extremity predicts BIA remand/sustain correction of adverse RMV
decisions (2015–2019) beyond custody, presence (in absentia) and
representation at completion — is **not supported in this domain**
under the frozen reconstruction. Per
`REAL_MEASUREMENT_NEXT_TESTS_PREREGISTRATION.md` Family A, any failed
support term places the claim in falsification-in-domain: bounded to
simulation; next step is a new registration on new data, not
re-analysis of this holdout. A failed primary cannot be rescued by a
secondary, subgroup or alternative outcome definition.

## Cohorts

Proceedings RMV completed 2015–2019, DEC_CODE adverse {X,E,Z,V} or
favourable {R,T,U}: 959,034 (adverse 708,849; favourable 250,185 —
matches prep inventory exactly); training 480,060 / held-out 478,974
(50/50 hash split, seed 20261215); judges in training 921; empty
IJ_CODE pooled label 10,615 proceedings.

| Arm | Filed 0–90d cohort | Decided | Held-out decided | BCR in decided (coded 0) |
|---|---:|---:|---:|---:|
| Respondent (adverse, FiledBy=A Alien) | 119,025 | 113,343 | 56,459 | 654 |
| Government (favourable, FiledBy=I DHS) | 15,297 | 15,173 | 7,539 | 322 |

Undecided share by completion year (respondent): 2015–2017 0.0%;
2018 0.11% (35/30,939); 2019 11.54% (5,647/48,933). Government: 2019
1.42% (123/8,635), earlier years ~0%.

## Primary results (held-out mean log-loss improvement, fuller − simpler)

| Arm | Simpler | Fuller | Improvement | Judge-clustered SE | z | Raw 1-sided p | Holm p | Permutation p95 (max) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Respondent | 0.349935 | 0.349687 | **+0.000248** | 0.000197 | 1.259 | 0.1040 | **0.107** | 0.000134 (0.000181) |
| Government | 0.275674 | 0.272811 | **+0.002864** | 0.001779 | 1.610 | 0.0537 | **0.107** | 0.000313 (0.000748) |

Support requires ALL of: respondent Holm p < 0.01; respondent
improvement > shuffled-null 95th percentile; government improvement
not ≥ respondent. Assessment term by term:

1. Holm: **fail** (0.107, both arms).
2. Shuffled null (200 permutations): respondent improvement exceeds
   the 95th percentile and the maximum of its null — this term alone
   passes, and is reported with the same prominence as the failures.
   It does not rescue the primary (registered conjunctive rule).
3. Specificity: **fail** — the government arm's improvement
   (+0.002864) is about eleven times the respondent arm's (+0.000248)
   in the same direction. Extremity predicts correction of
   *government-appealed favourable* decisions at least as strongly,
   which is the opposite of the registered specificity pattern.

## Interpretation, bounded

Under the frozen reconstruction, residualised judge extremity adds no
Holm-significant held-out predictive value for correction of adverse
decisions beyond custody/presence/representation; and the specificity
arm dominates, so the correction channel is not identifiable as
respondent contestability in this domain/period. Remand remains
correction of process (not final relief); extremity remains a labelled
proxy (not capture). Magnitudes are tiny in absolute log-loss terms
(respondent: 0.00025 nats).

## Caveats that a successor registration must address (not rescues)

- Reconstruction, not the missing original plan: split-hash function,
  logistic C=1.0/l2/solver, BCR coded 0 under literal remand-or-sustain,
  FiledBy A/I only (Both excluded), appeal-level rows, unseen-judge
  z=0, permutation mechanics (residuals fixed, proceeding-level shuffle
  within court–year), CR1 clustered SE. If the original
  `GATE1_PLAN.md` surfaces with different choices, that is a deviation
  to report — this holdout is not silently re-run under new choices.
- 2019 undecided share 11.5% (respondent) indicates right-censoring in
  the last completion year at archive snapshot; decided-only analysis
  is as registered, but a successor registration on a later archive
  would cure it by construction.
- Cluster-robust Holm inference and the permutation null disagree in
  direction (permutations exceeded, Holm failed): both are reported;
  the registered rule required both.

## Files

- Script: `eoir-data/scripts/gate1_holdout.py` @ `dcda0b6`
  (SHA-256 `328a6d79…d91`); workflow `eoir-gate1-holdout.yml`.
- Results: `eoir-data/evidence/gate1_holdout_results.json`.
- Registration: this repo `REAL_MEASUREMENT_GATE1_HOLDOUT_RECONSTRUCTION.md`
  (incl. Amendment 1) + `REAL_MEASUREMENT_GATE1_DECISION.json`.
