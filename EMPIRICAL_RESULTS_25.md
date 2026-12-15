# Empirical Results 25: Recalibrated Debt-Viable Ownership Crossover

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registration hashed before the run (SHA-256 `07a24bca...`).
Simulation only, run in radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Recalibration of Study 24 with fresh seed 20271225, parameters
chosen analytically before running, no pilot: debt pays fixed 0.65
per step (was 0.80), ownership pays 0.80*max(y,0) (was 0.85),
buffer cap 3.5 (was 2.5). Mean retained drift about +0.25/step
under debt versus +0.10 under ownership; retained standard
deviation 0.50 versus about 0.10. Otherwise identical: 400 paired
replicates, horizon 200, 64 firms, 8 sectors, 2 regions, 1 market,
global shock-variance share a swept 0 to 1, reporting plus
risk-sharing channels, flat vs nested at equal total coupling,
shuffled and ablation controls. Outcome mean clipped buffer
(dead = 0), steps 50-200.

## Result: 2 of 5 primaries confirmed; crossover still falsified
Stack score ownership vs debt: a=0: 2.960 vs 1.120; a=0.5: 2.859
vs 0.938; a=1: 2.598 vs 0.618. D(a) rose from +1.840 to +1.981
(slope +0.137), the registered direction, but ownership was ahead
at every a, so no crossover. Debt survival under stack was 0.204
at a=0 and 0.069 at a=1: recalibration raised debt survival
roughly tenfold at a=1 versus Study 24 (0.014) but debt was still
not viable enough at low a for its mean advantage to win. Ten-step
correlated shock blocks plus absorbing death overwhelm positive
drift at this buffer scale; ownership sat near the cap (survival
0.852 at a=0, 0.723 at a=1).

- P1 endpoint reversal: NOT confirmed. D(0) = +1.840, D(1) = +1.981.
- P2 monotone slope: CONFIRMED. Slope +0.137, Bonferroni adjusted
  p = 0.008. Ownership advantage widens as shocks become common,
  as registered, from a positive base.
- P3 crossover in [0.1,0.7]: NOT confirmed. No sign change.
- P4 architecture at a=1 ownership: NOT confirmed as registered.
  Stack beat flat by 0.229 (adjusted p < 0.001) but beat shuffled
  by only 0.009 (adjusted p = 0.61); shuffled survival 0.732
  marginally exceeded stack 0.723. Locality leg failed this seed.
- P5 ablation at a=1 ownership: CONFIRMED. Removing sector,
  region, market hurt by 0.080, 0.105, 0.042 (adjusted p < 0.001;
  lower total coupling, disclosed).
- Secondary BH FDR: 52 of 59 contrasts passed, exploratory.

## Interpretation
The crossover claim is falsified again as implemented: even with
debt drift more than double ownership drift, fixed-payment
retained variance under correlated blocks kills most debt firms
before drift accumulates, at all a. The widening slope supports
the mechanism's direction (common shocks hurt debt relatively
more) without the ordering reversal. This does not establish
ownership superiority in general; it shows the viability kernel
for debt in this parameter family is far smaller than analytic
drift alone suggests, because absorbing death plus block-correlated
variance, not mean drift, sets the boundary. A further test would
need debt viable by construction check (e.g. much larger starting
buffer or shorter shock blocks) under new pre-registration and
fresh seed, not retuning. Simulation only.
