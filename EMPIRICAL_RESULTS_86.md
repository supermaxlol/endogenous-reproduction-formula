# Empirical Results 86: Integrated Model Variation — reflexive_price

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272086).
Variation: price_feedback = 0.35. Arms: full, no_reflexive,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: reflexive price feedback beats none.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.3186, no_reflexive 3.4068, shuffled 3.3054.
Survival: full 0.9804, no_reflexive 0.9956, shuffled 0.9812.
Primary full minus no_reflexive: -0.0882,
95% CI [-0.1095, -0.0669],
Bonferroni adjusted p = 7.5e-14;
batch BH q = 2.73e-14 (secondary view).
Shuffled control full minus shuffled: +0.0132,
95% CI [+0.0092, +0.0173],
adjusted p = 2.04e-09.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
