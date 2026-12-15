# Preregistration — T3: dwell-kink derivation from dilution

Date: 2026-12-15 (frozen before any outcome run). Task queue: `TASKS.md` T3.
Script: `eoir-data/scripts/memory_dwell_kink.py` SHA-256
`bd9fbd3387c70301c9feffef9af239214900cac6e4d9faea72fa79cbda579f85`
(commit `3001f29`), importing the frozen dwell pipeline
`memory_dwell_run.py` unchanged (SHA-256
`0a19ca3e044c65cf90b6011fabc2eb9a4ff37c1252a5f4bc873349385c210f25`).
Workflow `eoir-memory-kink.yml` downloads the pinned Julou tar
(md5/sha256 asserted in-run, as in the dwell workflow), records both
script hashes, and gates on a synthetic self-test.

## Question

Does dilution-to-threshold — predicted from pre-final-switch frames
only — quantitatively predict short-lag status at the final lactose
switch in **held-out experiments**? The dwell replication (Study 106
family, Amendment-2) measured short-share collapse between 12h
(0.93–0.95) and 20–24h (0.39–0.42) without deriving its timing.
This study tests whether a mechanistic dilution predictor fitted on
training experiments generalises to held-out experiments, against a
dwell-hours-only comparator.

## Frozen design (mirrors the script docstring exactly)

- **Pipeline:** Julou 2020 calibration and lag_200 exactly as in
  `memory_dwell_run.py` (one-generation daughter prolongation;
  present-at-switch lanes; finite lag <50 min = short; Inf =
  not-short; NA excluded). Author-discarded dates excluded as there.
  Data: Zenodo 3894719 tar, hashes pinned in-workflow.
- **Predictor per lane (pre-switch frames only):** ancestor segment
  on the lane's parent chain present at the glucose-dwell start
  frame; depth \(d\) = parent links ancestor→lane (divisions);
  \(N_0\) = median calibrated molecules of the ancestor over frames
  [dwell_start−3, dwell_start); \(N_{pred}=N_0/2^d\) (conservation +
  symmetric partition, no production/degradation in glucose — an
  upper-bound dilution model). Undefined lanes (no ancestor/no
  frames/\(N_{pred}\le0\)) are counted and excluded from both AUCs.
  *Bridge note (design, pre-freeze):* retained-descendant count in
  the mother machine (~8 at all dwells) was rejected as the growth
  factor because channel retention ≠ generations elapsed; lineage
  depth is the divisor.
- **Frozen split by experiment:** TRAIN = {20151204 (6h), 20180207
  (12h #1), 20161014 (20h)}; TEST = {20180206 (8h), 20180216 (12h #2),
  20160912 (16h), 20161007 (24h)}. Control 20180516: short-share
  descriptive only (no priming ancestor; never in any fit).
- **Models (train lanes only):** dilution logistic
  \(P(\text{short})\sim\log_2 N_{pred}\) (standardised x, Newton
  IRLS, ridge 0.01 on standardised slope); hours-only logistic
  \(P(\text{short})\sim\text{dwell hours}\) on the same lanes
  (comparator).
- **Metrics (test lanes with defined \(N_{pred}\)):** AUC
  (Mann–Whitney, tie-corrected) for both models; per-test-experiment
  mean predicted probability vs observed short-share; MAE across
  the 4 test experiments (dilution model). Train AUC and
  \(N_{50}=2^{-b_0/b_1}\) reported descriptively.

## Registered criteria

- **C1:** dilution test AUC ≥ 0.80.
- **C2:** dilution test AUC ≥ hours-only test AUC.
- **C3 (calibration check, reported):** per-experiment MAE ≤ 0.20.

**Primary verdict = C1 ∧ C2**, computed by the frozen script.
Gross failure modes are reportable outcomes: if hours-only matches
or beats dilution (C2 fail), the dilution mechanism adds nothing
beyond the dwell clock in this dataset and the derivation claim is
**not supported**, whatever C1 says.

## Limitations stated in advance

Symmetric-partition assumption (mother-machine asymmetric
inheritance ignored); no degradation/production during dwell
(upper-bound \(N_{pred}\)); \(N_0\) from ≤3 frames of one ancestor
segment; lag_200 itself uses summed prolonged traces (article
definition, retained for comparability); lane-level AUC pools
held-out experiments (within-experiment ranking and between-
experiment ranking both contribute). A pass supports the dilution
mechanism's quantitative adequacy on these lanes; it does not
estimate molecular thresholds absolutely, and it does not revive
any withdrawn memory-benefit claim.

Deliverable: `EMPIRICAL_RESULTS_MEMORY_KINK.md` + evidence in
`eoir-data/evidence/` (results JSON, both script hashes, tar hashes,
self-test, log).
