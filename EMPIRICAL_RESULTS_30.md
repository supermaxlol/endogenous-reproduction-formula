# Empirical Results 30: Integrated Model Variation — ownership_debt

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272030).
Variation: debt_pay = 0.5. Arms: full, debt,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: ownership beats debt.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3712, debt 2.8447, shuffled 3.3567.
Survival: full 0.9850, debt 0.8186, shuffled 0.9842.
Primary full minus debt: +0.5264,
95% CI [+0.4561, +0.5968],
Bonferroni adjusted p = 1.04e-34;
batch BH q = 2.07e-34 (secondary view).
Shuffled control full minus shuffled: +0.0144,
95% CI [+0.0118, +0.0171],
adjusted p = 1.35e-21.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
