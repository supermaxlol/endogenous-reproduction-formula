# Empirical Results 92: Integrated Model Variation — memory_dwell

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272092).
Variation: block = 60. Arms: full, no_memory,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: decaying memory beats no memory.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.2664, no_memory 3.2661, shuffled 3.2482.
Survival: full 0.9750, no_memory 0.9740, shuffled 0.9748.
Primary full minus no_memory: +0.0004,
95% CI [-0.0017, +0.0024],
Bonferroni adjusted p = 1;
batch BH q = 0.735 (secondary view).
Shuffled control full minus shuffled: +0.0183,
95% CI [+0.0119, +0.0247],
adjusted p = 2.09e-07.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
