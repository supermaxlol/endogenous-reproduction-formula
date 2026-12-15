# Empirical Results 20: Fast Aggregation, Weak Scale-Weighted Feedback

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`182beba3...`). 600 paired replicates, horizon 400, shared streams,
fresh seed base. 64 cells in 8 colonies in 2 bodies in 1 market.
Target components AR(1) by scale: market rho 0.99 sd 0.6, body
rho 0.96 sd 0.4, colony rho 0.90 sd 0.35, plus small cell pattern;
observation noise sd 0.8. Primary arm fast_weak: aggregation rates
0.80 at every layer, feedback weights colony 0.09, body 0.04,
market 0.02 (total 0.15, scale-weighted toward the local layer).
Layer states aggregate descendant cells directly. Outcome mean
absolute tracking error steps 50-400. Executed as radCAD
Model/Simulation state-update blocks, replicates vectorised in state
arrays, one radCAD run per arm. Primary family of 5, Bonferroni;
secondary BH FDR q=0.05 exploratory. No tuning after run.

## Data
Overall error: flat 0.256, fast_strong 0.263, fast_weak 0.265,
no_body 0.265, no_market 0.265, equal_weight 0.267, colony_only
0.268, body_only 0.269, no_colony 0.270, shuffled 0.279,
market_only 0.280, slow_weak 0.289, isolated 0.297.

- P1 fast-weak stacking beats flat and isolated: NOT confirmed.
  Fast-weak beat isolated by 0.033 (adjusted p < 0.001) but flat
  ring coupling at equal total weight beat fast-weak by 0.009.
  Local flat coupling still wins outright.
- P2 architecture (fast, weak, scale-weighted each necessary):
  NOT confirmed. Fast-weak beat slow_weak by 0.024 and equal_weight
  by 0.002 (both adjusted p < 0.001): fast aggregation and
  scale-weighting each pay. But fast_strong (total 0.30) beat
  fast_weak by 0.002, so weak feedback is not optimal once
  aggregation is fast. The Study 19 weak-feedback advantage was
  conditional on slow aggregation; at fast rates stronger feedback
  helps. Rate and weight interact; neither is tuned alone.
- P3 locality/alignment: confirmed. Shuffled 0.279 vs fast-weak
  0.265, diff 0.014, CI [0.014, 0.015], adjusted p < 0.001.
- P4 every layer load-bearing: confirmed, first time in Studies
  18-20. Removing colony worsened error by 0.005, body by 0.0002,
  market by 0.0005, all adjusted p < 0.001. Body and market legs
  are real but tiny; colony carries most of the stack's value.
- P5 stacking beats single layer: confirmed, also first time.
  Fast-weak beat colony_only by 0.003, body_only by 0.005,
  market_only by 0.015, all adjusted p < 0.001.
- Secondary BH FDR 36/80 exploratory. Turnover recovery:
  flat 0.278, fast-weak 0.284, shuffled 0.298.

## Verdict
Three of five primaries confirmed (locality, ablation, stacking) -
the strongest showing for nested layers in Studies 18-20, and the
first where every layer is load-bearing and the stack beats any
single layer. Fast aggregation and scale-weighted feedback are each
necessary; weak feedback is not, once aggregation is fast. But the
headline claim still fails: flat local coupling at equal total
weight beats the best stack, as in Studies 11, 18 and 19. Nested
recursion, correctly tuned, now adds capability over its own parts
without yet beating simple local coupling. Any further architecture
(stronger fast feedback, flat-plus-colony hybrid, event-triggered
broadcast) is a new hypothesis requiring new pre-registration, not
a repair of this result. Nothing here shows real cells, bodies, or
markets think or are alive.
