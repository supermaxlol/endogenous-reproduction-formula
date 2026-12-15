# Empirical Results 95: Integrated Model Variation — brake_volatility

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272095).
Variation: mismatch_coeff = 0.005. Arms: full, no_brake,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: brake beats no brake.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: not confirmed
Scores: full 3.4780, no_brake 3.4779, shuffled 3.4778.
Survival: full 0.9986, no_brake 0.9986, shuffled 0.9987.
Primary full minus no_brake: +0.0001,
95% CI [+0.0000, +0.0002],
Bonferroni adjusted p = 0.0528;
batch BH q = 0.0191 (secondary view).
Shuffled control full minus shuffled: +0.0002,
95% CI [-0.0007, +0.0011],
adjusted p = 1.

## Interpretation
Registered direction not supported in this integrated variation; reported as falsified/not confirmed, not retuned.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
