# Empirical Results 29: Integrated Model Variation — capture_contest

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272029).
Variation: capture = 0.02. Arms: full, capture_uncontested,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: contested capture beats uncontested.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3915, capture_uncontested 3.3735, shuffled 3.3811.
Survival: full 0.9885, capture_uncontested 0.9876, shuffled 0.9894.
Primary full minus capture_uncontested: +0.0180,
95% CI [+0.0150, +0.0210],
Bonferroni adjusted p = 6.24e-25;
batch BH q = 6.24e-25 (secondary view).
Shuffled control full minus shuffled: +0.0103,
95% CI [+0.0076, +0.0131],
adjusted p = 7.22e-12.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
