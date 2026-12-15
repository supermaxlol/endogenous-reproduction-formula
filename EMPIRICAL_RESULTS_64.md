# Empirical Results 64: Integrated Model Variation — audit_fraud

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272064).
Variation: fraud_scale = 2. Arms: full, no_audit,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: full audit beats no audit.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3536, no_audit 0.6584, shuffled 3.3375.
Survival: full 0.9842, no_audit 0.0000, shuffled 0.9835.
Primary full minus no_audit: +2.6952,
95% CI [+2.6564, +2.7341],
Bonferroni adjusted p = 7.98e-228;
batch BH q = 3.19e-227 (secondary view).
Shuffled control full minus shuffled: +0.0161,
95% CI [+0.0124, +0.0198],
adjusted p = 4.78e-15.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
