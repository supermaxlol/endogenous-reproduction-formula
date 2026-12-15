# Empirical Results 89: Integrated Model Variation — capture_contest

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272089).
Variation: capture = 0.03. Arms: full, capture_uncontested,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: contested capture beats uncontested.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4097, capture_uncontested 3.3793, shuffled 3.4007.
Survival: full 0.9923, capture_uncontested 0.9898, shuffled 0.9926.
Primary full minus capture_uncontested: +0.0304,
95% CI [+0.0253, +0.0356],
Bonferroni adjusted p = 3.32e-24;
batch BH q = 2.88e-24 (secondary view).
Shuffled control full minus shuffled: +0.0091,
95% CI [+0.0062, +0.0119],
adjusted p = 1.14e-08.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
