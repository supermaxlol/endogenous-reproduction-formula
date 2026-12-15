# Empirical Results 99: Integrated Model Variation — sparse_five

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272099).
Variation: extra_upkeep = 0.002. Arms: full, five_separate,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: sparse beats five separate.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4051, five_separate 3.4017, shuffled 3.3936.
Survival: full 0.9941, five_separate 0.9940, shuffled 0.9939.
Primary full minus five_separate: +0.0034,
95% CI [+0.0029, +0.0039],
Bonferroni adjusted p = 3.29e-29;
batch BH q = 4.75e-29 (secondary view).
Shuffled control full minus shuffled: +0.0115,
95% CI [+0.0097, +0.0133],
adjusted p = 5.39e-28.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
