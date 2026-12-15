# Gate 1 holdout reconstruction registration (pre-outcome freeze)

Date: 2026-12-16. Status: **registered before any Family 1 outcome was
computed.** Gate decision (hybrid a+b, outcome-blind):
`REAL_MEASUREMENT_GATE1_DECISION.json` (`gate_pass: true`,
`outcome_run: false` at decision time).

## Why this document exists

The original `GATE1_PLAN.md` / `gate1_holdout.py` are not in either GitHub
repo and were not found under `~/Desktop` (searched 2026-12-15). The fixed
specification survives in `REAL_MEASUREMENT_GATE1_EOIR.md` (“Conditional
holdout”) and `REAL_MEASUREMENT_NEXT_TESTS_PREREGISTRATION.md` Family A.
This note freezes every reconstruction choice needed to implement that
specification **before** the estimand is computed. The reconstructed
script is run once (plus engineering-only reruns if it crashes before
producing results, each with a new hash and amendment note; no coding or
estimand change after seeing results).

## Frozen script and data

- Script: `supermaxlol/eoir-data` commit `0e4abe3`,
  `scripts/gate1_holdout.py` SHA-256
  `6a344753d1055efcb51b5eaa2252494c694ead685ced6394483344b93b551433`.
- Dataset: September archived-original (`source-archive-2026-10-01.zip`,
  4,596,977,100 bytes, SHA-256 `a1d0394d…a7d2f` — whole hash verified in
  prep run 49617634470), rebuilt member-for-member in the script.
  The October primary file is gate evidence only (hybrid decision);
  it is **not** the analysis sample.
- Workflow: `eoir-gate1-holdout.yml` records the script hash in evidence
  before running, runs `--self-test` (synthetic) first — a self-test
  failure computes no outcome — then the real run once, 200 permutations.
- Prep evidence used for coding only (marginal inventories, no joins):
  prep run 49617634470 (`gate1_dictionary.json`), lookups run 49618915683
  (`tblLookupFiledBy`, custody, BIA-decision tables from the archive itself),
  plus EOIR Code Key (May 2019) field definitions.

## Coding frozen in the script (verbatim where registered)

- Cohort: RMV, COMP_DATE 2015-01-01–2019-12-31; adverse DEC_CODE ∈
  {X,E,Z,V}, favourable ∈ {R,T,U}. Prep inventory on this archive:
  cohort 1,691,787 RMV rows; adverse 708,849; favourable 250,185.
- Split: 50/50 by proceeding, fixed hash, seed 20261215.
  *Reconstruction:* `int(md5("20261215:<IDNPROCEEDING>")[:8],16) % 2`
  (0 = training). Original hash function is in the missing plan.
- First stage: penalised logistic (adverse) on court, year, custody,
  presence/in-absentia, nationality, language, representation at completion.
  *Reconstruction:* sklearn `LogisticRegression(C=1.0, l2, lbfgs)` on
  one-hot categoricals (spec says “penalised”, strength unspecified).
  Extremity: training mean residual per IJ_CODE, shrunk /(n+50),
  standardised across judges (ddof=1), leave-one-out on training rows;
  unseen-in-training judges get z=0 on holdout; empty IJ_CODE pooled
  as its own label (count reported).
- Representation at completion (Gate 1 doc definition): exists
  representatives row for the case, STRATTYTYPE=ALIEN, STRATTYLEVEL=COURT,
  E_28_DATE present and ≤ COMP_DATE.
- Appeals cohort: strAppealCategory=IJ, strAppealType=Case Appeal
  (case-insensitive), filed 0–90 days after completion.
  Respondent arm: strFiledBy=A (Alien, per archive lookup) on adverse
  proceedings. Government arm: strFiledBy=I (DHS) on favourable proceedings.
  FiledBy=B (Both) and all other codes excluded from both arms — frozen here.
- Decided: datBIADecision present AND strBIADecision present.
  Correction: strBIADecision ∈ {REM, SUS} (archive lookup: Remand/Sustain).
  BCR (Background Check Remand) is coded 0 under the literal
  remand-or-sustain definition; its decided count is reported separately.
  Undecided share by completion year reported for both arms.
- Multiple qualifying appeals per proceeding: appeal-level rows kept
  (split inherited from proceeding; no split leakage).
- Correction models: simpler = custody + in-absentia + representation;
  fuller = simpler + extremity (same logistic settings). Primary quantity:
  held-out mean log-loss improvement (fuller vs simpler), judge-clustered
  (CR1 sandwich, clusters = IJ_CODE) SE, one-sided p.
- Permutations (200): IJ_CODE shuffled at proceeding level within
  (court, year) strata over train+holdout; first-stage residuals fixed;
  extremity recomputed per permutation; both arms refit. Seed 20261215+b.
  Support threshold uses the 95th percentile (linear interpolation).
- Holm across respondent + government primaries at family α = 0.01.
- Support (NEXT_TESTS Family A): respondent Holm p < 0.01 AND improvement
  > respondent permutation 95th percentile AND government improvement
  strictly smaller. Any failed term = falsified in this domain; no rescue
  by secondary/subgroup/alternative outcome definition.
- Extremity is a labelled proxy (not capture); remand is correction of
  process (not final relief). Licences: extracts not redistributed;
  results are aggregates only.

## Amendment 1 (pre-outcome engineering fix, 2026-12-16)

Run 49621444323 failed at `--self-test` **before any outcome was computed**:
the installed scikit-learn version removed the `penalty=` keyword
(`TypeError` in the first-stage constructor). Per the protocol above this
is an engineering fix, not a coding/estimand change: `make_logreg()`
tries `LogisticRegression(C=1.0, penalty="l2", solver="lbfgs")` and falls
back to the kwarg-free constructor (C finite ⇒ L2 in current versions).
Frozen choices (C=1.0, L2, lbfgs, one-hot) are unchanged.
New frozen script: `eoir-data` commit `dcda0b6`, `gate1_holdout.py`
SHA-256 `328a6d7996518246e02f5621448e402e1b35763c9f3c6d965694624d58476d91`,
superseding `0e4abe3` / `6a344753…` above. The failed run's evidence
(script hash + archive hash) is retained as artifact of run 49621444323.
No outcome had been computed at the time of this amendment.

## Known reconstructions vs the missing original (all frozen above)

Split hash function; logistic penalty strength/solver/encoding; BCR=0;
FiledBy A/I only (Both excluded); appeal-level rows; unseen-judge z=0;
permutation mechanics (residuals fixed, proceeding-level shuffle);
CR1 SE formula; percentile method. If the original `GATE1_PLAN.md` later
surfaces and contradicts any of these, that is reported as a deviation —
the holdout as registered here is not silently redefined after results.
