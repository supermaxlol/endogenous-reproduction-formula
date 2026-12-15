# Empirical Results 52: Integrated Model Variation — audit_fraud

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272052).
Variation: fraud_scale = 1.5. Arms: full, no_audit,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: full audit beats no audit.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.3575, no_audit 1.1202, shuffled 3.3368.
Survival: full 0.9839, no_audit 0.0000, shuffled 0.9831.
Primary full minus no_audit: +2.2373,
95% CI [+2.1828, +2.2918],
Bonferroni adjusted p = 1.36e-174;
batch BH q = 5.43e-174 (secondary view).
Shuffled control full minus shuffled: +0.0207,
95% CI [+0.0174, +0.0240],
adjusted p = 3.95e-27.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
