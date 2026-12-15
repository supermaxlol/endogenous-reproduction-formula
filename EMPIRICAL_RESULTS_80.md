# Empirical Results 80: Integrated Model Variation — memory_dwell

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272080).
Variation: block = 40. Arms: full, no_memory,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: decaying memory beats no memory.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.2490, no_memory 3.2485, shuffled 3.2317.
Survival: full 0.9723, no_memory 0.9719, shuffled 0.9729.
Primary full minus no_memory: +0.0005,
95% CI [-0.0016, +0.0026],
Bonferroni adjusted p = 1;
batch BH q = 0.639 (secondary view).
Shuffled control full minus shuffled: +0.0172,
95% CI [+0.0109, +0.0236],
adjusted p = 8.49e-07.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
