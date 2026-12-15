# Empirical Results 13: Economic Regime Kernel Comparison

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Computation only. No real-economy claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`75e44710...`). Viability kernel by predecessor iteration
V_{n+1} = V_n intersect Pre(V_n), 60 iterations, grid capital
[2, 20] x buffer [0, 10] (41 x 41), worst-case output states,
regimes calibrated to equal retained surplus at baseline:
state-contingent ownership, fixed-service debt, wage dependence.
Scenarios stable, volatile, automation, high maintenance;
27 sensitivity cells (share, consumption floor, depreciation).
Primary family of 5, Bonferroni; secondary BH FDR, exploratory.

## Data
Median kernel size (fraction of grid):
- Stable: ownership 1.000, debt 0.983, wage 1.000.
- Volatile: ownership 0.999, debt 0.000, wage 1.000.
- Automation: ownership 0.999, debt 0.000, wage 0.000.
- High maintenance: ownership 0.999, debt 0.000, wage 1.000.
- P1 confirmed: volatile ownership kernel exceeds debt in 27/27
  sensitivity cells, median difference 0.999, Bonferroni-adjusted
  p < 0.001.
- P2 confirmed: automation ownership exceeds wage in 26/26
  non-tied cells, median difference 0.999, adjusted p < 0.001.
- P3 falsified: stable debt does not match or exceed ownership;
  median difference -0.017, debt smaller in 27/27 cells. The
  no-general-ranking expectation fails in this model: ownership
  weakly dominates debt even when output is stable.
- P4 not confirmed as registered: volatile minimum buffer at
  K = 10 is 0.0 ownership vs 3.5 debt where both kernels exist,
  but only 6 cells have both, Bonferroni-adjusted p = 0.156.
  Direction as predicted, power insufficient, reported failed.
- P5 falsified: high maintenance does not shrink every kernel;
  median sizes are unchanged from volatile in all regimes
  (saturation: kernels pinned at 0 or 1).
- Secondary: 11/24 contrasts pass BH FDR, exploratory only.

## Verdict
State-contingency kernel advantage is supported in direction and
ordering: fixed obligations empty the volatile kernel, wage
dependence empties it under automation, ownership retains it.
But magnitudes are not credible as quantities: kernels saturate
at 0.999-1.000 or 0.000, so this computation discriminates
ordering, not size. The stable-regime flip that would establish
no general ranking did not occur.

## Interpretation
Obligation rigidity is a kernel property: what must be paid in
the bad state decides which states can reproduce. That is the
mechanism the theory names, visible here in extreme form. A
finer grid, interior consumption choice, and non-saturating
parameters are needed before kernel sizes can be compared as
numbers; regime ordering under volatility and automation is
the only claim this run supports, and only inside the model.
