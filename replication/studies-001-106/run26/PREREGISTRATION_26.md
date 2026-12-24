# Study 26 Pre-registration: Debt Viable by Construction Crossover

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 26 run. No tuning after run.
Simulation only, run in radCAD 0.14.0. No real-economy, market,
life, or consciousness claim.

## Question and construction change
Studies 24-25 falsified the ownership-vs-debt crossover because debt
was not viable even at global share a=0: starting buffer 1.2 with
10-step correlated shock blocks meant one bad block (retained about
-0.75/step for 10 steps) killed a firm regardless of positive mean
drift, and absorbing death plus the buffer cap truncated debt's mean
advantage. Study 26 makes debt viable by construction, parameters
chosen analytically before running, no pilot, fresh seed 20271226:
starting buffer raised 1.2 to 3.0, buffer cap raised 3.5 to 7.0
(proportional, so the cap does not bind earlier relative to start),
and shock blocks shortened 10 steps to 2 steps, so a single bad
shock draw costs about 1.5 buffer units instead of about 7.5.
Payments unchanged from Study 25: debt fixed 0.65/step, ownership
0.80*max(y,0), upkeep 0.10; mean retained drift about +0.25/step
debt versus +0.10 ownership, retained sd 0.50 versus about 0.10.
Analytic expectation: at low a, pooling diversifies local shocks and
the larger buffer absorbs 2-step bad blocks, so debt's mean advantage
is realised (debt viable and ahead, D(0)<0); at high a the common
shock cannot be pooled away and fixed-payment retained variance
still kills buffers where state-contingent payments fall with income
(D(1)>0). Predicted crossover of D(a) = score(ownership,stack,a) -
score(debt,stack,a) inside [0.1,0.7], slope positive.

Manipulation check (reported, not a primary): debt stack survival
at a=0 at least 0.70. If it fails, the crossover test is reported as
still not viable-by-construction and no ordering claim is made.

## System
Identical to Study 25 except starting buffer, cap, block length,
and seed: 400 paired replicates, horizon 200, shared streams.
64 firms, 8 sectors, 2 regions, 1 market. Sweep a in {0,0.1,...,1.0}.
Income y = 1 + 0.5*(sqrt(1-a)*local + sqrt(a)*global + sector
offset +/-0.3), shocks redrawn every 2 steps. Upkeep 0.10, buffer
starts 3.0, capped 7.0, death absorbing below 0. Reporting channel
(sparse sector sensors, dropout 0.25, noise sd 0.3, layer update
0.80, feedback flat 0.30 vs 0.18/0.08/0.04, mismatch cost
0.03*(estimate-target)^2) and risk-sharing transfers (flat 0.15 vs
pools 0.09/0.04/0.02, alive only) as Studies 24-25, equal total
coupling flat vs stack. Outcome: mean clipped buffer (dead=0),
steps 50-200. radCAD Model/Simulation state-update blocks, one run
per arm per sweep value.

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
Same 59 contrasts as Studies 24-25: adjacent D increments (10),
ownership-vs-debt flat each a (11), stack-vs-flat ownership (11),
stack-vs-flat debt (11), stack-vs-shuffled ownership (11),
ablations at a=0.5 (3), survival ownership-vs-debt stack a=0,1 (2).

## Falsification and non-claims
Any primary failing reported as failed, not retuned. Parameters and
channels built in by construction: tests conditional signature, not
real economies, not ownership superiority in general. Saturation,
ceiling, or floor reported as found. If debt wins at every a, that
is reported as crossover falsified in the opposite direction; if
ownership wins at every a despite the viability check passing, the
capped-buffer outcome itself is indicted as structurally truncating
debt's mean advantage.
