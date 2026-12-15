# Empirical Results 67: Integrated Model Variation — nested_flat_global

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272067).
Variation: alpha = 0.35. Arms: full, flat,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: nested beats flat.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4065, flat 3.3509, shuffled 3.3924.
Survival: full 0.9944, flat 0.9868, shuffled 0.9941.
Primary full minus flat: +0.0556,
95% CI [+0.0474, +0.0638],
Bonferroni adjusted p = 6.27e-30;
batch BH q = 3.58e-30 (secondary view).
Shuffled control full minus shuffled: +0.0141,
95% CI [+0.0119, +0.0162],
adjusted p = 2.08e-29.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
