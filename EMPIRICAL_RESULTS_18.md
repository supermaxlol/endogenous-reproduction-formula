# Empirical Results 18: Nested Recursive Layers and Emergence

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system, market, life, or consciousness claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`8e331931...`). 600 paired replicates, horizon 200, shared streams.
64 cells in 8 colonies in 2 bodies in 1 market. Each layer carries
its own state S, feedback weight Gamma sent downward, and slow
aggregation transition T (colony rate 0.20, body 0.12, market 0.07).
Feedback weights colony 0.18, body 0.10, market 0.06, total coupling
0.34 in every coupled arm. Target: global regime switching every 50
steps plus body, colony, and cell offsets, plus a body shock at
steps 150-169; observation noise sd 0.8. Outcome: mean absolute
tracking error, steps 20-200. Primary family of 5, Bonferroni;
secondary BH FDR q=0.05, exploratory. No tuning after the run.

## Data
Overall error by arm: flat ring coupling 0.197, isolated 0.270,
colony-only 0.291, no-market 0.321, full nested stack 0.362,
no-body 0.365, body-only 0.388, no-colony 0.434, shuffled nesting
0.464, market-only 0.515.

- P1 stacking beats flat and isolated: NOT confirmed, wrong
  direction on both legs. Full error exceeded flat by 0.164
  (flat minus full -0.164, CI [-0.165, -0.164]) and exceeded
  isolated by 0.092. The nested stack was worse than no coupling
  at all in this implementation.
- P2 locality of nesting: confirmed. Shuffled nesting error 0.464
  vs full 0.362, diff 0.102, CI [0.102, 0.102], Bonferroni-adjusted
  p < 0.001. Same coupling amount with wrong nesting is much worse;
  alignment carries real value even though the stack itself loses
  to flat coupling.
- P3 every layer load-bearing: NOT confirmed. Removing colony
  worsened error by 0.072 and removing body by 0.003, both
  adjusted p < 0.001, but removing market improved error by 0.041
  (no-market 0.321 vs full 0.362). The market layer, the slowest
  and most aggregate, was a liability at equal total coupling.
- P4 capability only with stacking: NOT confirmed. Colony-only
  (0.291) beat the full stack (0.362) by 0.070; full beat body-only
  by 0.026 and market-only by 0.153, both adjusted p < 0.001.
  One well-placed layer beat the whole stack.
- P5 layer memory survives turnover: NOT confirmed as registered.
  Recovery error after cell replacement at step 110: flat 0.205,
  full 0.365, shuffled 0.437. Full beat shuffled by 0.072
  (adjusted p < 0.001), so aligned layer memory guided recovery
  better than shuffled memory, but flat local coupling recovered
  far better than either.
- Shock window (steps 150-169), secondary: flat 0.236, full 0.432,
  shuffled 0.680. Secondary BH FDR: 17/47 contrasts pass,
  exploratory.

## Verdict
One of five primaries confirmed. Layering recursive loops did not
by itself create capability here; it destroyed it relative to flat
local coupling and even to isolation. The mechanism is visible in
the design: upper-layer states are slow memories, so their downward
feedback pulls cells toward stale aggregates after regime switches
and during the shock, and sequential feedback compounds the pull.
Locality still matters (shuffled nesting is far worse), colony and
body layers are load-bearing relative to the full stack, and the
market layer is harmful at equal coupling, consistent with earlier
findings that sparse architectures beat complete ones and that
slow memory harms when the environment moves.

## Interpretation
Emergence from nested recursion is conditional, not automatic.
Stacking layers adds capability only when each layer's timescale,
feedback weight, and alignment match the disturbance structure at
its scale; a mis-timed upper layer is a stale-memory liability
broadcast to every cell below it. This is the layered version of
the memory result from Studies 5-7 and the complexity result from
Study 12: complexity punishes mis-specified capacities. Any revised
architecture (faster upper layers, weaker downward feedback,
event-triggered broadcast) is a new hypothesis requiring new
pre-registration, not a repair of this result. Nothing here shows
real cells, bodies, or markets think or are alive.
