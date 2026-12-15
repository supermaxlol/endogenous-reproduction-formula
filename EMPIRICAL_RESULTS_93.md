# Empirical Results 93: Integrated Model Variation — switchable_upkeep

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272093).
Variation: demand_threshold = 1.4. Arms: full, fixed_upkeep,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: switchable upkeep beats fixed.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3891, fixed_upkeep 3.3614, shuffled 3.3765.
Survival: full 0.9911, fixed_upkeep 0.9906, shuffled 0.9908.
Primary full minus fixed_upkeep: +0.0277,
95% CI [+0.0225, +0.0328],
Bonferroni adjusted p = 4.74e-21;
batch BH q = 3.42e-21 (secondary view).
Shuffled control full minus shuffled: +0.0127,
95% CI [+0.0095, +0.0158],
adjusted p = 6.73e-13.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
