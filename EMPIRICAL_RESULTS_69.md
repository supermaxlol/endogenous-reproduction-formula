# Empirical Results 69: Integrated Model Variation — switchable_upkeep

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272069).
Variation: demand_threshold = 0.6. Arms: full, fixed_upkeep,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: switchable upkeep beats fixed.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3592, fixed_upkeep 3.3494, shuffled 3.3535.
Survival: full 0.9805, fixed_upkeep 0.9801, shuffled 0.9815.
Primary full minus fixed_upkeep: +0.0098,
95% CI [+0.0077, +0.0120],
Bonferroni adjusted p = 2.38e-16;
batch BH q = 1.06e-16 (secondary view).
Shuffled control full minus shuffled: +0.0057,
95% CI [+0.0029, +0.0086],
adjusted p = 0.000317.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
