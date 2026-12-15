# Empirical Results 59: Integrated Model Variation — brake_volatility

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272059).
Variation: mismatch_coeff = 0.04. Arms: full, no_brake,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: brake beats no brake.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3860, no_brake 3.3518, shuffled 3.3793.
Survival: full 0.9868, no_brake 0.9814, shuffled 0.9878.
Primary full minus no_brake: +0.0342,
95% CI [+0.0228, +0.0457],
Bonferroni adjusted p = 4.81e-08;
batch BH q = 1.6e-08 (secondary view).
Shuffled control full minus shuffled: +0.0068,
95% CI [+0.0040, +0.0095],
adjusted p = 9.36e-06.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
