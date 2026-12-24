# Pre-registration 27: Integrated Nested Model

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Registered and hashed before running. Simulation only.

## Question
Do mechanisms identified separately in Studies 1-25 still add
capability when assembled in one integrated radCAD model, and
which components are load-bearing under ablation inside the
full model rather than in isolation?

## Model
64 firms in 8 sectors in 2 regions in 1 market, 400 paired
replicates, horizon 200, fresh seed 20271227, shared streams
across arms. Global shock-variance share 0.7, ten-step blocks,
sparse sector sensors with dropout. Nested reporting with fast
aggregation (rate 0.80) and feedback weights 0.18/0.08/0.04.
Components, each switchable for ablation: boundary attenuation
(Skin), decaying regime memory with forgetting (rate 0.93),
attention-weighted sensing (Spotlight), action cap (Brake),
ledger audit every 10 steps (Watcher), switchable upkeep paid
only under demand, capture extraction with contestability,
upstream exposure redesign versus per-event willpower cost,
reflexive price feeding back into output, and state-contingent
ownership payment versus fixed debt payment. Sparse architecture
is the full model; five-separate adds extra standing upkeep for
separately maintained capacities at equal function.

Outcome: mean clipped buffer, dead = 0, steps 50-200, net of
all costs. Secondary: survival at horizon.

## Arms
full, flat, shuffled, no_skin, no_memory, permanent_memory,
no_spotlight, no_brake, no_watcher, fixed_upkeep, no_audit,
capture_uncontested, capture_contested, debt, willpower,
five_separate, isolated.

## Primary family (Bonferroni, 6 tests)
P1 full beats flat.
P2 full beats no_audit.
P3 full beats fixed_upkeep.
P4 capture_contested beats capture_uncontested.
P5 full (ownership) beats debt.
P6 sparse full beats five_separate.

## Secondary
All other paired contrasts, Benjamini-Hochberg FDR q = 0.05,
exploratory. No tuning after the run. Falsified primaries are
reported as falsified. Simulation only: no real-economy,
market, life, or consciousness claim.
