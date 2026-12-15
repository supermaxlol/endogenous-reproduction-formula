# Empirical Results 49: Integrated Model Variation — upstream_temptation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272049).
Variation: tempt_prob = 0.05. Arms: full, willpower,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: upstream redesign beats willpower.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3811, willpower 3.3677, shuffled 3.3700.
Survival: full 0.9897, willpower 0.9892, shuffled 0.9904.
Primary full minus willpower: +0.0135,
95% CI [+0.0116, +0.0153],
Bonferroni adjusted p = 1.99e-33;
batch BH q = 2.65e-33 (secondary view).
Shuffled control full minus shuffled: +0.0111,
95% CI [+0.0087, +0.0135],
adjusted p = 9.86e-17.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
