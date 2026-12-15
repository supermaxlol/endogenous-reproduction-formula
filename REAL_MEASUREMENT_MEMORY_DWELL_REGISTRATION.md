# Memory dwell successor registration (frozen pre-outcome)

Date: 2026-12-16. Status: **registered before the dwell estimand was
computed.** Calibration gate: `REAL_MEASUREMENT_MEMORY_CALIBRATION.md`
(closed). Validation gate: `REAL_MEASUREMENT_MEMORY_VALIDATION.md`
(core port reproduces published first-exposure n=1,725 vs 1,633,
short share 0.270 vs ≈0.30, bimodal shape).

## Frozen script and data

- Script: `supermaxlol/eoir-data` commit `6bb8a91`,
  `scripts/memory_dwell_run.py` SHA-256
  `9505c475cf968b1258c32cfbec38c5833fee2363117b71172aa429523a4e15bd`.
- Data: Zenodo 3894719 `Julou_2020_lacInduction_GL_Preproc.tar.gz`
  (111,442,020 B; MD5 `02c8ce66…aedd`; SHA-256 `4b63dfee…23ccd6`,
  verified in-run; hashes match Study 103 records).
  Dataset licence not stated on record page (Study 103); no extracts
  redistributed — aggregates only.
- Workflow `eoir-memory-dwell.yml` records the script hash before
  running, runs a synthetic `--self-test` first (failure ⇒ no outcome),
  then the real run **once**. Engineering-only reruns (crash before
  results, new hash + amendment note) follow the Gate-1 protocol;
  no coding/estimand change after seeing results.

## Frozen choices

- **Calibration** (article `dataLoad.R`, Kaiser-2018 params):
  `gfp = (fluo − 422.8·length_um)·0.1444`,
  `length_um = (vertical_botom − vertical_top)·0.065`;
  fluo = `fluo_amplitude` (older files) or `fluo_ampl_ch_2` (newer).
- **lag_200 port** (article `Lags_Estimation.Rmd`): cells present at
  the switch; one-generation daughter prolongation (sum of 2 daughters;
  trace ends if <2); pre-switch mean over frames switch+1…+3 (dt=180 s);
  first later frame exceeding pre-switch + 200 molecules; no crossing
  by lactose-phase end → Inf if trace reaches phase end, else NA.
- **Touch-exit: NONE.** Documented deviation: the article’s touch
  semantics do not transfer literally to deposited coordinates
  (validation doc: coordinate variant n=1,238, exit-segment variant
  n=1,204, both ≈25% below published; core port 1,725, +5.6%).
  The core port is frozen here so the choice cannot be made after
  seeing dwell results.
- **Experiments (author-discarded dates excluded throughout):**
  primed switch_06h 20151204; switch_08h 20180206 (20151218 discarded);
  switch_12h 20180207+20180216; switch_16h 20160912; switch_20h 20161014;
  switch_24h 20161007 (20180313 discarded); control switch_late
  20180516 only (20161021/20170108/20180615 discarded by the article).
  switch_12h_old (20160526) excluded (discarded; outside the article’s
  `^switch_[0-9]+h$` first-switch population). switch_04h not used
  (not identifiable by date in the deposited tar; Study 106 design
  also starts at 6 h dwell).

## Estimands (all reported; no selection among them)

At each experiment’s **final** glucose→lactose switch (control: its
only switch), per experiment: n present, n notNA, finite median lag_200,
short (<50 min) share of notNA (Inf counts as not-short).

- **A (dwell trend, primed):** Spearman ρ across the 7 primed
  experiments between glucose dwell (6,8,12,12,16,20,24 h) and
  per-experiment median finite lag_200; exact permutation p over all
  7! dwell-label assignments, two-sided.
- **B (priming contrast, descriptive — no p-value):** mean
  per-experiment short share, primed (7 experiments) minus control
  (1 experiment, 20180516). Single-experiment control ⇒ descriptive only.
- Data-quality flag per experiment: notNA fraction of present cells
  (reported; <50% would flag failure of the bridge in that experiment).

## Amendment 1 (pre-results engineering fix, 2026-12-16)

Run 49629148809 crashed inside `run()` at the final aggregation
(`statistics.mean` over a list containing `None` — at least one primed
experiment had zero notNA lags at its final switch, so its short share
is undefined) **before any results were printed or written**; no dwell
outcome was seen by anyone. Fix (engineering only, estimand unchanged):
short-share means exclude experiments with undefined share and count
them (`n_experiments_excluded_none_short_share`); per-experiment
progress lines added to the log. New frozen script: `eoir-data`
commit `61b0886`, SHA-256
`ea523e4586178e3105151edbc6833fd14ca862e9ff897390a5090ae9cce66b10`,
superseding `6bb8a91`/`9505c475…` above for the rerun.

## Amendment 2 (structural correction, frozen run reported as-is)

Frozen run 49630034436 (script `ea523e45…`) completed with the 08h
experiment contributing zero cells: its deposited files end at frame
439, before the frozen final-switch frame 600 taken from the article’s
full condition durations. Structural diagnosis (frame ranges are
protocol metadata, not lag outcomes): 20180206 files end at exactly
440 frames = the prefix protocol [360,240,480,240] min, and median
calibrated GFP across present cells jumps at frame 360
(5 molecules at frame 359 → 313 at 370 → 2,658 at 390), confirming
the final lactose switch there with dwell 480 min = 8 h.
Amendment 2 therefore changes only that experiment’s durations to
the prefix list; every other frozen choice is unchanged. The frozen
run remains the primary record (08h excluded, Spearman over 6 primed
experiments); the Amendment-2 rerun is a labelled sensitivity run
including 08h (7 experiments), reported beside it — not a replacement.
New frozen script: `eoir-data` commit `b228a2c`, SHA-256
`0a19ca3e044c65cf90b6011fabc2eb9a4ff37c1252a5f4bc873349385c210f25`.

Interpretation bounds: this is a *bridge/replication* measurement on
deposited data. It does not revive the withdrawn integrated-context
memory-benefit claim (Studies 27/28–100: 0/6) or the falsified
dwell-by-memory prediction on fund prices; whatever A/B show is
reported with the same prominence.
