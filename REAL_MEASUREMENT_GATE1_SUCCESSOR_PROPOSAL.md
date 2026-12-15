# Gate 1 successor registration — PROPOSAL (awaiting decision-maker approval)

Date: 2026-12-16. Status: **proposal v0.1 — not frozen, nothing run.**
Drafted after the Gate 1 holdout result (`EMPIRICAL_RESULTS_GATE1_HOLDOUT.md`:
falsified in domain — respondent Holm p = 0.107; government specificity
arm improvement larger). Per that registration, the next step is a new
registration on new data, not re-analysis of the Gate 1 holdout.
This proposal changes the **population and archive snapshot**; it does
not re-run, tune, or rescue the 2015–2019 estimand on its old data.

## Why a successor, and what would make it legitimate

Gate 1 (2015–2019 completions, September archive) failed two of three
conjunctive support terms. A successor is legitimate only if it tests
the same registered mechanism on proceedings whose appeal outcomes
were **not** in the Gate 1 estimand. Completions from 2020 onward
satisfy that: Gate 1’s population ended 2019-12-31, and its bridge
counts for later years were never joined to outcomes. Re-running
2015–2019 on the October/November snapshot would be re-analysis of
the same holdout and is explicitly **not** proposed.

## Proposed data (bridge stage first, after approval)

- Archive: November 2026 edition,
  `https://fileshare.eoir.justice.gov/EOIR%20Case%20Data%202026-1201.zip`
  (FOIA Library page, updated 2026-12-08, lists it as the November 2026
  file; the generic `EOIR Case Data.zip` used for Gate 1 is the
  October edition). Obtained via US GitHub runner (host-accepted
  route; deviation from browser route recorded in the approval below).
- Bridge stage (before any outcome, as in the original programme):
  whole-archive SHA-256 + size recorded; member list and Count.txt
  reconciled internally; cohort counts reported (proceedings by year/
  type, appeals filed/decided by year). No outcome quantity computed
  at bridge stage. Licence at primary source remains unverified;
  aggregates only, no redistribution of extracts.

## Proposed population and estimand (mechanism unchanged)

Identical machinery to Gate 1 (frozen reconstruction), new population:

- **Population:** RMV proceedings completed **2020-01-01–2022-12-31**
  (proposal P1; see decision points). Adverse DEC_CODE ∈ {X,E,Z,V};
  favourable ∈ {R,T,U}. 2023–2024 completions held out of the primary
  (successor sensitivity cohort only if registered separately later),
  because BIA decided-share censoring grows for the latest years
  (Gate 1 respondent undecided share was already 11.5% for 2019).
- **Extremity:** training-split penalised logistic (adverse) on court,
  year, custody, presence (in absentia), nationality, language,
  representation at completion (ALIEN/COURT E-28 ≤ completion);
  judge mean residuals shrunk /(n+50), standardised, LOO on training.
- **Split:** 50/50 by proceeding hash (same construction, seed
  20261215) — comparability with Gate 1. Temporal split (train ≤2021,
  test 2022) as a pre-declared sensitivity, not the primary.
- **Correction cohorts:** Case Appeals (IJ category) filed 0–90 days
  after completion; respondent arm = adverse proceedings filed by
  Alien (A); government arm = favourable proceedings filed by DHS (I);
  decided only for the primary; undecided share by year reported.
- **Models/primary quantity:** simpler = custody + presence +
  representation; fuller = simpler + extremity; held-out mean
  log-loss improvement; judge-clustered (CR1) SE; one-sided p;
  200 judge-label permutations within court–year (residuals fixed);
  Holm across the two arms at family α = 0.01.
- **Support (unchanged conjunctive rule):** respondent Holm p < 0.01
  AND improvement > 95th percentile of its permutation null AND
  government improvement strictly smaller. Any failed term =
  falsified in this successor domain; no rescue by secondary,
  subgroup, or alternative outcome definition. Extremity remains a
  labelled proxy (not capture); remand is correction of process
  (not final relief).

## Power note (from Gate 1 magnitudes, not a promise)

Gate 1 respondent SE was 0.000197 at n = 56,459 held-out decided
appeals, improvement +0.000248. At similar precision the successor
needs an improvement ≳ 0.00046 (z ≥ 2.33) for Holm significance.
The 2020–2022 cohort is expected to be of comparable or somewhat
larger size (exact counts are a bridge-stage output, computed only
after approval); if the true effect is Gate-1-sized, even a correct
mechanism may again fail Holm — the registration accepts that risk
in advance rather than enlarging the population after seeing counts.

## Decision points for the decision-maker (approve / amend)

- **D1 — BCR coding:** Gate 1 coded Background Check Remand (BCR) as
  non-correction (literal {REM, SUS}). Proposal: correction =
  {REM, SUS, BCR} in the successor (BCR is a remand subtype per the
  archive lookup), with BCR count reported separately either way.
  Alternative: keep {REM, SUS} for strict comparability.
- **D2 — “Both” filings (FiledBy = B):** Gate 1 excluded them from
  both arms. Proposal: keep excluded from primary arms (comparability),
  report their decided count/outcome share descriptively.
- **D3 — Cohort years:** proposal 2020–2022 primary (above).
  Alternative: 2020–2024 with decided-only primary and censoring
  reported (larger n, heavier 2023–24 undecided shares).
- **D4 — Route:** US-runner download of the November file
  (host-accepted, hash-recorded) accepted as the primary route for
  this successor, deviation from browser route recorded here.
- **D5 — Split:** hash 50/50 primary (proposed) vs temporal split.

## Lessons incorporated (Gate 1 + Memory + transcripts, 2026-12-16)

- **Specificity is the lesson of Gate 1:** the correction system
  responded to a system-level extremity pattern in *both* arms.
  The successor therefore treats the government arm not as a
  formality but as the discriminating arm: support requires the
  respondent effect to exceed it (already in the conjunctive rule).
- **Censoring is a turnover problem:** BIA decided-share by completion
  year is the institutional analogue of cell-turnover rates — slow
  components (appeals pending years) censor the fast outcome.
  Gate 1’s 2019 undecided share was 11.5%. The bridge stage below
  therefore reports decided share by year *before* freezing, and the
  primary cohort is restricted to mature years (D3).
- **Memory/timescale matching (Memory dwell result):** stored state
  pays only when its retention matches the predictability window of
  the environment and is coupled to action. Applied here: the
  50/50 hash split and court–year covariate structure are retained
  for comparability, but no tuning of split/penalty is permitted
  after bridge counts are seen.
- **Policing/defection framing:** correction (remand/sustain) is the
  policing action regardless of which party invokes it; BCR
  (Background Check Remand) is a remand subtype and is proposed
  included in correction under D1, reported separately either way.

Proposed defaults (decision-maker to confirm/amend at freeze):
D1 correction = {REM, SUS, BCR} (BCR counted/reported separately);
D2 FiledBy=B (Both) excluded from primary arms, counted descriptively;
D3 primary cohort completions 2020–2022, with bridge-stage decided-share
check (any year <80% decided at snapshot is flagged and excluded by
pre-outcome amendment, sensitivity-reported);
D4 US-runner host-accepted download of the November file accepted as
primary route (Gate 1 hybrid precedent);
D5 hash split primary, temporal (train ≤2021 / test 2022) sensitivity.

Bridge stage authorised ahead of outcome freeze: download November
archive, record whole hash/size, member list + Count.txt, cohort
population counts and decided/undecided counts by year/arm only —
no correction rates, no extremity, no outcome model.

## Freeze protocol once approved

1. Approval recorded in this document (route, D1–D5 choices, date,
   outcome-blind statement: no successor outcome has been computed).
2. Bridge stage run (hash/counts only, report published).
3. Script written from the Gate 1 reconstruction with only the
   approved changes; SHA-256 + this registration committed **before**
   the outcome run; synthetic self-test gates the real run.
4. One outcome run; results reported with the same prominence for
   pass/fail terms, including the permutation null and specificity arm.
