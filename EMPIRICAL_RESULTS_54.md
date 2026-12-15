# Empirical Results 54: Integrated Model Variation — ownership_debt

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272054).
Variation: debt_pay = 0.6. Arms: full, debt,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: ownership beats debt.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3818, debt 2.4666, shuffled 3.3696.
Survival: full 0.9863, debt 0.7073, shuffled 0.9863.
Primary full minus debt: +0.9152,
95% CI [+0.8207, +1.0096],
Bonferroni adjusted p = 3.65e-49;
batch BH q = 7.31e-49 (secondary view).
Shuffled control full minus shuffled: +0.0122,
95% CI [+0.0087, +0.0156],
adjusted p = 2.1e-10.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
