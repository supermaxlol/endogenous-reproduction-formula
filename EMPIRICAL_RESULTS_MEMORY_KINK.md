# Empirical Results — T3: dwell-kink derivation from dilution

**Status: complete. Primary verdict PASS (C1 ∧ C2), with the C2 margin
reported plainly as razor-thin.** Dilution-to-threshold, computed only
from pre-final-switch frames and fitted on training experiments,
predicts held-out short-lag status (AUC 0.831) and held-out
short-shares (MAE 0.092) — but a dwell-hours-only clock achieves
essentially the same lane-level discrimination (AUC 0.829). The
mechanistic content is therefore the recovered threshold scale and
cross-experiment calibration, not superiority over the clock.

| Item | Value |
|---|---|
| Registration | `PREREGISTRATION_MEMORY_KINK.md` (frozen 2026-12-15, before the run) |
| Script | `eoir-data/scripts/memory_dwell_kink.py` SHA-256 `bd9fbd3387c70301c9feffef9af239214900cac6e4d9faea72fa79cbda579f85` @ `3001f29`, importing frozen `memory_dwell_run.py` (SHA-256 `0a19ca3e…f25`) unchanged |
| Data | Julou et al. 2020 deposited tar, Zenodo 3894719 (md5/sha256 asserted in-run; gate `4b63dfee…752175fa37d23ccd6`) |
| Run | GitHub Actions `49671527899` (success; synthetic self-test passed in-run) |
| Evidence | `eoir-data/evidence/memory_kink_results.json` (+ both script hashes, tar hashes, self-test, log) |

## Abstract

The dwell replication measured short-lag share collapsing between
12h and 20–24h of glucose dwell, consistent with dilution of
inherited LacZ-GFP, but did not derive the timing. Here a
conservation-based dilution predictor — ancestor molecule count at
dwell start divided by \(2^{\text{lineage depth}}\) — is computed
per lane from pre-switch frames only, a logistic model is fitted on
training experiments (6h, 12h#1, 20h), and predictions are evaluated
on held-out experiments (8h, 12h#2, 16h, 24h; 915 lanes). Held-out
AUC is 0.831 (criterion ≥ 0.80: pass); the dwell-hours-only
comparator reaches 0.829 on the same lanes, so the registered
non-inferiority criterion passes by 0.003. Per-experiment
short-share MAE is 0.092 (criterion ≤ 0.20: pass). The
training-fitted 50% threshold is \(N_{50}\approx1.3\) molecules per
cell — order one molecule, matching the source article's qualitative
statement, here recovered quantitatively from training lanes only.

## 1. Background

Julou et al. (2020) report first-exposure lag after lactose switch
depends on inherited LacZ-GFP: primed cells lag ~3× less, with a
threshold “on the order of 1 molecule” for short lag. The dwell
replication (Amendment-2) found short-share 0.97 (6h), 0.98 (8h),
0.93/0.95 (12h), 0.76 (16h), 0.39 (20h), 0.42 (24h), control 0.27,
\(\rho=0.963\). Two readings of that curve were left open:
(a) a clock-like dependence on dwell duration per se, or
(b) dilution of a finite inherited pool across divisions, crossing
an order-one-molecule threshold at experiment-specific times set by
each lane's starting pool and division count. T3 discriminates
(b)-style prediction (per-lane starting pool and depth, fitted on
other experiments) against (a) (dwell hours only), on held-out
experiments.

## 2. Methods

### 2.1 Pipeline (exact reuse)

Parsing, calibration (\(gfp=(fluo-422.8\cdot length\_um)\cdot0.1444\)),
one-generation daughter-prolonged lag_200, present-at-switch lanes,
Inf = not-short, NA excluded — all exactly `memory_dwell_run.py`
(frozen dwell pipeline; imported unchanged, hash above).
Author-discarded dates excluded as there. Tar membership by
second path component, as in the dwell run.

### 2.2 Predictor (pre-switch frames only)

For each lane present at the final switch with a notNA lag: climb
the parent chain to the ancestor segment present at the dwell-start
frame; \(N_0\) = median of its calibrated molecule frames over
[dwell_start−3, dwell_start); depth \(d\) = parent links
ancestor→lane; \(N_{pred}=N_0/2^d\). Undefined (no ancestor, no
frames, \(N_{pred}\le0\)) lanes are counted and excluded from both
AUCs. *Design note (bridge, pre-freeze):* retained-descendant count
in the mother machine (≈8 at every dwell, because channel retention
≠ generations) was computed and rejected as the growth factor;
lineage depth replaces it. Bridge predictor medians: depth 4 (6h)
→ 14 (24h); \(N_{pred}\) 403 → 0.34 molecules.

### 2.3 Split, models, criteria (frozen)

TRAIN experiments {20151204 (6h), 20180207 (12h#1), 20161014 (20h)};
TEST {20180206 (8h), 20180216 (12h#2), 20160912 (16h), 20161007 (24h)}
(alternating dwell ranks). Control 20180516 descriptive only.
Dilution model: logistic \(P(\text{short})\sim\log_2 N_{pred}\)
(standardised, Newton IRLS, ridge 0.01 on standardised slope), fit
on train defined lanes. Comparator: logistic on dwell hours, same
lanes. Metrics on test defined lanes: tie-corrected AUC (both
models), per-experiment predicted-mean vs observed short-share,
MAE. Criteria: **C1** dilution AUC ≥ 0.80; **C2** dilution AUC ≥
hours-only AUC; **C3** MAE ≤ 0.20 (reported check). Primary verdict
= C1 ∧ C2. Synthetic self-test (AUC known-case 0.75; logistic
recovery; depth-predictor hand case) passed locally and in-workflow.

## 3. Results

Training fit (652 defined train lanes): \(b_0=-0.179\),
\(b_1=+0.435\) per \(\log_2\) molecule; \(N_{50}=1.33\) molecules;
in-sample AUC 0.851. Hours model: \(b_1=-0.331\)/hour.

**Table 1.** Held-out performance (915 defined test lanes, 714 short).

| Metric | Dilution | Hours-only | Criterion | Verdict |
|---|---:|---:|---|---|
| Test AUC | **0.8313** | 0.8286 | C1 ≥ 0.80; C2 ≥ hours | C1 pass; C2 pass (+0.0027) |
| Short-share MAE (4 exps) | 0.092 | — | C3 ≤ 0.20 | Pass (check) |

**Table 2.** Per-test-experiment calibration (dilution model).

| Experiment (dwell) | Lanes | Observed short-share | Predicted mean prob. | Abs. error |
|---|---:|---:|---:|---:|
| 20180206 (8h) | 211 | 0.981 | 0.932 | 0.049 |
| 20180216 (12h#2) | 220 | 0.955 | 0.831 | 0.124 |
| 20160912 (16h) | 279 | 0.756 | 0.671 | 0.085 |
| 20161007 (24h) | 205 | 0.420 | 0.310 | 0.109 |

**Table 3.** Predictor distributions by experiment (all lanes).

| Experiment | Dwell | Split | Lanes / defined | Median depth | Median \(N_0\) | Median \(N_{pred}\) | Observed short-share |
|---|---|---|---|---:|---:|---:|---:|
| 20151204 | 6h | train | 213 / 205 | 4 | 6,453 | 403 | 0.972 |
| 20180207 | 12h | train | 228 / 221 | 7 | 4,360 | 29.1 | 0.925 |
| 20161014 | 20h | train | 233 / 226 | 12 | 3,598 | 0.95 | 0.391 |
| 20180206 | 8h | test | 217 / 211 | 5 | 4,098 | 90.6 | 0.982 |
| 20180216 | 12h#2 | test | 220 / 220 | 8 | 3,695 | 16.5 | 0.955 |
| 20160912 | 16h | test | 279 / 279 | 9 | 3,725 | 4.03 | 0.756 |
| 20161007 | 24h | test | 206 / 205 | 14 | 4,445 | 0.34 | 0.417 |

Control (20180516, never primed): short-share 0.267 (195 lanes),
matching the dwell replication; no predictor is defined for it.

### Reading (bounded)

- The dilution predictor generalises across experiments: trained on
  6h/12h/20h it ranks held-out lanes (8–24h) with AUC 0.83 and
  predicts held-out short-shares within 0.05–0.12. The collapse
  timing is quantitatively consistent with halving-per-division of
  a ~4,000-molecule starting pool across an order-one-molecule
  threshold (\(N_{50}\approx1.3\) from training lanes alone).
- The C2 margin over the dwell clock is **0.003 AUC — effectively a
  tie**. At lane level the clock already captures between-experiment
  ranking; dilution adds within-experiment ranking (lanes of the
  same experiment share a dwell value but differ in \(N_0\)/depth),
  worth only a marginal AUC gain here. The registered verdict is
  PASS as frozen (≥), and this manuscript does not upgrade it to
  “dilution beats the clock” in any stronger sense.
- All four held-out experiments are *under*predicted (predicted <
  observed short-share), i.e. the train-fitted threshold is slightly
  conservative for the held-out set — visible in Table 2 and
  consistent with modest experiment-to-experiment \(N_0\)/growth
  variation (Table 3). No recalibration was performed (frozen design).

## 4. Limitations

1. Symmetric partition assumed; mother-machine asymmetric (oldest-
   pole) inheritance would raise retained-cell \(N_{pred}\) relative
   to this upper-bound-on-dilution model in a lane-dependent way.
2. No production/degradation during glucose dwell; basal expression
   or proteolysis would shift \(N_{pred}\) systematically (the
   fitted \(N_{50}\) absorbs a common scale factor, not
   experiment-specific drift).
3. \(N_0\) from ≤3 frames of a single ancestor segment; ancestor
   identification depends on deposited parent links (touch-exit
   semantics unresolved, as in the dwell validation — core port
   retained for comparability).
4. lag_200 uses summed prolonged traces (article definition);
   per-cell molecule interpretation of the threshold is therefore
   approximate — \(N_{50}\approx1.3\) is in predicted per-cell units
   under the symmetric model, not a direct molecule count threshold
   for the summed-trace statistic.
5. Seven primed experiments total; lane-level AUC pools
   between-experiment ranking (where the clock is strong) with
   within-experiment ranking. The C2 tie (above) is the honest
   summary of incremental value on this dataset.
6. Prediction is retrodiction on held-out *experiments from the same
   deposited corpus*, not prospective prediction on new data; a
   prospective test would require new lanes (none are available).

## 5. Reproducibility

- Rerun: download the pinned tar (hashes in workflow), then
  `python3 scripts/memory_dwell_kink.py work/preproc.tar.gz evidence/memory_kink_results.json`
  at commit `3001f29` (standard library only).
- Evidence (run 49671527899): results JSON, both script hashes, tar
  md5/sha256, self-test output, log — `eoir-data/evidence/`.
- Registration: `PREREGISTRATION_MEMORY_KINK.md` (commit `e5a9a5c`,
  frozen before dispatch).

Files: registration above; scripts
`eoir-data/scripts/memory_dwell_kink.py` (+ frozen
`memory_dwell_run.py`); this document. T3 does not alter the dwell
replication's estimands or Study 108/H10.
