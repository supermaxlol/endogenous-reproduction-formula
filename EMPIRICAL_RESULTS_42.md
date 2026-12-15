# Empirical Results 42: Integrated Model Variation — ownership_debt

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272042).
Variation: debt_pay = 0.55. Arms: full, debt,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: ownership beats debt.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4124, debt 2.7683, shuffled 3.3970.
Survival: full 0.9955, debt 0.7903, shuffled 0.9952.
Primary full minus debt: +0.6441,
95% CI [+0.5710, +0.7173],
Bonferroni adjusted p = 2.01e-43;
batch BH q = 4.01e-43 (secondary view).
Shuffled control full minus shuffled: +0.0154,
95% CI [+0.0129, +0.0179],
adjusted p = 1.81e-26.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
