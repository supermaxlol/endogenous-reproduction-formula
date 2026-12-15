# Empirical Results 68: Integrated Model Variation — memory_dwell

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272068).
Variation: block = 20. Arms: full, no_memory,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: decaying memory beats no memory.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.3392, no_memory 3.3418, shuffled 3.3217.
Survival: full 0.9809, no_memory 0.9809, shuffled 0.9813.
Primary full minus no_memory: -0.0026,
95% CI [-0.0040, -0.0012],
Bonferroni adjusted p = 0.000714;
batch BH q = 0.000238 (secondary view).
Shuffled control full minus shuffled: +0.0175,
95% CI [+0.0132, +0.0219],
adjusted p = 3.56e-13.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
