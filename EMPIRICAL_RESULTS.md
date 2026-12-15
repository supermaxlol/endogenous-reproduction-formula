# Empirical Results — Stage 1 Simulation Ablation

Author: Shehzad Ahmed. Run: 2026-12-15. **Simulation only.**
No real-system result is claimed here. Bacterial data were not used;
Stage 2 remains gated on measurement validation (see EMPIRICAL.md).

## Pre-registration

Protocol and analysis plan were frozen and hashed before the first
run (SHA-256 of the pre-registration:
`05f7a4e1cc9790d6d31d7c5e6f54c41b450e18d4f65760765649eba30c557903`;
protocol:
`d5f1005f1cb2c87b2b5d74448a5447592e8fe6a5e269a1a9bf37018dd68dfa04`).
Design: full factorial 2^5 over Skin, Two Memories, Spotlight,
Brake, Watcher; equal budget cap 5 units, unspent budget banked
into reserve; switchable vs fixed upkeep; 8 environments (benign,
shock, drift, delayed feedback, lying sensor, burst, scarcity,
regime switch); 400 paired seeds per cell; horizon 200 steps.
Alternatives at equal cap: generalist, merged memory-watcher,
single-memory, distributed monitor, robust-no-Watcher,
resource-only. No parameters were tuned after the first run.

## Headline data

Full-five survival: 1.000 in benign, shock, drift, lying, burst,
scarcity and regime; 0.897 under delayed feedback. Hostile
composite (shock, drift, delayed, lying, burst, regime): 0.983.

Leave-one-out, hostile composite, full minus removed
(paired 95% CI):

| Removed | Difference | 95% CI |
|---|---|---|
| Skin | +0.092 | [0.083, 0.101] |
| Two Memories | **-0.014** | [-0.019, -0.009] |
| Spotlight | +0.084 | [0.075, 0.092] |
| Brake | +0.150 | [0.145, 0.155] |
| Watcher | 0.000 | [0.000, 0.000] |

Alternatives, hostile composite, full minus alternative:
generalist +0.150 [0.145, 0.155]; merged memory-watcher
**-0.005 [-0.009, -0.0004]**; single-memory +0.028 [0.022, 0.035];
distributed monitor 0.000; robust-no-Watcher 0.000;
resource-only +0.303 [0.291, 0.314]. Best cells overall were
10111 and 10110 (no Memory, with/without Watcher) at 0.997 hostile
survival, above the full five at 0.983.

Factorial main effects on hostile survival: Skin +0.092,
Memory -0.012, Spotlight +0.081, Brake +0.116, Watcher +0.003.
Memory x Watcher interaction: +0.0006 hostile, +0.0003 on
regime+lying — positive as registered, but negligible in size.

Switchable vs fixed upkeep (full five): survival identical in
shock, burst, regime, drift and benign. Upkeep paid was far lower
switchable where demand is intermittent (fixed minus switchable:
shock 17.0, burst 17.6, benign 17.7 units over the horizon),
equal in regime (demand always on), and only 0.7 lower in drift.

Secondary outcome (regret, mean squared deviation): Watcher
removal barely moved survival but multiplied regret — drift
0.021 to 0.576, lying sensor 0.062 to 0.851, regime 0.035 to
0.267. Memory removal improved delayed-feedback regret
(1.140 to 0.912) and survival (0.897 to 0.980): feedforward
prediction is stale under a two-step control delay in this model.

## Verdict against registered criteria

- **H1 falsified.** Removing Memory *improved* hostile survival;
  removing Watcher changed survival not at all. Skin, Spotlight
  and Brake removals cost survival as predicted, concentrated in
  delayed feedback (and burst for Skin/Spotlight).
- **Architecture falsifier triggered (simulation level).** Merged
  memory-watcher beat the full five; distributed monitor and
  robust-no-Watcher tied it. Necessity of five *separate*
  capacities is therefore **not supported by this simulation**.
- **H3 partly supported.** Switchable upkeep cost much less at
  equal survival under intermittent demand; no saving when demand
  is constant, as the model itself predicts.
- **H4 negligible.** Interaction sign as registered, size ~0.
- **Ceiling effects limit discrimination.** Survival saturated at
  1.000 in seven of eight environments for the full five, so most
  contrasts were decided by delayed feedback alone. This is a
  defect of the registered parameter ranges, reported as found;
  parameters were not retuned to rescue the hypotheses.

## What this does and does not show

It shows, inside this model: Brake/Skin/Spotlight carry survival
under delay and burst; Watcher carries accuracy (regret), not
survival, at these bias magnitudes; Memory feedforward can harm
under delay; merged and distributed variants are competitive at
equal budget; switchable upkeep saves cost under intermittency.

It does not show anything about cells, firms or economies. The
next registered step is a harder parameter regime (registered in
advance, not tuned on these results) plus Stage 2 measurement
validation before any real-system prediction.
