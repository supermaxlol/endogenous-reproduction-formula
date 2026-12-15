# Empirical Results 19: Timescale-Matched Nested Layers

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system, market, life, or consciousness claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`e5bdbd8c...`). 600 paired replicates, horizon 400, shared streams.
64 cells in 8 colonies in 2 bodies in 1 market. Target components
AR(1) by scale: market rho 0.99 sd 0.6, body rho 0.96 sd 0.4,
colony rho 0.90 sd 0.35, plus small cell pattern; observation noise
sd 0.8. Layer states aggregate descendant cells directly (removing
Study 18 sequential lag). Matched aggregation rates 1-rho:
colony 0.10, body 0.04, market 0.01. Feedback weights
0.18/0.08/0.04, total coupling 0.30 in coupled arms. Outcome mean
absolute tracking error steps 50-400. Primary family of 5,
Bonferroni; secondary BH FDR q=0.05 exploratory. No tuning after run.

## Data
Overall error: flat 0.239, too_fast 0.263, weak_feedback 0.289,
isolated 0.298, no_body 0.323, colony_only 0.325, no_market 0.325,
matched 0.326, shuffled 0.340, no_colony 0.358, body_only 0.358,
swapped 0.361, too_slow 0.381, market_only 0.396,
strong_feedback 0.418.

- P1 matched beats flat and isolated: NOT confirmed, wrong direction
  both legs. Matched exceeded flat by 0.088 and isolated by 0.028.
- P2 timescale matching: NOT confirmed. Matched beat too_slow by
  0.055 and swapped by 0.034 (both adjusted p < 0.001), but
  too_fast (all rates 0.80) beat matched by 0.063. Aggregation rate
  equal to 1-rho was too slow; fast aggregation of current cells
  worked better.
- P3 locality/alignment: confirmed. Shuffled 0.340 vs matched
  0.326, diff 0.013, CI [0.013, 0.014], adjusted p < 0.001.
- P4 every layer load-bearing: NOT confirmed. Removing colony
  worsened error by 0.031, but removing body improved it by 0.004
  and removing market by 0.001. Only colony layer load-bearing.
- P5 stacking beats single layer: NOT confirmed. Colony-only
  0.325 beat matched 0.326 by 0.002; matched beat body-only and
  market-only. One well-placed layer again matched the stack.
- Secondary BH FDR 43/107 exploratory. Weak feedback (total 0.15)
  error 0.289 beat matched; strong feedback (0.60) 0.418 far worse:
  feedback weight was too large, not only rate mis-timed.
  Turnover recovery: flat 0.262, matched 0.340, shuffled 0.353.

## Verdict
One of five primaries confirmed (locality). Timescale matching as
registered (rate = 1-rho) is falsified. The mechanism is instructive:
layer state is an average of cells that already carry memory, so
slow aggregation adds lag without adding information; fast
aggregation tracks the current group mean and shrinkage does the
work. Matching must apply to feedback weight and component variance
at each scale, and to alignment, not to making upper layers slow.
Sparse/flat/local coupling again beat the full stack, consistent
with Studies 1-18. Any revised architecture (fast aggregation,
weak scale-weighted feedback, event-triggered broadcast) is a new
hypothesis requiring new pre-registration, not a repair of this
result. Nothing here shows real cells, bodies, or markets think
or are alive.
