# Empirical Results 94: Integrated Model Variation — skin_shock

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272094).
Variation: shock_scale = 0.5. Arms: full, no_skin,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: skin beats no skin.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4709, no_skin 3.4424, shuffled 3.4615.
Survival: full 1.0000, no_skin 0.9984, shuffled 0.9999.
Primary full minus no_skin: +0.0285,
95% CI [+0.0212, +0.0357],
Bonferroni adjusted p = 1.46e-12;
batch BH q = 7.04e-13 (secondary view).
Shuffled control full minus shuffled: +0.0094,
95% CI [+0.0081, +0.0106],
adjusted p = 1.38e-35.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
