# Empirical Results 85: Integrated Model Variation — upstream_temptation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272085).
Variation: tempt_prob = 0.18. Arms: full, willpower,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: upstream redesign beats willpower.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3943, willpower 3.3400, shuffled 3.3858.
Survival: full 0.9908, willpower 0.9874, shuffled 0.9905.
Primary full minus willpower: +0.0543,
95% CI [+0.0462, +0.0624],
Bonferroni adjusted p = 2.17e-29;
batch BH q = 1.24e-29 (secondary view).
Shuffled control full minus shuffled: +0.0085,
95% CI [+0.0059, +0.0111],
adjusted p = 2.04e-09.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
