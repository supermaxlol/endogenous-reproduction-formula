# Study 5 Pre-registration: Slow-Environment Memory Test

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 5 run. No tuning after run.

## Question
Studies 1-4 found Memory as implemented harmful, in fast-changing /
delayed / bias-flipping environments. Hypothesis: memory value is
timescale-relative. When environment and system change slowly, past
distinctions remain decision-relevant and memory should pay; when
change is fast, stale feedforward should hurt.

## Design
- Same dynamics, budget and death rule as Studies 3-4 (reserve
  8.5 + banked unspent cap, income 0.10/step, upkeep 0.025/capacity
  switchable with activation lag and switching cost, damage
  0.0125*x^2, death |x| > 2.875 or reserve <= 0, horizon 250,
  800 paired seeds per cell, fresh seed base 20270201).
- All 32 configurations of Skin, Memory, Spotlight, Brake, Watcher
  (switchable upkeep primary; fixed upkeep run for completeness),
  plus six alternatives at equal budget cap as in Study 4.
- Environment: disturbance d_t = mu_t + noise(0, 0.25) + bursts
  (1% chance, +/-2.0). Regime mean mu_t = +/-0.45, sign flips with
  dwell length L steps (initial sign random per seed, flip times
  jittered by seed). Sensor bias zero, to isolate memory from
  Watcher. Control applied with 2-step delay, as in the delayed
  environments where Memory was harmful.
- Timescale sweep (dwell L): 2, 5, 10, 20, 40, 80, 160, 100000
  (effectively constant regime). Paired streams across
  configurations within each timescale; independent across timescales.
- Primary outcome: survival. Secondary: regret (mean x^2 while alive).

## Primary confirmatory family (Bonferroni, family of 4, alpha 0.05)
Memory leave-one-out effect E(L) = survival(full five) -
survival(full five minus Memory) at dwell L, paired by seed.
- P1 Trend: E(L) increases with log2(L); slope > 0
  (regression of per-seed paired differences on log2 dwell,
  constant-regime coded as L = 500).
- P2 Slow memory pays: E at slowest two timescales (160, constant)
  pooled > 0.
- P3 Fast memory hurts: E at fastest two timescales (2, 5)
  pooled < 0.
- P4 Crossover contrast: E(slowest two) - E(fastest two) > 0.
Per-test alpha 0.0125, 98.75% CIs reported (99% shown rounded).

## Secondary exploratory family (BH FDR q = 0.05)
E(L) at each of 8 timescales; leave-one-out for other four
capacities pooled across timescales; full five vs each alternative
pooled; Memory regret contrast by timescale. Exploratory only.

## Falsification
- If P1 or P4 fails, timescale-relativity of memory value is not
  supported in this dynamics.
- If P2 fails, memory does not pay even when environment is
  effectively constant, and the implementation, not only the
  regime, is indicted.
- If P3 fails, earlier harm does not replicate at fast timescale
  in this isolated design.
- Ceiling/floor polarisation, if present, is reported as a defect,
  not retuned away.

## Non-claims
Simulation only. One memory implementation (fast/slow EMA
feedforward). No real-system claim. Necessity of five separate
capacities is not tested by this study except exploratorily.
