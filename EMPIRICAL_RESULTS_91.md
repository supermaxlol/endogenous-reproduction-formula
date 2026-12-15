# Empirical Results 91: Integrated Model Variation — nested_flat_global

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272091).
Variation: alpha = 0.7. Arms: full, flat,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: nested beats flat.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3920, flat 3.2863, shuffled 3.3812.
Survival: full 0.9910, flat 0.9730, shuffled 0.9914.
Primary full minus flat: +0.1057,
95% CI [+0.0851, +0.1263],
Bonferroni adjusted p = 1.38e-19;
batch BH q = 8.52e-20 (secondary view).
Shuffled control full minus shuffled: +0.0108,
95% CI [+0.0082, +0.0135],
adjusted p = 1.17e-13.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
