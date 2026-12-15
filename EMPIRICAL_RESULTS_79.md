# Empirical Results 79: Integrated Model Variation — nested_flat_global

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272079).
Variation: alpha = 0.5. Arms: full, flat,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: nested beats flat.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4045, flat 3.3360, shuffled 3.3831.
Survival: full 0.9943, flat 0.9851, shuffled 0.9934.
Primary full minus flat: +0.0685,
95% CI [+0.0574, +0.0797],
Bonferroni adjusted p = 7e-26;
batch BH q = 3.5e-26 (secondary view).
Shuffled control full minus shuffled: +0.0214,
95% CI [+0.0185, +0.0242],
adjusted p = 1.39e-34.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
