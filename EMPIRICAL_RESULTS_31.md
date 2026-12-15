# Empirical Results 31: Integrated Model Variation — nested_flat_global

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272031).
Variation: alpha = 0. Arms: full, flat,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: nested beats flat.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4091, flat 3.3965, shuffled 3.3942.
Survival: full 0.9963, flat 0.9947, shuffled 0.9964.
Primary full minus flat: +0.0126,
95% CI [+0.0097, +0.0155],
Bonferroni adjusted p = 4.91e-15;
batch BH q = 2.46e-15 (secondary view).
Shuffled control full minus shuffled: +0.0149,
95% CI [+0.0131, +0.0167],
adjusted p = 5.7e-40.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
