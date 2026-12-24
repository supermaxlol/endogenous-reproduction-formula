# Study 25 Pre-registration: Recalibrated Debt-Viable Ownership Crossover

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 25 run. No tuning after run.
Simulation only, run in radCAD 0.14.0. No real-economy, market,
life, or consciousness claim.

## Question and recalibration
Study 24 falsified the crossover as implemented because debt sat on
the floor at every global share a (fixed payment 0.80, ownership
0.85*max(y,0), buffer cap 2.5). Study 25 is the registered
recalibration with fresh seed, parameters chosen analytically before
running, no pilot: debt pays fixed 0.65 per step, ownership pays
0.80*max(y,0), buffer cap raised to 3.5. Analytic basis: mean income
is 1, so mean retained drift after 0.10 upkeep is about +0.25/step
under debt versus about +0.10/step under ownership, while retained
income standard deviation is 0.50 under debt versus about 0.10 under
ownership. Debt therefore has a large mean advantage that pooling of
local shocks should let it realise at low a (debt viable and ahead),
while at high a no pool diversifies the common shock and the fixed
payment's retained variance should kill buffers where state-contingent
ownership payments fall with income. Predicted: D(a) = score
(ownership,stack,a) - score(debt,stack,a) crosses zero inside
[0.1,0.7], D(0.1)<0, D(0.7)>0, slope positive. Also nested stack
beats flat and shuffled at a=1 under ownership, every ablation hurts.

## System
Identical to Study 24 except payment levels, buffer cap, and seed:
400 paired replicates, horizon 200, shared streams, fresh seed base
20271225. 64 firms, 8 sectors, 2 regions, 1 market. Sweep a in
{0,0.1,...,1.0}. Income y = 1 + 0.5*(sqrt(1-a)*local +
sqrt(a)*global + sector offset +/-0.3), shocks redrawn every 10
steps. Upkeep 0.10, buffer starts 1.2, capped 3.5, death absorbing
below 0. Reporting channel (sparse sector sensors, dropout 0.25,
noise sd 0.3, layer update 0.80, feedback flat 0.30 vs
0.18/0.08/0.04, mismatch cost 0.03*(estimate-target)^2) and
risk-sharing transfers (flat 0.15 vs pools 0.09/0.04/0.02, alive
only) as Study 24, equal total coupling flat vs stack. Outcome:
mean clipped buffer (dead=0), steps 50-200. radCAD Model/Simulation
state-update blocks, one run per arm per sweep value.

## Arms
Ownership: stack, flat, shuffled, no_sector, no_region, no_market
(ablations, no rescale, disclosed), isolated. Debt: stack, flat,
isolated. 10 arms x 11 sweep values.

## Primary family
Bonferroni, 5 tests, alpha 0.05, paired per replicate; composite
p = max of legs.
P1 Endpoint reversal: D(0)<0 AND D(1)>0.
P2 Monotone sweep: per-replicate slope of D(a) on a positive.
P3 Crossover location: D(0.1)<0 AND D(0.7)>0; a* by linear
   interpolation of mean D, bracket reported.
P4 Architecture at a=1 ownership: stack beats flat AND shuffled.
P5 Ablation at a=1 ownership: stack beats no_sector, no_region,
   no_market (lower total coupling, disclosed).

## Secondary (BH FDR q=0.05, exploratory)
Same 59 contrasts as Study 24: adjacent D increments (10),
ownership-vs-debt flat each a (11), stack-vs-flat ownership (11),
stack-vs-flat debt (11), stack-vs-shuffled ownership (11),
ablations at a=0.5 (3), survival ownership-vs-debt stack a=0,1 (2).

## Falsification and non-claims
Any primary failing reported as failed, not retuned. Parameters and
channels built in by construction: tests conditional signature, not
real economies, not ownership superiority in general. Saturation,
ceiling, or floor reported as found.
