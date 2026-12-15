# Empirical Results 82: Integrated Model Variation — skin_shock

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272082).
Variation: shock_scale = 1.5. Arms: full, no_skin,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: skin beats no skin.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 2.9876, no_skin 1.9762, shuffled 2.9844.
Survival: full 0.8727, no_skin 0.4924, shuffled 0.8758.
Primary full minus no_skin: +1.0114,
95% CI [+0.9560, +1.0667],
Bonferroni adjusted p = 1.48e-97;
batch BH q = 2.95e-97 (secondary view).
Shuffled control full minus shuffled: +0.0031,
95% CI [-0.0017, +0.0080],
adjusted p = 0.615.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
