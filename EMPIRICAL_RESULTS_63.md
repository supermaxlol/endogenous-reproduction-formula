# Empirical Results 63: Integrated Model Variation — sparse_five

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272063).
Variation: extra_upkeep = 0.025. Arms: full, five_separate,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: sparse beats five separate.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3818, five_separate 3.3175, shuffled 3.3653.
Survival: full 0.9895, five_separate 0.9867, shuffled 0.9889.
Primary full minus five_separate: +0.0642,
95% CI [+0.0560, +0.0724],
Bonferroni adjusted p = 7.05e-37;
batch BH q = 7.05e-37 (secondary view).
Shuffled control full minus shuffled: +0.0165,
95% CI [+0.0138, +0.0192],
adjusted p = 1.01e-25.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
