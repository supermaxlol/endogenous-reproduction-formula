# Empirical Results 58: Integrated Model Variation — skin_shock

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272058).
Variation: shock_scale = 1.1. Arms: full, no_skin,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: skin beats no skin.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3295, no_skin 2.6759, shuffled 3.3038.
Survival: full 0.9783, no_skin 0.7664, shuffled 0.9770.
Primary full minus no_skin: +0.6537,
95% CI [+0.5819, +0.7254],
Bonferroni adjusted p = 2.17e-45;
batch BH q = 2.89e-45 (secondary view).
Shuffled control full minus shuffled: +0.0257,
95% CI [+0.0215, +0.0299],
adjusted p = 2.34e-25.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
