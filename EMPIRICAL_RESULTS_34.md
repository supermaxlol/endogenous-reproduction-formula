# Empirical Results 34: Integrated Model Variation — skin_shock

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272034).
Variation: shock_scale = 0.7. Arms: full, no_skin,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: skin beats no skin.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4517, no_skin 3.3318, shuffled 3.4442.
Survival: full 0.9991, no_skin 0.9745, shuffled 0.9991.
Primary full minus no_skin: +0.1199,
95% CI [+0.0910, +0.1489],
Bonferroni adjusted p = 7.04e-14;
batch BH q = 3.13e-14 (secondary view).
Shuffled control full minus shuffled: +0.0075,
95% CI [+0.0054, +0.0096],
adjusted p = 1.16e-10.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
