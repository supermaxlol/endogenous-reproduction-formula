# Study 18 Pre-registration: Nested Recursive Layers and Emergence

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 18 run. No tuning after run.
Simulation only. No real-system, market, life, or consciousness claim.

## Question
Emergence is not one iteration at one scale. The claim tested here is
that capability appears when recursive loops are layered: cells inside
colonies inside bodies inside a market, each layer with its own state
S, decision/feedback rule Gamma, and transition T, coupled upward
(aggregation) and downward (feedback). Does the full nested stack beat
(a) a flat coupled system with the same total coupling, (b) the same
stack with nesting shuffled, (c) the stack with any one layer ablated,
and (d) any single layer alone with the same total coupling? If a flat
or single-layer system matches the stack, stacking adds nothing here.

## System
600 paired replicates, horizon 200, shared noise/regime streams.
64 cells, 8 colonies of 8 contiguous cells, 2 bodies of 4 colonies,
1 market of 2 bodies.
Target for cell i at step t: global regime mu(t) in {+0.6,-0.6}
switching every 50 steps, plus body offset +0.35/-0.35, plus colony
offset 0.35*sin(2*pi*colony/8), plus cell pattern
0.15*cos(2*pi*i/8), plus a body-0 shock of +1.0 at steps 150-169.
Observation: target plus Gaussian noise sd 0.8.
Cell state e_i updates e_i += 0.25*(obs_i - e_i), then downward
feedback from layer states. Layer states are slow memories of their
children: colony state C updates toward mean cell e of its colony at
rate 0.20, body state B toward mean colony C at rate 0.12, market
state M toward mean body B at rate 0.07. Each layer is therefore a
recursive loop: S = its state, Gamma = feedback weight it sends down,
T = its aggregation/memory update. Feedback weights to cells:
colony 0.18, body 0.10, market 0.06; total coupling 0.34.
Outcome: mean absolute tracking error |e_i - target_i| over steps
20-200 unless stated.

## Arms (equal total coupling 0.34 unless stated)
- full: nested stack as above.
- flat: no layers; cells coupled to ring neighbours, weight 0.34.
- isolated: no coupling (weight 0), control.
- shuffled: full stack, but cell-to-colony assignment replaced by a
  fixed random permutation (same group sizes, weights, timescales);
  bodies formed from shuffled colonies; market unchanged. Nesting
  alignment destroyed, coupling amount preserved.
- no_colony / no_body / no_market: that layer's feedback removed and
  remaining weights rescaled proportionally to total 0.34.
- colony_only / body_only / market_only: single layer with the full
  weight 0.34.
- Turnover variants full_turn / flat_turn / shuffled_turn: at step
  110 cell states e are replaced by fresh N(0,0.5) values; layer
  states are retained where they exist. Recovery error steps 110-134.

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired. Composite p = max of legs.
P1 Stacking beats flat and isolated: full error < flat error AND
   full error < isolated error.
P2 Locality of nesting: full error < shuffled error. Same coupling,
   wrong nesting must lose.
P3 Every layer load-bearing: no_colony, no_body, and no_market
   errors each > full error, at equal total coupling.
P4 Capability only with stacking: full error < colony_only AND
   < body_only AND < market_only errors. No single layer at equal
   total coupling matches the stack.
P5 Layer memory survives turnover: full_turn recovery error
   < flat_turn AND < shuffled_turn recovery error. Upper-layer
   state retained through cell replacement must guide recovery,
   and aligned nesting must guide it better than shuffled.

## Secondary (BH FDR q=0.05, exploratory)
All pairwise overall-error contrasts among the 10 non-turnover arms,
plus shock-window (steps 150-169) error contrasts full vs flat and
full vs shuffled.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned. Disclosure:
hierarchical shrinkage is a known statistical mechanism; this study
tests whether the layered recursion exhibits the registered
signatures (stacking, locality, ablation, turnover persistence) and
that controls discriminate. It is not evidence that real cells,
bodies, or markets think or are alive, and says nothing about
consciousness. Saturation, ceiling/floor effects, and any layer that
turns out not load-bearing are reported as found. The decisive
version requires the same signatures pre-registered on real data.
