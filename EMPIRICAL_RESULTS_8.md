# Empirical Results 8: Measurement Validation Simulation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`99cc898d...`). 2,400 systems with true capacities in [0,1]^5,
survival generated from true capacities with demand weights rotating
between training and held-out environments. Direct measurement:
graded dose-response assays (doses 0, 0.5, 1, 2; 4 replicates),
slope estimate, independent of outcome. Hand-mapped measurement:
proxy trait correlated with capacity only through a confounder whose
sign reverses in the held-out environment, as an analogy that held
in one domain fails in another. Primary family of 4, Bonferroni;
secondary BH FDR q = 0.05, exploratory only.

## Data
Mean recovery correlation with true capacity: direct 0.990,
hand-mapped 0.076. Held-out log-likelihood per system: direct
-0.351, hand-mapped -0.363. Training log-likelihood: direct -0.433,
hand-mapped -0.466 (hand-mapping did not even win in-sample here;
survival was high in both environments, 0.82 / 0.89, limiting
discrimination — reported, not retuned). Manipulation: own-assay
shifts 0.268-0.282 for a +0.3 capacity perturbation, mean cross-assay
shift -0.00002. Dose-response slopes 0.495-0.506 (true mean capacity
0.5) for all five capacities.

## Primary verdicts (Bonferroni, family of 4)
- P1 Recovery advantage > 0.2: confirmed (effect 0.913,
  98.75% CI [0.890, 0.935], adjusted p = 0.002).
- P2 Held-out prediction advantage: confirmed (effect 0.012
  log-likelihood per system, CI [0.002, 0.023], adjusted p = 0.004).
  Small because survival saturated; direction as registered.
- P3 Manipulation specificity > 0.1: confirmed (effect 0.274,
  adjusted p < 0.001).
- P4 Dose-response all five: confirmed (adjusted p < 0.001).
Secondary: 15/15 pass BH FDR, exploratory only.

## Interpretation
In ground-truth simulation the measurement logic works exactly as
registered: direct dose-response assays recover capacities, are
specific under manipulation, and predict held-out survival better
than hand-mapped proxies whose confounder reverses. This validates
the bridge methodology's logic, not any real assay. Whether a real
measurement measures a real capacity remains an empirical question
per system, settled by the same dose-response, manipulation-check
and invariance criteria applied to real data.
