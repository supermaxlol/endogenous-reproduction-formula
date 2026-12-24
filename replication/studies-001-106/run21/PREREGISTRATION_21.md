# Study 21 Pre-registration: Flat-plus-Colony Hybrid, Stronger Fast Feedback

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 21 run. No tuning after run.
Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Question
Study 20: fast-weak stacking (total feedback 0.15) beat isolated,
shuffled, every ablation, and every single layer, but flat ring
coupling at equal total weight still beat the stack, and fast-strong
stacking (total 0.30) beat fast-weak. Colony carried most of the
stack's value; body and market legs were real but tiny. Registered
hypothesis here, stated before running: combining the two winning
mechanisms directly — flat local ring coupling plus the colony layer
only, at stronger total feedback with fast aggregation — beats both
pure flat and pure stacking at equal total coupling. Does the hybrid
beat flat, stack, shuffled, ablations, and the full-stack hybrid?

## System
600 paired replicates, horizon 400, shared streams, fresh seed base
20271101. 64 cells, 8 colonies of 8, 2 bodies of 4 colonies, 1 market.
Target cell i: G(t) + B_body(t) + C_colony(t) + 0.10*cos(2*pi*i/8),
AR(1) components market rho 0.99 sd 0.6, body rho 0.96 sd 0.4,
colony rho 0.90 sd 0.35. Observation noise sd 0.8.
Cell e_i += 0.25*(obs_i - e_i), then coupling/feedback; layer states
then aggregate descendant cells directly at rate 0.80.
Outcome: mean absolute tracking error steps 50-400.
Executed as radCAD Model/Simulation state-update blocks, replicates
vectorised in state arrays, one radCAD run per arm, 400 timesteps.

## Arms
Primary arm hybrid: flat ring-neighbour coupling weight 0.15 plus
colony-layer feedback weight 0.15, colony aggregation rate 0.80
(total coupling 0.30, stronger than Study 20's 0.15).
- flat_strong: ring coupling 0.30, no layers (equal total).
- stack_strong: colony/body/market feedback 0.18/0.08/0.04,
  rates 0.80 (total 0.30, equal total; Study 20 fast_strong).
- hybrid_weak: ring 0.075 plus colony 0.075, rate 0.80 (total 0.15).
- flat_weak: ring 0.15, no layers (Study 20 flat).
- shuffled: hybrid, cell-to-colony assignment permuted.
- no_flat: colony feedback 0.15 only, rate 0.80 (ablation, no rescale).
- no_colony: ring 0.15 only (ablation, no rescale; equals flat_weak
  by construction and is reported as such, not run twice).
- colony_only_strong: colony feedback 0.30, rate 0.80 (equal total).
- hybrid_full: ring 0.15 plus colony/body/market 0.09/0.04/0.02,
  rates 0.80 (total 0.30; tests whether body/market add to hybrid).
- isolated: no coupling.
- Turnover variants hybrid_turn/flat_strong_turn/shuffled_turn: cell
  states replaced N(0,0.5) at step 220, layer states retained;
  recovery error steps 220-249 (secondary).

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired; composite p = max of legs.
P1 Hybrid beats flat_strong AND stack_strong at equal total coupling.
P2 Stronger feedback pays: hybrid beats hybrid_weak AND flat_weak.
P3 Locality/alignment: hybrid beats shuffled.
P4 Both components load-bearing: hybrid beats no_flat AND no_colony
   (ablations at half total coupling, disclosed; no rescale).
P5 Flat-plus-colony suffices: hybrid beats hybrid_full (adding body
   and market feedback at equal total does not help).

## Secondary (BH FDR q=0.05, exploratory)
All pairwise overall-error contrasts among non-turnover arms;
turnover recovery contrasts hybrid vs flat_strong and vs shuffled.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned. Local coupling
and hierarchical shrinkage are known statistical mechanisms; this
tests whether the conditional-emergence signature (hybrid local plus
colony coupling, stronger fast feedback, locality, ablation) appears
and controls discriminate. It is not evidence real cells, bodies, or
markets think or are alive, and says nothing about consciousness.
Saturation/ceiling/floor reported as found.
