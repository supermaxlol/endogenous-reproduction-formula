# Memory lag_200 pipeline — validation against the published first-exposure distribution

Date: 2026-12-16. Companion to `REAL_MEASUREMENT_MEMORY_CALIBRATION.md`
(calibration gate closed there). This validates the ported lag_200
`*mechanism*` only; no dwell/priming estimand was computed.

## Port

Script: `eoir-data/scripts/memory_lag200_validation.py` (stdlib Python),
a port of `MoM_lacInduction_Lags_Estimation.Rmd` lag_200 logic:
first lactose switch per `switch_*h` condition (article durations;
first glucose phase 360 min = frame 120 at dt=180 s for all of them);
cells present at the switch; trace prolonged by summing the two
daughters after division (one generation, article-style; a single
lost daughter ends the trace); pre-switch GFP = mean calibrated
molecules over frames switch+1…+3 (article window +60…600 s);
lag_200 = first frame after that window exceeding pre-switch + 200
molecules, in minutes; no crossing by lactose-phase end →
Inf if the trace reaches phase end, else NA (article rule).
Calibration: `gfp = (fluo − 422.8·length_um) × 0.1444`,
`length_um = (vertical_botom − vertical_top) × 0.065` (see calibration doc).
Validation population replicates the article’s Native.Rmd filter:
conditions matching `^switch_[0-9]+h$`, `switch_idx == 1`,
dates not in the article’s `discarded_dates`
(20151218 and 20180313 excluded here; 7 experiment-dates remain).

## Results vs published (n = 1,633 cells; short-lag fraction ≈ 0.3)

| Variant | n (finite + Inf) | Finite | Short (<50 min) | Short share |
|---|---:|---:|---:|---:|
| Core port, no touch-exit discard | **1,725** | 1,525 | 466 | 0.270 |
| Touch-exit by coordinate (vngMoM `which_touch_exit` + progeny) | 1,238 | 1,121 | 314 | 0.254 |
| Touch-exit as exit-ended segments + progeny | 1,204 | 1,059 | 330 | 0.274 |

Per-date (core variant): 20151204 switch_06h 239 (63 short);
20180206 switch_08h 237 (81); 20180207 switch_12h 239 (49);
20180216 switch_12h 230 (62); 20160912 switch_16h 287 (84);
20161014 switch_20h 256 (56); 20161007 switch_24h 237 (71).

Finite-lag distribution (core): min 18, q25 42, **median 66**, q75 87,
max 222 min; bins <50 min: 466, 50–60: 122, 60–180: 919, >180: 18;
plus 45 Inf (reached lactose-phase end without +200 crossing).
The 50–60 min dip between the <50 mass and the 60–180 mass reproduces
the published bimodality (short <50 min; long 1–3 h).

## Judgment

**Core pipeline validated.** Without any touch-exit discard it
reproduces the published population size within +5.6% (1,725 vs 1,633),
the short-lag share within 0.03 (0.27 vs ≈0.30 as tabulated in the
article’s FLIM comparison), and the bimodal shape. Both touch-exit
implementations tried here *overshoot* (1,238 / 1,204): the
`which_touch_exit` definition recovered from the lab’s later package
(`nimwegenLab/vngMoM`, `vertical_top < 4µm/dl`, progeny-flagged) does
not transfer literally to the deposited coordinates — the article’s
own `parse_frames_stats` transform is not in the deposited code.
The residual +92 cells in the core variant are plausibly the article’s
touch-exit removals under its internal transform, but that is not
demonstrated. This is recorded as the one unresolved porting deviation.

## Frozen choice required for the successor (dwell) registration

Pre-outcome, pick and justify one touch handling, e.g.:
(i) core port without touch-exit discard (deviation documented,
count inflation +5.6% on validation), or
(ii) obtain/recover the article’s exact discard_top semantics first.
Also freeze: author-discarded dates excluded (as here, following the
article), one-generation prolongation, Inf/NA rule above, and the
dwell estimand (lag_200 at the *final* glucose→lactose switch of
switch_*h conditions vs glucose dwell duration, never-primed
`switch_late` controls, experiments as unit). Only then hash the
successor script and run it once. Withdrawn memory-benefit claim
remains withdrawn regardless of bridge outcome.
