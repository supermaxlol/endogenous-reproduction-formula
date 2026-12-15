# Empirical Results 21: Flat-plus-Colony Hybrid, Stronger Fast Feedback

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`abc241ad...`). 600 paired replicates, horizon 400, shared streams,
fresh seed base. 64 cells in 8 colonies in 2 bodies in 1 market.
Target components AR(1) by scale: market rho 0.99 sd 0.6, body
rho 0.96 sd 0.4, colony rho 0.90 sd 0.35, plus small cell pattern;
observation noise sd 0.8. Primary arm hybrid: flat ring-neighbour
coupling 0.15 plus colony-layer feedback 0.15, colony aggregation
rate 0.80 (total coupling 0.30, stronger than Study 20's 0.15).
Outcome mean absolute tracking error steps 50-400. Executed as
radCAD Model/Simulation state-update blocks, replicates vectorised
in state arrays, one radCAD run per arm. Primary family of 5,
Bonferroni; secondary BH FDR q=0.05 exploratory. No tuning after run.

## Data
Overall error: flat_strong 0.238, hybrid_full 0.246, hybrid 0.247,
flat_weak 0.256, hybrid_weak 0.261, shuffled 0.261, stack_strong
0.263, colony_only_strong 0.264, no_flat 0.268, isolated 0.298.
The no_colony ablation equals flat_weak by construction, as
pre-registered, and was not run twice.

- P1 hybrid beats flat_strong and stack_strong at equal total
  coupling: NOT confirmed. Hybrid beat stack_strong by 0.016
  (adjusted p < 0.001), but flat_strong beat hybrid by 0.009.
  Pure flat local coupling, made stronger, still wins outright.
- P2 stronger feedback pays: confirmed. Hybrid beat hybrid_weak
  by 0.014 and flat_weak by 0.009, both adjusted p < 0.001.
  Doubling total coupling from 0.15 to 0.30 helps in this regime.
- P3 locality/alignment: confirmed. Shuffled 0.261 vs hybrid
  0.247, diff 0.014, CI [0.014, 0.015], adjusted p < 0.001.
- P4 both components load-bearing: confirmed. Removing the flat
  component worsened error by 0.021 and removing the colony
  component by 0.009, both adjusted p < 0.001. Ablations were at
  half total coupling with no rescale, as pre-registered and
  disclosed, so this shows each component contributes, not that
  either is necessary at equal total coupling.
- P5 flat-plus-colony suffices: NOT confirmed. Hybrid_full
  (ring 0.15 plus colony/body/market 0.09/0.04/0.02) beat hybrid
  by 0.001 at equal total coupling. Adding body and market
  feedback, and reducing the colony weight to pay for it, helped
  slightly. The upper layers are not dead weight in a hybrid.
- Secondary BH FDR 20/57 exploratory. Turnover recovery:
  flat_strong 0.260, hybrid 0.264, shuffled 0.279.

## Verdict
Three of five primaries confirmed (stronger feedback, locality,
both components contribute). The headline claim fails again:
combining flat coupling with the colony layer beats pure stacking
clearly, but pure flat coupling at the same stronger total weight
beats the hybrid. The ordering across Studies 18-21 is now
consistent: flat local coupling first, hybrid second, pure stack
third, shuffled and isolated last. Locality and alignment matter
every time; stronger fast feedback helps; upper layers add a small
real gain inside a hybrid but do not overtake local coupling.
Nested recursion adds capability over its own parts without beating
simple local coupling in this task family. Any further architecture
(flat-dominant hybrid weights, event-triggered broadcast, tasks
where local coupling cannot see the relevant scale) is a new
hypothesis requiring new pre-registration, not a repair of this
result. Nothing here shows real cells, bodies, or markets think or
are alive.
