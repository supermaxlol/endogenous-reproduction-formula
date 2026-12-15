# Empirical Results 66: Integrated Model Variation — ownership_debt

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272066).
Variation: debt_pay = 0.65. Arms: full, debt,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: ownership beats debt.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3656, debt 2.1900, shuffled 3.3500.
Survival: full 0.9840, debt 0.6068, shuffled 0.9838.
Primary full minus debt: +1.1756,
95% CI [+1.0792, +1.2720],
Bonferroni adjusted p = 8e-65;
batch BH q = 1.07e-64 (secondary view).
Shuffled control full minus shuffled: +0.0156,
95% CI [+0.0129, +0.0183],
adjusted p = 1.45e-23.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
