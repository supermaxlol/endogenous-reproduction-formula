# Empirical Results 44: Integrated Model Variation — memory_dwell

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272044).
Variation: block = 5. Arms: full, no_memory,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: decaying memory beats no memory.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.4258, no_memory 3.4274, shuffled 3.4182.
Survival: full 0.9975, no_memory 0.9975, shuffled 0.9975.
Primary full minus no_memory: -0.0016,
95% CI [-0.0019, -0.0013],
Bonferroni adjusted p = 1.66e-19;
batch BH q = 7.39e-20 (secondary view).
Shuffled control full minus shuffled: +0.0076,
95% CI [+0.0057, +0.0095],
adjusted p = 4.57e-13.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
