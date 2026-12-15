# Empirical Results 98: Integrated Model Variation — reflexive_price

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272098).
Variation: price_feedback = 0.5. Arms: full, no_reflexive,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: reflexive price feedback beats none.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.2557, no_reflexive 3.4030, shuffled 3.2387.
Survival: full 0.9577, no_reflexive 0.9896, shuffled 0.9566.
Primary full minus no_reflexive: -0.1473,
95% CI [-0.1810, -0.1136],
Bonferroni adjusted p = 4.08e-15;
batch BH q = 2.21e-15 (secondary view).
Shuffled control full minus shuffled: +0.0170,
95% CI [+0.0117, +0.0224],
adjusted p = 5.84e-09.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
