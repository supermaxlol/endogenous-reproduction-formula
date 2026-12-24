# Study 19 Pre-registration: Timescale-Matched Nested Layers

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 19 run. No tuning after run.
Simulation only. No real-system, market, life, or consciousness claim.

## Question
Study 18 showed stacking recursive layers with slow sequential
aggregation destroyed capability: upper layers broadcast stale memory.
The registered hypothesis here is conditional emergence: nested layers
add capability only when each layer's aggregation rate (timescale),
feedback weight, and alignment match the disturbance component at its
scale. Does a timescale-matched stack beat flat coupling, mismatched
(too slow / too fast / swapped-timescale) stacks, shuffled nesting,
layer ablations, and single layers, all at equal total coupling?

## System
600 paired replicates, horizon 400, shared streams, fresh seed base.
64 cells, 8 colonies of 8, 2 bodies of 4 colonies, 1 market.
Target cell i: G(t) + B_body(t) + C_colony(t) + 0.10*cos(2*pi*i/8),
where G, B, C are independent AR(1) components per group with
persistence rho market 0.99 (sd 0.6), body 0.96 (sd 0.4),
colony 0.90 (sd 0.35). Disturbance timescale therefore differs by
scale: slow global, medium body, fast colony.
Observation target + Gaussian noise sd 0.8.
Cell e_i += 0.25*(obs_i - e_i), then downward feedback.
Layer states aggregate descendant cells directly (not sequentially
through intermediate layers, removing the compounded lag identified
in Study 18): colony state toward colony cell mean, body state
toward body cell mean, market state toward all-cell mean.
Matched rates = 1 - rho of the component each layer tracks:
colony 0.10, body 0.04, market 0.01.
Feedback weights colony 0.18, body 0.08, market 0.04; total 0.30.
Outcome: mean absolute tracking error steps 50-400.

## Arms (equal total coupling 0.30 unless stated)
- matched: rates 0.10/0.04/0.01, aligned nesting.
- too_slow: all rates 0.01. too_fast: all rates 0.80.
- swapped: rates 0.01/0.04/0.10 (timescales reversed by scale).
- flat: ring-neighbour coupling weight 0.30, no layers.
- isolated: no coupling.
- shuffled: matched rates/weights, cell-to-colony assignment permuted.
- no_colony/no_body/no_market: matched, that feedback removed,
  remaining weights rescaled to total 0.30.
- colony_only/body_only/market_only: single layer weight 0.30 at its
  matched rate.
- weak_feedback: matched rates, weights halved (total 0.15).
- strong_feedback: matched rates, weights doubled (total 0.60).
- Turnover variants matched_turn/flat_turn/shuffled_turn: cell states
  replaced N(0,0.5) at step 220, layer states retained; recovery
  error steps 220-249 (secondary).

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired; composite p = max of legs.
P1 Matched stacking beats flat AND isolated.
P2 Timescale matching: matched beats too_slow AND too_fast AND swapped.
P3 Locality/alignment: matched beats shuffled.
P4 Every layer load-bearing: each ablation error > matched error.
P5 Stacking beats any single layer at equal coupling and matched rate:
   matched beats colony_only AND body_only AND market_only.

## Secondary (BH FDR q=0.05, exploratory)
All pairwise overall-error contrasts among non-turnover arms;
weak/strong feedback contrasts are in that family; turnover recovery
contrasts matched vs flat and matched vs shuffled.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned. Hierarchical
shrinkage is a known statistical mechanism; this tests whether the
conditional-emergence signature (matching, locality, ablation,
stacking) appears and controls discriminate. It is not evidence real
cells, bodies, or markets think or are alive, and says nothing about
consciousness. Saturation/ceiling/floor and non-load-bearing layers
reported as found.
