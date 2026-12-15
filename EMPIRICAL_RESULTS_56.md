# Empirical Results 56: Integrated Model Variation — memory_dwell

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272056).
Variation: block = 10. Arms: full, no_memory,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: decaying memory beats no memory.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.3601, no_memory 3.3630, shuffled 3.3486.
Survival: full 0.9850, no_memory 0.9850, shuffled 0.9850.
Primary full minus no_memory: -0.0029,
95% CI [-0.0037, -0.0020],
Bonferroni adjusted p = 7.04e-10;
batch BH q = 2.82e-10 (secondary view).
Shuffled control full minus shuffled: +0.0115,
95% CI [+0.0081, +0.0149],
adjusted p = 6.64e-10.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
