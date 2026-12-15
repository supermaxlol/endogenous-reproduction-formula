# Empirical Results 37: Integrated Model Variation — upstream_temptation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272037).
Variation: tempt_prob = 0.02. Arms: full, willpower,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: upstream redesign beats willpower.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3569, willpower 3.3525, shuffled 3.3368.
Survival: full 0.9801, willpower 0.9799, shuffled 0.9793.
Primary full minus willpower: +0.0044,
95% CI [+0.0038, +0.0051],
Bonferroni adjusted p = 2.06e-31;
batch BH q = 2.75e-31 (secondary view).
Shuffled control full minus shuffled: +0.0200,
95% CI [+0.0171, +0.0230],
adjusted p = 1.45e-30.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
