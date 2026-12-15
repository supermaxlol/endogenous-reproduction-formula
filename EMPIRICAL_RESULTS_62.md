# Empirical Results 62: Integrated Model Variation — reflexive_price

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272062).
Variation: price_feedback = 0.1. Arms: full, no_reflexive,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: reflexive price feedback beats none.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.3871, no_reflexive 3.4075, shuffled 3.3784.
Survival: full 0.9913, no_reflexive 0.9948, shuffled 0.9919.
Primary full minus no_reflexive: -0.0203,
95% CI [-0.0270, -0.0136],
Bonferroni adjusted p = 3.08e-08;
batch BH q = 1.12e-08 (secondary view).
Shuffled control full minus shuffled: +0.0088,
95% CI [+0.0061, +0.0114],
adjusted p = 9.83e-10.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
