# Study 23 Pre-registration: Crossover Sweep, Local-to-Global Information Geometry

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 23 run. No tuning after run.
Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Question
Studies 18-21: flat local coupling beat nested layers where the
signal was locally visible. Study 22: nested layers beat flat by
0.312 where the signal was a jumping global demand seen only by
sparse sensors, with division of labour and dropout. Registered
question: as information geometry sweeps continuously from local to
global, does the flat-vs-nested ordering reverse once, monotonically,
and where is the crossover point? Prediction stated before running,
from amplitude scaling: nested benefit scales roughly with the global
component amplitude sqrt(a) (0.312 at a=1 in Study 22) and nested
harm from broadcasting a sensor's local component scales roughly
with sqrt(1-a) (estimated 0.10-0.20 at a=0), so the crossover
a* where D(a) = error(flat) - error(stack) changes sign is predicted
in [0.1, 0.5], with D(0.1) < 0 and D(0.5) > 0.

## System
600 paired replicates, horizon 400, shared streams across arms and
across sweep values, fresh seed base 20271223. 64 cells, 8 colonies
of 8, 2 bodies of 4 colonies, 1 market. Sweep parameter a (global
share of signal variance) in {0, 0.1, 0.2, ..., 1.0}. Global demand
G(t) piecewise constant, redrawn N(0,1) every 20 steps. Local signal
L_i(t) independent per cell, redrawn N(0,1) every 20 steps. Colony
specialisation offset +0.3 even colonies, -0.3 odd. Target cell i:
sqrt(1-a) * L_i(t) + sqrt(a) * G(t) + offset of its colony. At a=1
this is exactly the Study 22 task; at a=0 the target is purely
cell-local, so a colony broadcast carries one sensor's local signal
to cells it does not describe. Sensors: first cell of each colony
only (8 of 64), dropout probability 0.25 per 20-step block, active
sensor observes own target plus noise sd 0.3, updates toward it at
rate 0.5. Non-sensors observe nothing directly. Layer reporting
channel fixed across the sweep, no oracle knowledge of a: colony
state updates at rate 0.80 toward sensor report (observation minus
colony offset) when active; body toward mean of colony states at
0.80; market toward mean of body states at 0.80. Feedback weight
times (layer state + cell's colony offset - cell state). Flat arm:
ring-neighbour coupling 0.30. Stack feedback colony/body/market
0.18/0.08/0.04 (total 0.30, equal total). Outcome: mean absolute
tracking error steps 50-400. Executed as radCAD Model/Simulation
state-update blocks, replicates vectorised in state arrays, one
radCAD run per arm per sweep value.

## Arms (at every sweep value unless stated)
- flat: ring coupling 0.30.
- stack: colony/body/market feedback 0.18/0.08/0.04.
- shuffled: stack, cell-to-colony assignment permuted for feedback
  (wrong offset, wrong local/global report alignment).
- no_colony: body/market 0.08/0.04 only (ablation, no rescale).
- no_body: colony/market 0.18/0.04 only (ablation).
- no_market: colony/body 0.18/0.08 only (ablation).
- isolated: no coupling, sensors only.

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired per replicate; composite
p = max of legs. D(a) = error(flat,a) - error(stack,a) per replicate.
P1 Endpoint reversal: D(0) < 0 AND D(1) > 0.
P2 Monotone sweep: per-replicate least-squares slope of D(a) on a
   over the 11 sweep values is positive.
P3 Crossover location: D(0.1) < 0 AND D(0.5) > 0, so the sign
   change lies in the predicted interval [0.1, 0.5]; the crossover
   point a* is also estimated by linear interpolation of mean D
   between its bracketing grid values and reported with the bracket.
P4 Locality at the global end: stack beats shuffled at a=1 AND a=0.8.
P5 Ablation at the global end: stack beats no_colony, no_body, and
   no_market at a=1 (ablations at lower total coupling, no rescale,
   disclosed; contribution, not necessity at equal total).

## Secondary (BH FDR q=0.05, exploratory)
Adjacent-sweep D increments (10); shuffled vs stack at each a (11);
each ablation vs stack at a=1 and a=0.5 (6); flat vs isolated at
each a (11). 38 contrasts.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned; a crossover
outside [0.1, 0.5], non-monotone D, or no reversal each falsify the
corresponding registered claim. The reporting channel is partly
built in by construction, as in Study 22: this tests whether the
conditional-emergence signature has the predicted crossover geometry
and controls discriminate, not that any real system works this way.
Nothing here shows real cells, bodies, or markets think or are
alive. Saturation/ceiling/floor reported as found.
