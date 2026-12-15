# Empirical Results 90: Integrated Model Variation — ownership_debt

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272090).
Variation: debt_pay = 0.45. Arms: full, debt,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: ownership beats debt.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3721, debt 2.9481, shuffled 3.3578.
Survival: full 0.9884, debt 0.8524, shuffled 0.9890.
Primary full minus debt: +0.4239,
95% CI [+0.3583, +0.4895],
Bonferroni adjusted p = 5.36e-28;
batch BH q = 5.81e-28 (secondary view).
Shuffled control full minus shuffled: +0.0142,
95% CI [+0.0109, +0.0176],
adjusted p = 1e-14.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
