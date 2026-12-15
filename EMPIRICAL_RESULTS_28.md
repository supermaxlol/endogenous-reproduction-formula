# Empirical Results 28: Integrated Model Variation — audit_fraud

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272028).
Variation: fraud_scale = 0.5. Arms: full, no_audit,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: full audit beats no audit.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.4208, no_audit 3.1770, shuffled 3.4095.
Survival: full 0.9960, no_audit 0.9909, shuffled 0.9962.
Primary full minus no_audit: +0.2437,
95% CI [+0.2173, +0.2702],
Bonferroni adjusted p = 4.26e-46;
batch BH q = 1.7e-45 (secondary view).
Shuffled control full minus shuffled: +0.0113,
95% CI [+0.0093, +0.0132],
adjusted p = 1.44e-23.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
