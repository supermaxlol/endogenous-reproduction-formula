# Study 22 Pre-registration: Long-Range Coordination, Global Constraint, Division of Labour

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 22 run. No tuning after run.
Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Question
Studies 18-21 used a tracking task local coupling could see: targets
were locally correlated, every cell observed its own target, and flat
ring coupling won every time. Registered hypothesis here, stated
before running: on a task flat coupling structurally cannot solve in
time -- a global demand signal that jumps faster than information can
diffuse neighbour-to-neighbour, observed only by sparse sensors, with
colonies specialised in opposite directions (division of labour) and
sensor dropout -- nested reporting/broadcast layers beat flat coupling
at equal total coupling, locality/alignment matters, and upper layers
pay under dropout. Does the nested stack beat flat, shuffled, every
layer ablation, and colony-only?

## System
600 paired replicates, horizon 400, shared streams, fresh seed base
20271201. 64 cells, 8 colonies of 8, 2 bodies of 4 colonies, 1 market.
Global demand G(t): piecewise constant, redrawn N(0,1) every 20 steps.
Colony specialisation offset: +0.3 for even colonies, -0.3 for odd
(division of labour: colonies must move in opposite directions around
the same global signal). Target cell i: G(t) + offset of its colony.
Sensors: first cell of each colony only (8 of 64). An active sensor
observes its own target plus noise sd 0.3 and updates toward it at
rate 0.5. Non-sensor cells observe nothing directly. Sensor dropout:
in each 20-step block each colony sensor is independently inactive
with probability 0.25 (no observation, no report that block).
Layer reporting channel (the nested mechanism under test, disclosed):
colony state Cs estimates G, updating at rate 0.80 toward its sensor
report (observation minus colony offset) when active, unchanged when
inactive; body state Bs updates at rate 0.80 toward the mean of its
colony states; market state Ms updates at rate 0.80 toward the mean
of body states. Feedback to a cell from a layer is weight times
(layer state + cell's colony offset - cell state). Flat coupling is
ring-neighbour averaging as in Studies 18-21. Outcome: mean absolute
tracking error steps 50-400. Executed as radCAD Model/Simulation
state-update blocks, replicates vectorised in state arrays, one
radCAD run per arm, 400 timesteps.

## Arms
Total coupling 0.30 unless stated.
- stack: colony/body/market feedback 0.18/0.08/0.04, no flat ring.
- hybrid: flat ring 0.15 plus colony feedback 0.15.
- flat_strong: ring coupling 0.30, no layers (equal total).
- shuffled: stack, cell-to-colony assignment permuted for feedback
  (wrong specialisation offset and wrong dropout pattern).
- no_colony: body/market feedback 0.08/0.04 only (ablation, no
  rescale, disclosed).
- no_body: colony/market feedback 0.18/0.04 only (ablation).
- no_market: colony/body feedback 0.18/0.08 only (ablation).
- colony_only_strong: colony feedback 0.30 (equal total).
- hybrid_full: ring 0.15 plus colony/body/market 0.09/0.04/0.02.
- isolated: no coupling, sensors only.
- Turnover variants stack_turn/flat_strong_turn/shuffled_turn: cell
  states replaced N(0,0.5) at step 220, layer states retained;
  recovery error steps 220-249 (secondary).

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired; composite p = max of legs.
P1 Nested beats flat: stack beats flat_strong AND isolated.
P2 Hybrid beats flat_strong at equal total coupling.
P3 Locality/alignment: stack beats shuffled.
P4 Every layer load-bearing: stack beats no_colony, no_body, and
   no_market (ablations at lower total coupling, no rescale,
   disclosed; shows contribution, not necessity at equal total).
P5 Upper layers pay under dropout: stack beats colony_only_strong
   at equal total coupling.

## Secondary (BH FDR q=0.05, exploratory)
All pairwise overall-error contrasts among non-turnover arms;
turnover recovery contrasts stack vs flat_strong and vs shuffled.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned. The reporting
channel is a known institutional/statistical mechanism and is partly
built in by construction: this tests whether the conditional-emergence
signature (nested layers win only where local coupling cannot see the
relevant scale, alignment matters, upper layers pay under dropout)
appears and controls discriminate. It is not evidence real cells,
bodies, or markets think or are alive, and says nothing about
consciousness. Saturation/ceiling/floor reported as found.
