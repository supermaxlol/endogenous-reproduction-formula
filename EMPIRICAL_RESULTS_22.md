# Empirical Results 22: Long-Range Coordination, Global Constraint, Division of Labour

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`9cc2baca...`). 600 paired replicates, horizon 400, shared streams,
fresh seed base. 64 cells in 8 colonies in 2 bodies in 1 market.
Task chosen so flat coupling structurally cannot solve it in time:
global demand G(t) redrawn every 20 steps, colonies specialised at
+0.3 / -0.3 around it (division of labour), only the first cell of
each colony observes anything (noise sd 0.3), each colony sensor
inactive with probability 0.25 per 20-step block (dropout).
Non-sensor cells observe nothing directly. Nested arms get a
reporting channel, disclosed as partly built in by construction:
colony state estimates G from its sensor report at rate 0.80, body
state averages colony states, market state averages body states,
feedback weights colony/body/market 0.18/0.08/0.04 (total 0.30).
Flat arm is ring-neighbour coupling 0.30, equal total. Outcome mean
absolute tracking error steps 50-400. Executed as radCAD
Model/Simulation state-update blocks, replicates vectorised in state
arrays, one radCAD run per arm. Primary family of 5, Bonferroni;
secondary BH FDR q=0.05 exploratory. No tuning after run.

## Data
Overall error: stack 0.432, no_market 0.454, colony_only_strong
0.469, no_body 0.478, hybrid_full 0.509, hybrid 0.531, no_colony
0.542, shuffled 0.582, flat_strong 0.744, isolated 0.780.

- P1 nested beats flat: confirmed. Stack beat flat_strong by 0.312
  and isolated by 0.347, adjusted p < 0.001. On this task flat
  coupling barely beats isolation (0.744 vs 0.780): neighbour
  diffusion cannot carry a jumping global signal from sparse sensors
  to distant specialised cells within a 20-step block.
- P2 hybrid beats flat: confirmed. Hybrid (ring 0.15 plus colony
  0.15) beat flat_strong by 0.212, adjusted p < 0.001, but lost to
  the pure stack (0.531 vs 0.432): here the ring component is wasted
  coupling, the reverse of Studies 18-21.
- P3 locality/alignment: confirmed. Shuffled 0.582 vs stack 0.432,
  diff 0.150, CI [0.148, 0.151], adjusted p < 0.001. Broadcast with
  the wrong specialisation offset and wrong dropout pattern loses
  much of its value, though shuffled still beats flat, because the
  global component of the broadcast is alignment-independent.
- P4 every layer load-bearing: confirmed. Removing colony worsened
  error by 0.110, removing body by 0.046, removing market by 0.022,
  all adjusted p < 0.001. Ablations were at lower total coupling
  with no rescale, as pre-registered and disclosed, so this shows
  each layer contributes, not that each is necessary at equal total.
- P5 upper layers pay under dropout: confirmed. Stack beat
  colony_only_strong by 0.037 at equal total coupling, adjusted
  p < 0.001. When a colony sensor drops out, body and market states
  carry the global signal from other colonies; colony-only has no
  such redundancy.
- Secondary BH FDR 23/47 exploratory. Turnover recovery: stack
  0.478, shuffled 0.607, flat_strong 0.745.

## Verdict
Five of five primaries confirmed, the first clean sweep in Studies
18-22, and the ordering reverses: nested stack first, hybrid second,
flat near isolation. Combined with Studies 18-21, the signature is
conditional, exactly as registered: local coupling wins where the
relevant signal is locally visible; nested reporting/broadcast
layers win where coordination is long-range, the constraint is
global, labour is divided, and sensors are sparse and unreliable.
Neither architecture is universally superior; the task's information
geometry decides. Honest limits: the reporting channel is partly
built in by construction, so this validates the conditional
signature and that controls discriminate, not that any real system
works this way. Nothing here shows real cells, bodies, or markets
think or are alive. Any real-data version needs its own
pre-registration on untouched data.
