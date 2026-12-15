# Empirical Results 41: Integrated Model Variation — capture_contest

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272041).
Variation: capture = 0.04. Arms: full, capture_uncontested,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: contested capture beats uncontested.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3978, capture_uncontested 3.3535, shuffled 3.3841.
Survival: full 0.9897, capture_uncontested 0.9873, shuffled 0.9903.
Primary full minus capture_uncontested: +0.0443,
95% CI [+0.0378, +0.0509],
Bonferroni adjusted p = 2.8e-30;
batch BH q = 2.8e-30 (secondary view).
Shuffled control full minus shuffled: +0.0137,
95% CI [+0.0114, +0.0160],
adjusted p = 6.61e-25.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
