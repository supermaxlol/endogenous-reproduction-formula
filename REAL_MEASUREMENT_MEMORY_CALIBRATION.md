# Memory calibration gate — closed (evidence), outcome not run

Date: 2026-12-16. This closes the *derivation blocker* recorded in
Study 106 §2 (exact 200-molecule lag not derivable from the pinned tar
and assays table alone). It does **not** run the Memory estimand, and
it does not revive the withdrawn memory-benefit claim (Study 106:
a derived lag would be a measurement bridge only; the integrated-context
withdrawal and the falsified dwell-by-memory prediction stand).

## Sources (all hashes verified in-session)

- Dataset: Zenodo 3894719 “Single-cell data on lac operon induction by
  lactose in E. coli” — `Julou_2020_lacInduction_GL_Preproc.tar.gz`
  (111,442,020 B; MD5 `02c8ce66…aedd`, SHA-256 `4b63dfee…23ccd6`, both
  matching `EMPIRICAL_RESULTS_103.md`) and `…_assays.xlsx`
  (MD5 `c5f6a8e3…c70e`, SHA-256 `e8d0172e…ab14`). 1,095 tar members.
- Article code: Julou et al., *PLoS Biology* 2020
  (DOI 10.1371/journal.pbio.3000952; PMC7738171; IDR0091), Zenodo
  4079383 snapshot `julou/MoM_lacInduction-plos.zip`,
  `src/MoM_lacInduction_dataLoad.R` and
  `src/MoM_lacInduction_Lags_Estimation.Rmd`.
  Licence of the dataset record page was not stated when fetched
  (Study 103 record); article is CC BY. No extracts redistributed here.

## Calibration (article's own pipeline, Kaiser-2018 parameters ON)

`MoM_lacInduction_dataLoad.R`: `use_kaiser2018_params <- TRUE` (line 5);
pixel size `dl <- 0.065` µm; then

```
autofluo_predict(length_um) = 422.8 * length_um
fluogfp_amplitude = fluo_amplitude - autofluo_predict(length_um)
fp_per_oligomers  = 4                 # lacZ is tetrameric
fp_per_dn         = 0.0361 * 4 = 0.1444
gfp_nb            = fluogfp_amplitude * fp_per_dn     # GFP molecules
```

with `length_um = (vertical_botom - vertical_top) * dl`
(the pipeline's `length_raw`, overwriting the deposited
`length(pixel)`/`length_moma` columns). Two gain-change exceptions in
the article code (dates 20190605/20190614, amplitude ×5 after a stated
hour) do not occur in the 2015–2018 Study-106 experiment list.

Deposited-format mapping: older tar files carry `fluo_amplitude`
(the pipeline variable name itself); newer MMStack files carry
`fluo_ampl_ch_1/ch_2` (+ backgrounds). In a sampled newer file
(20180216 switch12h lane) ch_1 and ch_2 amplitudes track each other
within ~2% through induction (e.g. 17,740 vs 17,210 at the jump), so
`fluo_ampl_ch_2` — the channel Study 106 named — is on the same
integrated-DN scale as `fluo_amplitude`. Scale check on
20151204 switch6h GL11: frame-0 cell calibrated to ~40 GFP molecules;
lane maximum ~12,054 calibrated molecules — consistent with the
article’s stated typical values (~100 at switch, ~6,000 fully induced
average; maxima above the mean are expected). The deposited amplitude
is therefore the quantity the Kaiser-2018 conversion acts on, for
both formats. **Calibration blocker closed.**

## Lineage feasibility (demonstrated, one lane, not an outcome)

Tar `#CELL` blocks give `cell_ID`, `parent_ID`, first/last frame and
`genealogy`; frame rows give verticals + amplitude per frame.
Daughter prolongation as in `MoM_lacInduction_Lags_Estimation.Rmd`
(sum daughters after division; genealogy `B`/`T` children in the
article’s internal format, `parent_ID` chains in the deposited tar)
was implemented in a throwaway smoke test on
`20151204_switch6h_pos5_GL11` (186 segments, 5 roots, 90 mothers with
exactly 2 daughters): at the final glucose→lactose switch
(frame 520 = 1560 min at dt=3 min, per the article’s condition
durations for `switch_06h`), 8 cells were present in the lane;
7 had a finite +200-molecule crossing (lags 15–21 min, pre-switch
levels 180–410 molecules). This demonstrates the mechanics only —
one lane, no dwell comparison, no estimand. It is **not** a result.

## What a successor run must still freeze (before any outcome)

1. **Validation gate:** reproduce the published first-exposure lag
   distribution (short <50 min; long 1–3 h; 1,633 cells, 9 replicates)
   with the ported pipeline before touching dwell/priming contrasts.
2. **Author-discarded experiments:** the article pipeline discards
   dates including 20151218 (switch_08h), 20160526 (switch_12h_old),
   20180313 (switch_24h) and controls 20161021/20170108/20180615 —
   several are in the Study-106 registered experiment list. Follow
   the article discards or include them with a frozen rationale;
   either choice must be registered pre-outcome, not after seeing lags.
3. **Port details:** condition durations/switch frames per experiment
   (article `myconditions` table + assays tags), preswitch window
   (article: mean GFP at switch+60…600 s; first crossing after that
   window’s end), no-crossing → Inf/NA handling, 1-daughter-lost
   discard, first-2h discard, touch-exit discard, dt=180 s assumed
   frame interval (verify per experiment from frame counts).
4. **Estimand as registered in Study 106:** per-cell lag_200 vs
   glucose dwell gap (primed 6/8/12/16/20/24 h experiments) against
   never-primed 26 h controls, experiments as unit of inference,
   shuffled-dwell negative control; script hashed before running.

Until (1)–(4) are frozen in a successor registration, Memory remains
**blocked at pipeline porting** — calibration no longer blocks it.
