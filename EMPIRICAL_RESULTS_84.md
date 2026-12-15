# Empirical Results 84: Integrated Model Variation — spotlight_noise

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272084).
Variation: noise_sd = 1.1. Arms: full, no_spotlight,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: spotlight beats no spotlight.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3952, no_spotlight 3.3801, shuffled 3.3832.
Survival: full 0.9922, no_spotlight 0.9921, shuffled 0.9922.
Primary full minus no_spotlight: +0.0151,
95% CI [+0.0121, +0.0181],
Bonferroni adjusted p = 8.76e-19;
batch BH q = 3.89e-19 (secondary view).
Shuffled control full minus shuffled: +0.0120,
95% CI [+0.0090, +0.0151],
adjusted p = 1.13e-12.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
