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
