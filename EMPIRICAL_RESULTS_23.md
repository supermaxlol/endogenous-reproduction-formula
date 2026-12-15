# Empirical Results 23: Crossover Sweep, Local-to-Global Information Geometry

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only, run in radCAD 0.14.0. No real-system, market, life,
or consciousness claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`e0c38977...`), including the predicted crossover interval.
600 paired replicates, horizon 400, shared streams across arms and
sweep values, fresh seed base 20271223. 64 cells in 8 colonies in
2 bodies in 1 market. Sweep parameter a, the global share of signal
variance, in {0, 0.1, ..., 1.0}. Target cell i:
sqrt(1-a) * L_i(t) + sqrt(a) * G(t) + colony offset (+0.3 / -0.3),
where G redraws N(0,1) every 20 steps and L_i is independent per
cell, also redrawn every 20 steps. At a=1 this is the Study 22 task;
at a=0 the target is purely cell-local, so a colony broadcast carries
one sensor's local signal to cells it does not describe. Sensors:
first cell of each colony, dropout 0.25 per block, noise sd 0.3,
update rate 0.5; non-sensors observe nothing directly. Reporting
channel fixed across the sweep with no oracle knowledge of a: colony
state toward sensor report (observation minus offset) at 0.80, body
toward colony mean, market toward body mean; feedback 0.18/0.08/0.04
(total 0.30). Flat arm ring coupling 0.30, equal total. Arms at every
a: flat, stack, shuffled, no_colony, no_body, no_market, isolated.
Outcome mean absolute tracking error steps 50-400. Primary family
of 5, Bonferroni; secondary BH FDR q=0.05 exploratory. No tuning
after run. One execution attempt was killed by memory limits partway
through the arm list; the rerun computed targets per step instead of
precomputing them, with identical design, seed, and streams, and
reproduced the completed arm means exactly.

## Data
D(a) = error(flat) - error(stack), mean over replicates:
a=0: -0.041; 0.1: -0.022; 0.2: -0.0004; 0.3: +0.022; 0.4: +0.046;
0.5: +0.073; 0.6: +0.102; 0.7: +0.135; 0.8: +0.174; 0.9: +0.224;
1.0: +0.310. D increases at every grid step. Estimated crossover
a* = 0.202 by linear interpolation, bracket [0.2, 0.3], inside the
pre-registered predicted interval [0.1, 0.5]. Endpoint errors:
at a=0 flat 0.842, stack 0.883, isolated 0.782; at a=1 flat 0.743,
stack 0.434, isolated 0.786.

- P1 endpoint reversal: confirmed. D(0) = -0.041, CI for -D(0)
  [0.040, 0.043]; D(1) = +0.310, CI [0.305, 0.315]; Bonferroni
  p < 0.001. Flat wins the purely local task, nested wins the
  purely global task, same arms, same total coupling.
- P2 monotone sweep: confirmed. Per-replicate slope of D on a
  mean 0.322, CI [0.317, 0.327], adjusted p < 0.001; mean D also
  rises at all 10 adjacent grid steps.
- P3 crossover location: confirmed. D(0.1) = -0.022 (CI for -D(0.1)
  [0.020, 0.023]) and D(0.5) = +0.073 (CI [0.070, 0.075]), adjusted
  p < 0.001, so the sign change lies in the predicted [0.1, 0.5];
  interpolated a* = 0.202, bracket [0.2, 0.3]. Only about a fifth
  of signal variance needs to be global before nested broadcast
  overtakes flat diffusion on this task.
- P4 locality at the global end: confirmed. Shuffled worse than
  stack by 0.169 at a=1 and 0.109 at a=0.8, adjusted p < 0.001.
- P5 ablation at the global end: confirmed. Removing colony, body,
  market worsened error by 0.107, 0.047, 0.022 at a=1, adjusted
  p < 0.001 (ablations at lower total coupling, no rescale,
  disclosed; contribution, not necessity at equal total).
- Secondary BH FDR 30/38 exploratory. Honest qualifications from
  the same data: isolated (0.782-0.786 across the sweep) beat flat
  at every a, so flat coupling is never the best arm here, only
  better than stack at the local end; stack also lost to isolated
  until between a=0.3 and a=0.4. The reversal is between the two
  coupled architectures, not a claim either is optimal locally.

## Verdict
Five of five primaries confirmed. The flat-vs-nested ordering
reverses once, monotonically, at a* = 0.202 (bracket [0.2, 0.3]),
inside the interval predicted before running from amplitude
scaling. Combined with Studies 18-22, the conditional signature now
has a measured geometry: local coupling wins where signal variance
is mostly cell-local, nested reporting/broadcast wins once roughly
a fifth or more of the variance is a shared global component that
sparse sensors see and neighbours cannot diffuse in time, and
alignment plus every layer matter at the global end. Honest limits:
the reporting channel is partly built in by construction, the local
signal here is independent per cell (maximally unfavourable to
broadcast), and a* is a property of this task family, not a
universal constant. Nothing here shows real cells, bodies, or
markets think or are alive. Any real-data version needs its own
pre-registration on untouched data.
