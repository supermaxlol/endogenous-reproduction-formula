# Empirical Results 81: Integrated Model Variation — switchable_upkeep

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272081).
Variation: demand_threshold = 0.4. Arms: full, fixed_upkeep,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: switchable upkeep beats fixed.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3905, fixed_upkeep 3.3832, shuffled 3.3792.
Survival: full 0.9922, fixed_upkeep 0.9919, shuffled 0.9926.
Primary full minus fixed_upkeep: +0.0073,
95% CI [+0.0055, +0.0090],
Bonferroni adjusted p = 4.2e-14;
batch BH q = 1.68e-14 (secondary view).
Shuffled control full minus shuffled: +0.0113,
95% CI [+0.0080, +0.0146],
adjusted p = 5.15e-10.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
