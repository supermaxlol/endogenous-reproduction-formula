# Study 20 Pre-registration: Fast Aggregation, Weak Scale-Weighted Feedback

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 20 run. No tuning after run.
Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Question
Study 18: slow sequential stacking destroyed capability.
Study 19: timescale-matched slow aggregation (rate = 1-rho) falsified;
too_fast aggregation (all rates 0.80) and weak feedback (total 0.15)
each beat matched, flat coupling beat all stacks, only colony layer
load-bearing. Registered hypothesis here, stated before running:
combining fast aggregation with weak scale-weighted feedback is the
architecture that makes nested layers pay. Does fast-weak stacking
beat flat, isolated, shuffled, ablations, single layers, slow-weak,
fast-strong, and equal-weight fast-weak?

## System
600 paired replicates, horizon 400, shared streams, fresh seed base
20271001. 64 cells, 8 colonies of 8, 2 bodies of 4 colonies, 1 market.
Target cell i: G(t) + B_body(t) + C_colony(t) + 0.10*cos(2*pi*i/8),
AR(1) components market rho 0.99 sd 0.6, body rho 0.96 sd 0.4,
colony rho 0.90 sd 0.35. Observation noise sd 0.8.
Cell e_i += 0.25*(obs_i - e_i), then downward feedback from layer
states; layer states then aggregate descendant cells directly.
Outcome: mean absolute tracking error steps 50-400.
Executed as radCAD Model/Simulation state-update blocks, replicates
vectorised in state arrays, one radCAD run per arm, 400 timesteps.

## Arms
Primary arm fast_weak: aggregation rates 0.80/0.80/0.80, feedback
weights colony 0.09, body 0.04, market 0.02 (total 0.15, scale-
weighted toward the local layer).
- flat: ring-neighbour coupling weight 0.15 (equal total), no layers.
- isolated: no coupling.
- shuffled: fast_weak, cell-to-colony assignment permuted.
- no_colony/no_body/no_market: fast_weak, that feedback removed,
  remaining weights rescaled to total 0.15.
- colony_only/body_only/market_only: single layer weight 0.15,
  rate 0.80.
- slow_weak: weak weights, matched slow rates 0.10/0.04/0.01.
- fast_strong: fast rates, weights 0.18/0.08/0.04 (total 0.30).
- equal_weight: fast rates, weights 0.05/0.05/0.05 (total 0.15).
- Turnover variants fast_weak_turn/flat_turn/shuffled_turn: cell
  states replaced N(0,0.5) at step 220, layer states retained;
  recovery error steps 220-249 (secondary).

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired; composite p = max of legs.
P1 Fast-weak stacking beats flat AND isolated.
P2 Architecture: fast_weak beats slow_weak AND fast_strong AND
   equal_weight (fast, weak, and scale-weighted each necessary).
P3 Locality/alignment: fast_weak beats shuffled.
P4 Every layer load-bearing: each ablation error > fast_weak error.
P5 Stacking beats any single layer at equal coupling:
   fast_weak beats colony_only AND body_only AND market_only.

## Secondary (BH FDR q=0.05, exploratory)
All pairwise overall-error contrasts among non-turnover arms;
turnover recovery contrasts fast_weak vs flat and vs shuffled.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned. Hierarchical
shrinkage is a known statistical mechanism; this tests whether the
conditional-emergence signature (fast aggregation, weak scale-
weighted feedback, locality, ablation, stacking) appears and
controls discriminate. It is not evidence real cells, bodies, or
markets think or are alive, and says nothing about consciousness.
Saturation/ceiling/floor and non-load-bearing layers reported as found.
