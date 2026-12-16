# Gate 1 correction-DIRECTION — Tier-A EXPLORATORY analysis (labelled)

Date: 2026-12-15 (frozen before the run). **Exploratory protocol —
non-confirmatory by design.** Purpose: size the direction effect on
the successor population to inform the multi-cohort confirmatory
registration (next EOIR edition) recommended by the Tier-B bridge
(`REAL_MEASUREMENT_GATE1_DIRECTION_BRIDGE.md`: 2023 cohort corrected-
within-3y counts respondent 971 / government 1,059 — underpowered
standalone at Gate-1 scales).

## Why exploratory (contamination disclosure)

The population is the successor C-primary population (2020–22
completions, November 2026 archive, pin `e584ba1f…97f6a` asserted
in-workflow). Its **occurrence** outcomes were already analysed and
published (successor run 49659315007: respondent −0.000054,
government +0.005417, Holm/verdicts recorded). Direction labels
(REM/BCR vs SUS among corrected-within-3y) have never been computed.
Design choices here were made knowing the occurrence aggregates;
therefore **no confirmatory verdict, Holm rule, or support claim is
computed or permitted from this run**, regardless of estimates.
Any later confirmatory direction registration must use untouched
cohorts (next edition, multi-cohort) and freeze its coding before
that edition's direction outcomes exist.

## Frozen exploratory protocol

Script: `eoir-data/scripts/gate1_direction_exploratory.py` SHA-256
`c0f9cdd77f2e7a9bae3d33c7ae73d9204360fe52163ca019debd9bb1c77379ae`
(commit `0ff309e`), importing frozen
`gate1_successor_holdout.py` (SHA-256 `94486a49…acd61a`) unchanged
for cohort loading and model factory. Workflow
`eoir-gate1-direction-exploratory.yml` records both hashes, asserts
the archive pin, and gates on a synthetic self-test (planted-signal
recovery through the full pipeline; passed locally in a throwaway
venv and required in-workflow).

- **Population:** successor C-primary appeals (within-3y decided)
  with correction == 1 (codes {REM, SUS, BCR}), per arm.
- **Outcome (direction):** 1 if `strBIADecision` ∈ {REM, BCR}
  (remand-type; BCR is a remand subtype per successor D1), else 0
  (SUS, sustain-type). Coding frozen here, before any direction
  tabulation.
- **Feature:** successor judge-extremity, reconstructed verbatim
  (stage-1 residualisation on successor train mask, seed 20261215;
  shrunk judge means, LOO for train rows).
- **Split:** NEW proceeding hash `md5('20261219:<pid>') % 2`
  (independent of successor split seed 20261215).
- **Models:** simple (custody one-hot + absentia + represented) vs
  simple + extremity; successor `make_logreg` (C=1.0 L2 lbfgs with
  penalty-kwarg fallback).
- **Reported (descriptive only):** per-arm n (train/test), direction
  base rates, counts by code class, test log-loss improvement with
  judge-clustered CR1 SE and descriptive z, AUC simple/fuller,
  by-completion-year improvements. No permutations, no IPW, no
  Holm, no support rule.

## Use of results

Effect-size/base-rate estimation for the multi-cohort confirmatory
registration (next edition): if direction base rates or extremity
gradients are near-zero here at exploratory precision, the
confirmatory design must reconsider its estimand/power before
freezing; if sizable, it informs sample-size justification only.
This run's estimates must not be quoted as evidence for or against
respondent-specific direction effects.

Deliverable: results appended to this document after the run
(per-arm table + run ID + evidence pointer in `eoir-data/evidence/`).

## Exploratory results (run 49681810247, 2026-12-15, success)

Hashes recorded in-run match the frozen scripts above. Direction
counts (corrected-within-3y population, new hash split
20261219):

| Arm | n corrected ≤3y | Remand-type {REM,BCR} | Sustain {SUS} | Test-fold sustain n |
|---|---:|---:|---:|---:|
| Respondent | 2,342 | 2,339 (99.87%) | **3** | 1 |
| Government | 1,609 | 1,542 (95.9%) | 67 | ~36 |

Descriptive fit results (no verdict computed, per protocol):
respondent log-loss improvement −0.00036 (clustered SE 0.00046;
AUC simple 0.910 → fuller 0.566 on a test fold containing **one**
sustain case — uninterpretable as discrimination); government
+0.00006 (SE 0.00028; AUC 0.9445 → 0.9453). Both arms' extremity
gradients for direction are effectively zero at the precision this
degenerate outcome allows, and the respondent arm cannot support
any direction model at all (3 minority-class cases in the full
population).

## Design conclusion (exploratory purpose fulfilled)

**Remand-vs-sustain is not a viable direction estimand:** BIA
corrections within 3y are remands in ~96–99.9% of cases in both
arms. The multi-cohort confirmatory registration must therefore
**not** reuse this coding. Viable alternatives require new frozen
dictionary work *before* touching next-edition direction outcomes,
e.g.: (i) direction = appellant-favourable correction vs
affirmance among *all* decided-within-3y (which collapses to the
occurrence estimand already falsified for respondent-specificity —
not a new mechanism), or (ii) post-remand relief outcomes in later
editions (remand → IJ relief on remand), which needs multi-edition
linkage design. Until such a coding is frozen, the direction line
stays deferred; Tier-A's sizing contribution is precisely this
negative feasibility result. No confirmatory claim is made from
these numbers.

Evidence: `eoir-data/evidence/gate1_direction_exploratory_results.json`
(+ both script hashes, archive hash) from run 49681810247.
