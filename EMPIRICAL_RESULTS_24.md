# Empirical Results 24: Economic Nested Layers, Ownership vs Debt, Global-Shock Crossover

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registration hashed before the run (SHA-256 `4d0c01af...`).
Simulation only, run in radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
400 paired replicates, horizon 200, shared streams, seed base
20271224. 64 firms, 8 sectors, 2 regions, 1 market. Global share
of shock variance a swept 0 to 1 in steps of 0.1. Income
y = 1 + 0.5*(sqrt(1-a)*local + sqrt(a)*global + sector offset).
Debt pays fixed 0.80 per step; ownership pays 0.85*max(y,0)
(state-contingent, higher expected payment). Upkeep 0.10, buffer
starts 1.2, capped 2.5, death absorbing below 0. Architecture:
reporting/estimate channel as in Study 23 (sparse sector sensors,
dropout, layer states) plus risk-sharing transfers, flat ring vs
nested sector/region/market at equal total coupling, shuffled and
layer-ablation controls. Outcome: mean clipped buffer (dead = 0),
steps 50-200. Full design in the pre-registration.

Disclosure: a first partial run was stopped when the flat transfer
was found to drag on dead neighbours, contrary to the registered
alive-only transfer channel; the implementation was corrected to
match the registration and the study rerun in full with identical
design and seed. No parameters were changed.

## Result: 2 of 5 primaries confirmed; crossover falsified, debt floor
Score (mean buffer) under the nested stack, ownership vs debt:
a=0: 1.681 vs 0.232; a=0.5: 1.630 vs 0.214; a=1: 1.534 vs 0.163.
D(a) = ownership - debt fell slightly across the sweep, from
+1.449 at a=0 to +1.371 at a=1 (slope -0.076). Debt survival at
a=1 was 0.014 under the stack and 0.015 under flat: the debt arm
sat on the floor at every sweep value, so no crossover could
appear. The buffer cap (upside truncated at 2.5, downside death)
plus retained-income variance under fixed payment overwhelmed
debt's mean-drift advantage even where pooling diversifies local
shocks. This calibration defect is reported, not retuned.

- P1 endpoint reversal: NOT confirmed. D(0) = +1.449 (ownership
  already ahead at purely local shocks), D(1) = +1.371.
- P2 monotone slope: NOT confirmed, wrong direction
  (slope -0.076, 95% CI [-0.141, -0.010]).
- P3 crossover in [0.1, 0.7]: NOT confirmed. No sign change;
  crossover estimate null.
- P4 architecture at a=1, ownership: CONFIRMED. Stack 1.534 beat
  flat 1.361 by 0.172 and shuffled 1.491 by 0.042 (Bonferroni
  adjusted p < 0.001 both legs). The Study 23 nested-over-flat
  signature at the global end reproduced in economic dress.
- P5 ablation at a=1, ownership: CONFIRMED. Removing sector,
  region, or market hurt by 0.071, 0.134, and 0.060 respectively
  (adjusted p < 0.001; ablations at lower total coupling,
  disclosed). Every layer load-bearing.
- Secondary BH FDR: 38 of 59 contrasts passed, exploratory.
  Ownership survival at a=1: stack 0.607, shuffled 0.594,
  flat 0.517, isolated 0.450. Debt flat marginally beat debt
  stack at every a (e.g. 0.168 vs 0.163 at a=1), consistent with
  architecture mattering little once an arm is on the floor.

## Interpretation
The registered crossover claim is falsified as implemented:
state-contingent ownership dominated fixed-payment debt at every
global share, and its advantage narrowed rather than widened as
shocks became common, because the debt arm collapsed everywhere
rather than only under global shocks. This does not establish
ownership superiority in general; it shows this parameterisation
(cap, payment levels, horizon) put debt outside its viability
kernel at all a, so the sweep measured floor distance, not a
crossover. The architecture signature did reproduce: nested
layers beat flat and shuffled at the global end and every layer
ablation hurt, extending Studies 22-23. Any recalibrated
ownership-vs-debt crossover test (debt viable at low a by
construction check, e.g. lower fixed payment or higher cap)
needs a new pre-registration and fresh seed. Simulation only.
