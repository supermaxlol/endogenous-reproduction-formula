# Empirical Results 78: Integrated Model Variation — ownership_debt

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272078).
Variation: debt_pay = 0.7. Arms: full, debt,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: ownership beats debt.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3886, debt 1.9728, shuffled 3.3756.
Survival: full 0.9913, debt 0.5210, shuffled 0.9909.
Primary full minus debt: +1.4159,
95% CI [+1.3104, +1.5213],
Bonferroni adjusted p = 4.24e-72;
batch BH q = 5.65e-72 (secondary view).
Shuffled control full minus shuffled: +0.0131,
95% CI [+0.0101, +0.0161],
adjusted p = 2.69e-15.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
