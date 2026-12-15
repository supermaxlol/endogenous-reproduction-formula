# Empirical Results 27: Integrated Nested Model

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Pre-registration hashed before the run (SHA-256 `f4db2c26...`).
Simulation only, run in radCAD 0.14.0. No real-economy, market,
life, or consciousness claim. No tuning after the run.

## Why integrated
Studies 1-25 isolated one mechanism at a time for identification.
This study assembles the validated mechanisms in one model and
ablates inside the full system: nested sector/region/market
layers with fast aggregation, sparse five demands (boundary,
decaying memory, attention, brake, audit), switchable upkeep,
capture with contestability, upstream exposure redesign versus
willpower, reflexive price feedback, and ownership versus debt.
64 firms, 8 sectors, 2 regions, 1 market, 400 paired replicates,
horizon 200, global shock share 0.7, sparse sensors with dropout.
Outcome mean clipped buffer (dead = 0), steps 50-200, net of costs.

## Result: 6 of 6 primaries confirmed, with saturation caveats
Full model score 3.402, survival 0.988. Scores: flat 3.302,
shuffled 3.393, isolated 3.138, no_skin 2.854, no_brake 3.370,
no_spotlight 3.400, fixed_upkeep 3.396, five_separate 3.356,
capture_uncontested 3.309, capture_contested 3.388, debt 1.951,
willpower 3.386, no_audit/no_watcher 0.923 (survival 0.000).

- P1 full beats flat: +0.100, CI [0.087, 0.113], adjusted p < 0.001.
- P2 full beats no_audit: +2.479, CI [2.447, 2.511], adjusted p < 0.001.
- P3 full beats fixed_upkeep: +0.005, CI [0.004, 0.006], adjusted p < 0.001.
- P4 contested beats uncontested capture: +0.079, CI [0.072, 0.087],
  adjusted p < 0.001.
- P5 ownership beats debt: +1.451, CI [1.374, 1.528], adjusted p < 0.001.
- P6 sparse beats five_separate: +0.046, CI [0.041, 0.050],
  adjusted p < 0.001.
- Secondary BH FDR: 16 of 16 contrasts passed, exploratory.

## Ablation reading inside the full model
Load-bearing, in order: audit/watcher (removal is fatal as
implemented: ledger gap grows unbounded and kills every firm,
so the magnitude is a calibration property, not a measured
effect size), boundary/Skin (-0.548), debt payment form (-1.451
versus ownership), capture without contestability (-0.093
versus full), flat instead of nested (-0.100), five-separate
standing upkeep (-0.046), brake (-0.032), upstream redesign
versus willpower (+0.016 for upstream), switchable upkeep
(+0.005), spotlight (+0.002). Locality: shuffled scored 3.393
versus full 3.402, a small score gap, and shuffled survival
0.9885 marginally exceeded full 0.9883.

Memory again did not pay inside the integrated model:
no_memory 3.404 and permanent_memory 3.404 both marginally
beat decaying memory in the full model 3.402. The differences
are tiny and the buffer cap at 3.5 saturates most arms near
the ceiling (full survival 0.988), so small contrasts are
compressed and magnitudes for audit and debt are floor/ceiling
properties of this calibration. Ordering and sign are the
supported content; effect sizes are not credible quantities.

## Interpretation
Assembled, the mechanisms retain their separate-study signs:
nested beats flat at high global share, audit prevents
detachment death, switchable upkeep saves cost, contestability
restores capture losses, state-contingent payment retains the
viability kernel fixed payment loses, and sparse architecture
beats separately maintained capacities. Memory remains the
exception: even decaying memory adds no measurable value once
nested reporting already carries the signal. Next step is a
discriminating calibration away from ceiling/floor and then
measurement validation on real systems, not further tuning.
Simulation only.
