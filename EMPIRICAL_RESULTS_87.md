# Empirical Results 87: Integrated Model Variation — sparse_five

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272087).
Variation: extra_upkeep = 0.06. Arms: full, five_separate,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: sparse beats five separate.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3816, five_separate 3.1247, shuffled 3.3705.
Survival: full 0.9847, five_separate 0.9704, shuffled 0.9855.
Primary full minus five_separate: +0.2569,
95% CI [+0.2197, +0.2941],
Bonferroni adjusted p = 6.12e-31;
batch BH q = 4.08e-31 (secondary view).
Shuffled control full minus shuffled: +0.0111,
95% CI [+0.0087, +0.0134],
adjusted p = 4.49e-17.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
