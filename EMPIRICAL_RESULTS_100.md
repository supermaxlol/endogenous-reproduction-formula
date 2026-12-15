# Empirical Results 100: Integrated Model Variation — audit_fraud

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registered before any run in Studies 28-100 batch
(SHA-256 `e5af9bac...`, PREREGISTRATION_28_100.json).
Simulation only, radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Integrated nested model (64 firms, 8 sectors, 2 regions, 1 market;
240 paired replicates, horizon 120, fresh seed 20272100).
Variation: fraud_scale = 4. Arms: full, no_audit,
shuffled control, paired streams. Outcome: mean clipped buffer dead=0 steps 30-120 net costs.
Registered prediction: full audit beats no audit.
Multiplicity: Bonferroni across 3 contrasts per study; BH FDR across batch secondaries.

## Result: confirmed
Scores: full 3.2293, no_audit 0.0767, shuffled 3.2052.
Survival: full 0.9740, no_audit 0.0000, shuffled 0.9740.
Primary full minus no_audit: +3.1526,
95% CI [+3.1058, +3.1993],
Bonferroni adjusted p = 5.01e-225;
batch BH q = 2.17e-224 (secondary view).
Shuffled control full minus shuffled: +0.0241,
95% CI [+0.0191, +0.0290],
adjusted p = 7.22e-18.

## Interpretation
Registered direction supported in this integrated variation.
Effect magnitude is a property of this calibration, including
ceiling/floor saturation where present; ordering/sign under the
registered contrast is the supported content. Simulation only.
