# Empirical Results 12: Gradient Complexity Sweep

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`a6686b4e...`). Five-capacity model with redesigned memory and
switchable upkeep, 800 paired seeds, horizon 250, complexity
c in {0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0} jointly scaling
disturbance, shocks, bias flips, delay (from c >= 1.5), and
scarcity. Architectures full five, sparse Skin+Spotlight+Brake,
merged memory-watcher, generalist, resource-only, and five
leave-one-out removals. Primary family of 5, Bonferroni;
secondary BH FDR, exploratory only.

## Data
- Full-five survival: 1.000 at c = 0 and 0.5, then 0.000 from
  c = 1.0 onward. Sparse survival: 1.000, 1.000, 1.000, 0.999,
  0.989, 0.979, 0.806 across the same sweep.
- P1 not confirmed as registered: survival did collapse with
  complexity descriptively, but per-seed slopes had zero variance
  (every seed identical at each c for full five), so the
  registered slope test returned p = 1. Reported, not rescued.
- P2 falsified: slope of (full - sparse) against c is -0.312,
  95% CI [-0.318, -0.306]. Complexity made separate capacities
  pay less, not more; sparse dominance grew.
- P3 not confirmed: slope of (full - merged) is 0.000; merged
  collapsed with full from c = 1.0.
- P4 confirmed: Brake leave-one-out slope +0.071 per unit c,
  Bonferroni-adjusted p < 0.001 (zero-variance slope; read as
  exact pattern, not sampling precision).
- P5 falsified: at c = 3, full - sparse = -0.806,
  95% CI [-0.834, -0.779].
- Leave-one-out pattern identifies the collapse mechanism:
  no-memory survives to c = 2.0 (0.975) where full dies;
  no-watcher likewise (0.917 at c = 2.0). Memory under bias
  flips is the liability, consistent with Studies 5-7.
- Secondary: 18/67 contrasts pass BH FDR, exploratory only.

## Verdict
The registered hypothesis is falsified in this model: rising
gradient/environment complexity did not make five separate
capacities pay. It exposed the harmful capacity. Sparse
Skin+Spotlight+Brake dominated at every discriminating
complexity, and the full architecture collapsed outright once
bias flips reached moderate complexity.

## Interpretation
Complexity is not a generic argument for more organs. It is a
selection pressure that rewards load-bearing capacities (Brake,
Skin, Spotlight) and punishes mis-specified ones (Memory as
implemented) harder. Any future complexity claim must specify
which demand rises and which capacity answers it, with the
memory mechanism redesigned first.
