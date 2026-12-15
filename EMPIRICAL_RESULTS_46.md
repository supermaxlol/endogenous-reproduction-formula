# Empirical Results 46: Integrated Model Variation — skin_shock

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272046).
Variation: shock_scale = 0.9. Arms: full, no_skin,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: skin beats no skin.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4049, no_skin 3.0335, shuffled 3.3947.
Survival: full 0.9939, no_skin 0.8956, shuffled 0.9943.
Primary full minus no_skin: +0.3713,
95% CI [+0.3149, +0.4278],
Bonferroni adjusted p = 1.02e-28;
batch BH q = 6.79e-29 (secondary view).
Shuffled control full minus shuffled: +0.0102,
95% CI [+0.0080, +0.0124],
adjusted p = 4.6e-17.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
