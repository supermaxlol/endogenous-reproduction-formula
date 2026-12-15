# Empirical Results 32: Integrated Model Variation — memory_dwell

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272032).
Variation: block = 2. Arms: full, no_memory,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: decaying memory beats no memory.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.4613, no_memory 3.4616, shuffled 3.4513.
Survival: full 1.0000, no_memory 1.0000, shuffled 1.0000.
Primary full minus no_memory: -0.0002,
95% CI [-0.0003, -0.0001],
Bonferroni adjusted p = 0.000173;
batch BH q = 6.91e-05 (secondary view).
Shuffled control full minus shuffled: +0.0101,
95% CI [+0.0096, +0.0105],
adjusted p = 9.85e-118.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
