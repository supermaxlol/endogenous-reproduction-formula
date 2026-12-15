# Empirical Results 47: Integrated Model Variation — brake_volatility

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272047).
Variation: mismatch_coeff = 0.02. Arms: full, no_brake,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: brake beats no brake.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.4427, no_brake 3.4419, shuffled 3.4401.
Survival: full 0.9939, no_brake 0.9945, shuffled 0.9945.
Primary full minus no_brake: +0.0008,
95% CI [-0.0001, +0.0017],
Bonferroni adjusted p = 0.222;
batch BH q = 0.0738 (secondary view).
Shuffled control full minus shuffled: +0.0026,
95% CI [+0.0006, +0.0045],
adjusted p = 0.0348.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
