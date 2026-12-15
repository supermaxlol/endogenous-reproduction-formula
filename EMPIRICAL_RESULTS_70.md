# Empirical Results 70: Integrated Model Variation — skin_shock

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272070).
Variation: shock_scale = 1.3. Arms: full, no_skin,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: skin beats no skin.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.1888, no_skin 2.3309, shuffled 3.1822.
Survival: full 0.9414, no_skin 0.6411, shuffled 0.9441.
Primary full minus no_skin: +0.8579,
95% CI [+0.7887, +0.9272],
Bonferroni adjusted p = 5.14e-66;
batch BH q = 1.03e-65 (secondary view).
Shuffled control full minus shuffled: +0.0066,
95% CI [+0.0028, +0.0103],
adjusted p = 0.00192.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
