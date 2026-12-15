# Empirical Results 11: Emergence Across Levels

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`70513926...`). 64 units on a ring, 600 paired replicates,
horizon 200, benign and hostile moving spatial gradient,
architectures isolated / colony (neighbour coupling) / body
(specialised sensors and actors, stronger coupling, global brake,
higher upkeep) / shuffled colony (negative control: same coupling
to a random permutation, locality destroyed), equal units and
initial reserve. Primary family of 5, Bonferroni; secondary BH
FDR, exploratory only.

## Data
- Survival saturated at 1.000 for every architecture in both
  environments. P1-P4 (all survival contrasts) therefore show
  difference 0.000 and are **not confirmed**. Ceiling defect,
  reported as registered, not retuned.
- P5 confirmed: colony hostile tracking error 0.198 vs isolated
  0.222, paired difference 0.024, 95% CI [0.024, 0.024],
  Bonferroni-adjusted p < 0.001.
- Colony also beat shuffled colony on error (0.198 vs 0.239
  hostile; 0.148 vs 0.197 benign) and capture, secondary
  exploratory: locality, not coupling magnitude alone, carried
  the tracking gain in this analogue.
- Body was worse than colony on hostile error (0.261 vs 0.198),
  capture (81.8 vs 88.4), and final reserve (63.1 vs 96.0):
  specialisation as implemented, with its upkeep and brake,
  destroyed value at this scale and demand.
- Secondary: 12/24 contrasts pass BH FDR, exploratory only.

## Verdict
Emergence-by-local-coupling is supported on tracking capability
(colony error below isolated and below shuffled control), but
the registered survival claims are untested by this run because
survival never discriminated, and the body level as implemented
is falsified: adding specialisation, stronger coupling, and a
global brake made the system worse, not better, in both
environments.

## Interpretation
Level capability is not automatic with level addition. Coupling
local units generated a colony-level tracking gain no isolated
unit had; the next level's machinery cost more than it returned
under these demands. A discriminating survival regime and a
body design whose sensors actually feed its actors remain to be
registered separately; neither is claimed here.
