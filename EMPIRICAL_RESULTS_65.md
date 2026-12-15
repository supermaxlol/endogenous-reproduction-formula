# Empirical Results 65: Integrated Model Variation — capture_contest

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272065).
Variation: capture = 0.09. Arms: full, capture_uncontested,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: contested capture beats uncontested.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3871, capture_uncontested 3.1570, shuffled 3.3723.
Survival: full 0.9907, capture_uncontested 0.9810, shuffled 0.9910.
Primary full minus capture_uncontested: +0.2301,
95% CI [+0.2024, +0.2578],
Bonferroni adjusted p = 4.09e-40;
batch BH q = 4.09e-40 (secondary view).
Shuffled control full minus shuffled: +0.0148,
95% CI [+0.0118, +0.0178],
adjusted p = 2.17e-18.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
