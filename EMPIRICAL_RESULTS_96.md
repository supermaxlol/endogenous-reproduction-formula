# Empirical Results 96: Integrated Model Variation — spotlight_noise

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272096).
Variation: noise_sd = 0.05. Arms: full, no_spotlight,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: spotlight beats no spotlight.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3915, no_spotlight 3.3901, shuffled 3.3826.
Survival: full 0.9917, no_spotlight 0.9917, shuffled 0.9922.
Primary full minus no_spotlight: +0.0014,
95% CI [+0.0009, +0.0019],
Bonferroni adjusted p = 2.93e-07;
batch BH q = 1.15e-07 (secondary view).
Shuffled control full minus shuffled: +0.0090,
95% CI [+0.0064, +0.0115],
adjusted p = 1.09e-10.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
