# Empirical Results 26: Debt Viable by Construction Crossover

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registration hashed before the run (SHA-256 `fce0df73...`).
Simulation only, run in radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Design
Debt made viable by construction after Studies 24-25, parameters
chosen analytically before running, no pilot, fresh seed 20271226:
starting buffer 1.2 to 3.0, buffer cap 3.5 to 7.0, shock blocks
10 steps to 2 steps, so one bad shock draw costs about 1.5 buffer
units instead of about 7.5. Payments unchanged: debt fixed
0.65/step, ownership 0.80*max(y,0), upkeep 0.10; mean retained
drift about +0.25/step debt versus +0.10 ownership, retained sd
0.50 versus about 0.10. Otherwise identical: 400 paired replicates,
horizon 200, 64 firms, 8 sectors, 2 regions, 1 market, global
shock-variance share a swept 0 to 1, reporting plus risk-sharing
channels, flat vs nested at equal total coupling, shuffled and
ablation controls. Outcome mean clipped buffer (dead = 0),
steps 50-200.

## Manipulation check: passed
Debt stack survival at a=0 was 0.988, far above the registered
0.70 viability threshold (Study 25: 0.204). At a=1 debt survival
was 0.867; ownership survival was 0.999 at a=0 and 0.999 at a=1.
Debt was viable by construction in this run. The crossover test
therefore measured ordering, not floor distance.

## Result: 2 of 5 primaries confirmed; crossover falsified
Stack score ownership vs debt: a=0: 6.831 vs 6.348; a=0.5: 6.783
vs 6.116; a=1: 6.681 vs 5.596. D(a) rose monotonically from
+0.483 to +1.085 (slope +0.564), the registered direction, but
ownership was ahead at every a, so no crossover. Both regimes sat
near the 7.0 cap: ownership scored 6.83 of a maximum 7.0 at a=0.
Debt's higher mean drift cannot be expressed in a capped-buffer
outcome once both regimes reach the cap; only debt's deaths and
below-cap excursions register. The outcome is at ceiling for
ownership at every a.

- P1 endpoint reversal: NOT confirmed. D(0) = +0.483, D(1) = +1.085.
- P2 monotone slope: CONFIRMED. Slope +0.564, Bonferroni adjusted
  p < 0.001. Ownership advantage widens as shocks become common,
  as registered, from a positive base.
- P3 crossover in [0.1,0.7]: NOT confirmed. No sign change.
- P4 architecture at a=1 ownership: CONFIRMED. Stack beat flat by
  0.082 and shuffled by 0.046 (adjusted p < 0.001). Locality leg
  passed this seed, reversing Study 25's failure.
- P5 ablation at a=1 ownership: NOT confirmed. Removing region
  hurt by 0.097 and market by 0.028, but removing sector improved
  score by 0.029 (no_sector 6.710 vs stack 6.681); at ceiling,
  sector feedback is a small liability in this configuration.
  Lower total coupling in ablations, disclosed.
- Secondary BH FDR: 58 of 59 contrasts passed, exploratory.

## Interpretation
Three consecutive crossover falsifications now have three distinct
diagnosed causes, which is the informative part. Study 24: debt
on the floor at every a. Study 25: debt still not viable at low a
under 10-step blocks. Study 26: debt viable (survival 0.988 at
a=0) and the slope mechanism confirmed strongly, but the
capped-buffer outcome is structurally incapable of showing debt
ahead once ownership reaches the cap, because debt's entire
advantage is higher mean accumulation, which the cap truncates,
while its disadvantage, death scored as zero, is fully counted.
As registered in advance: with the viability check passing and
ownership ahead at every a, the capped-buffer outcome itself is
indicted. A fair crossover test needs an outcome where mean
accumulation counts, for example cumulative retained income, mean
uncapped buffer, or terminal wealth with a non-binding cap, under
new pre-registration and fresh seed. That is a measurement-design
correction, not a retune of this run. The widening slope across
Studies 25-26 (+0.137, +0.564) consistently supports the mechanism
direction: common shocks hurt fixed-payment regimes relatively
more. This does not establish ownership superiority in general.
Simulation only.
