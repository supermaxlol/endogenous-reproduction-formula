# Empirical Results 60: Integrated Model Variation — spotlight_noise

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272060).
Variation: noise_sd = 0.5. Arms: full, no_spotlight,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: spotlight beats no spotlight.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3950, no_spotlight 3.3894, shuffled 3.3800.
Survival: full 0.9924, no_spotlight 0.9920, shuffled 0.9917.
Primary full minus no_spotlight: +0.0056,
95% CI [+0.0043, +0.0070],
Bonferroni adjusted p = 4.16e-14;
batch BH q = 1.85e-14 (secondary view).
Shuffled control full minus shuffled: +0.0150,
95% CI [+0.0121, +0.0179],
adjusted p = 3.44e-20.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
