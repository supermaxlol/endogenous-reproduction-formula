# Empirical Results 33: Integrated Model Variation — switchable_upkeep

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272033).
Variation: demand_threshold = 1.2. Arms: full, fixed_upkeep,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: switchable upkeep beats fixed.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3964, fixed_upkeep 3.3770, shuffled 3.3832.
Survival: full 0.9926, fixed_upkeep 0.9922, shuffled 0.9917.
Primary full minus fixed_upkeep: +0.0195,
95% CI [+0.0155, +0.0235],
Bonferroni adjusted p = 3.66e-18;
batch BH q = 2.09e-18 (secondary view).
Shuffled control full minus shuffled: +0.0132,
95% CI [+0.0104, +0.0161],
adjusted p = 1.12e-16.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
