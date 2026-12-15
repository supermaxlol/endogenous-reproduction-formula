# Empirical Results — Memory dwell successor (lag_200 vs glucose dwell)

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_MEMORY_DWELL_REGISTRATION.md` (incl. Amendments 1–2).
Calibration: `REAL_MEASUREMENT_MEMORY_CALIBRATION.md`.
Validation: `REAL_MEASUREMENT_MEMORY_VALIDATION.md`.
Data: Zenodo 3894719 tar (hashes verified in-run both times).
This is a bridge/replication measurement. It does **not** revive the
withdrawn integrated-context memory-benefit claim (Studies 27/28–100,
0/6) or the falsified fund-price dwell-by-memory prediction.

## Runs (in order)

1. **Frozen primary run 49630034436** (script `ea523e45…@61b0886`):
   complete except 20180206 switch_08h contributed zero cells — the
   frozen final-switch frame (600, from full condition durations) lies
   beyond that experiment’s deposited files (end frame 439).
   Spearman over the remaining 6 primed experiments: ρ = 0.939,
   exact-permutation two-sided p = 0.0167 (720 assignments).
   Primed mean short share 0.736 vs control 0.267 (difference +0.469).
2. **Amendment-2 sensitivity run 49630779003** (script `0a19ca3e…@b228a2c`):
   structural correction only — 20180206 durations set to the deposited
   prefix protocol [360,240,480,240] min (440 frames exactly; median
   calibrated GFP jumps at frame 360: 5 → 2,658 molecules by frame 390).
   All other experiments reproduce the frozen run bit-for-bit in summary.

## Per-experiment results (Amendment-2 run; frozen values identical except 08h)

| Experiment | Condition | Dwell (h) | Present at switch | notNA (finite/Inf) | Median finite lag (min) | Short <50 min share |
|---|---|---:|---:|---:|---:|---:|
| 20151204 | switch_06h | 6 | 228 | 213 (207/6) | 21 | 0.972 |
| 20180206 | switch_08h | 8 | 235 | 217 (216/1) | 27 | 0.982 |
| 20180207 | switch_12h | 12 | 239 | 228 (228/0) | 33 | 0.925 |
| 20180216 | switch_12h | 12 | 238 | 220 (220/0) | 33 | 0.955 |
| 20160912 | switch_16h | 16 | 305 | 279 (275/4) | 33 | 0.756 |
| 20161014 | switch_20h | 20 | 254 | 233 (229/4) | 60 | 0.391 |
| 20161007 | switch_24h | 24 | 229 | 206 (203/3) | 60 | 0.417 |
| 20180516 | switch_late (control) | 26* | 225 | 195 (195/0) | 66 | 0.267 |

*Control dwell label 26 h = never-primed glucose duration; not part of
the primed trend. notNA fraction of present cells 0.87–0.95 everywhere
(data-quality flag passed in both runs where present > 0).

## Estimands (as registered)

- **A. Dwell trend (primed, Spearman dwell vs per-experiment median
  finite lag):** frozen run (6 experiments) ρ = 0.939, exact
  permutation p = 0.0167. Amendment-2 run (7 experiments)
  **ρ = 0.963, p = 0.0048** (24/5040 assignments ≥|ρ|).
  Median lag rises monotonically-ish 21 → 27 → 33 → 33 → 33 → 60 → 60 min.
- **B. Priming contrast (descriptive; single control experiment, no
  p-value):** mean per-experiment short share primed 0.771 vs control
  0.267, **difference +0.504** (frozen run: +0.469 over 6 primed).

## Interpretation (bounded)

The deposited-data replication shows the article’s memory signature
with a clear dwell decay: primed cells are almost all short-lag through
12 h of glucose dwell (short shares 0.93–0.98), remain majority-short
at 16 h (0.756), and fall to 0.39–0.42 at 20–24 h, approaching the
never-primed control (0.267, median 66 min). Dilution of inherited
LacZ-GFP over the glucose interval is the article’s mechanism and is
consistent with this shape; no mechanism is tested here beyond that consistency.

## Caveats (frozen deviations, carried from registration)

- No touch-exit discard (core validated port; article semantics do not
  transfer literally to deposited coordinates — validation doc).
- Author-discarded experiments excluded throughout; the never-primed
  control arm is a **single** experiment (20180516) because the article
  discarded the other three controls — contrast B is descriptive.
- One-generation daughter prolongation; dt = 180 s frame interval taken
  from article condition tables; BCR/touch/other original-plan details
  do not arise in this pipeline (lag_200 only).
- Amendment-2’s 08h correction was structural (frame range + GFP jump
  at frame 360) and is reported as a labelled sensitivity run beside
  the frozen primary, not as a replacement.

## Files

- Script: `eoir-data/scripts/memory_dwell_run.py`
  (frozen `ea523e45…@61b0886`; Amendment 2 `0a19ca3e…@b228a2c`).
- Results JSON: `eoir-data/evidence/memory_dwell_results.json`
  (Amendment-2 run; frozen-run JSON in run 49630034436 artifact).
- Registration: this repo `REAL_MEASUREMENT_MEMORY_DWELL_REGISTRATION.md`.
