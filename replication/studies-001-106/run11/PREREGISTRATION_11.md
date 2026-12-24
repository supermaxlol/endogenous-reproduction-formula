# Study 11 Pre-registration: Emergence Across Levels

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 11 run. No tuning after run.
Simulation only. No real-system claim.

## Question
Does the same local recursion, iterated with coupling and then with
specialisation, produce level-level capability (tracking a moving,
spatially varying resource gradient under shocks) that isolated
units do not have, at equal unit count and equal initial reserve?
Analogue levels: isolated cells, coupled colony, specialised body.

## Design
64 units on a ring, 600 paired replicates, horizon 200, fresh seed
base 20270701. Target field theta_i(t) = common moving level +
spatial component shared by neighbours. Each unit observes its local
target with noise, moves toward observation, and (where coupled)
toward neighbour mean. Resource capture rewards closeness; movement
and architecture upkeep drain a common reserve. Death: reserve
exhausted or mean absolute tracking error above 2.5 at horizon end
(survival = alive at horizon). Environments: benign (slow target,
rare shocks) and hostile (fast target, frequent shocks), identical
streams across architectures within replicate.
Architectures, equal units and initial reserve:
- isolated: no coupling, uniform sensing noise 0.5, gain 0.30.
- colony: neighbour coupling 0.25, same noise/gain, upkeep
  0.0015 per unit-step.
- body: half sensors (noise 0.15, gain 0.15), half actors
  (noise 0.70, gain 0.45), coupling 0.35, global brake capping
  mean control magnitude, upkeep 0.0035 per unit-step.
- shuffled colony (negative control): colony coupling applied to a
  fixed random permutation of units instead of neighbours; same
  coupling magnitude and upkeep. Destroys locality only.

## Primary confirmatory family (Bonferroni, family of 5, alpha 0.05)
P1 Colony survival exceeds isolated in hostile environment.
P2 Body survival exceeds colony in hostile environment.
P3 Colony exceeds shuffled colony in hostile environment
   (locality, not coupling magnitude, carries the gain).
P4 Body advantage over colony is smaller in benign than hostile
   environment (interaction: specialisation cost without demand).
P5 Colony tracking error below isolated in hostile environment.
Paired contrasts on identical streams; per-test alpha 0.01.

## Secondary exploratory family (BH FDR q = 0.05)
All remaining architecture x environment contrasts, capture,
reserve, error.

## Falsification
- Any primary failing Bonferroni reported as not confirmed.
- If shuffled colony matches colony, emergence-by-locality claim
  for this analogue is falsified; coupling alone would explain it.
- Ceiling/floor saturation reported as defect, not retuned.

## Non-claims
Analogue simulation only. Passing shows local coupling plus
specialisation can generate level capability in this model; it is
not evidence about real cells, colonies, or bodies.
