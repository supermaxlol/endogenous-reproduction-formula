# Empirical Results 77: Integrated Model Variation — capture_contest

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272077).
Variation: capture = 0.12. Arms: full, capture_uncontested,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: contested capture beats uncontested.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3423, capture_uncontested 2.8413, shuffled 3.3272.
Survival: full 0.9799, capture_uncontested 0.9450, shuffled 0.9802.
Primary full minus capture_uncontested: +0.5010,
95% CI [+0.4586, +0.5433],
Bonferroni adjusted p = 1.2e-62;
batch BH q = 1.2e-62 (secondary view).
Shuffled control full minus shuffled: +0.0151,
95% CI [+0.0121, +0.0180],
adjusted p = 2.13e-19.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
