# Pre-registration: harder hostile-composite simulation ablation (Study 2)

Author: Shehzad Ahmed. Date frozen before any Study 2 run: 2026-12-15.
Simulation only. No real-system claim is made from this study.
Motivation: Study 1 environments were single-demand and survival
saturated in 7 of 8 (ceiling effects). Study 2 tests necessity
under simultaneous demands and a tighter budget, where separate
capacities are hypothesised to separate from merged/generalist
alternatives. Parameters below were fixed from Study 1's reported
defect (ceiling), before any Study 2 run; no tuning after.

## Design
- Full factorial 2^5 over Skin, Two Memories, Spotlight, Brake,
  Watcher. Equal budget cap 5, each present capacity cost 1,
  unspent banked into initial reserve.
- Tighter budget: initial reserve 7 + banked (Study 1: 10),
  income 0.08/step (0.04 in scarcity composite; Study 1: 0.12/0.05),
  upkeep 0.03 per active capacity-step (Study 1: 0.02),
  damage 0.015 x^2 (Study 1: 0.01), death if |x| > 2.75 or
  reserve <= 0 (Study 1: 3).
- Upkeep modes: switchable (demand-following activation, lag,
  switching cost 0.005) vs fixed (always active), all 32 configs.
- Environments (6), all hostile composites with simultaneous
  demands:
  1. drift_lying_delay: mean disturbance 0.2, sensor bias ramp to
     1.0, 2-step control delay.
  2. shock_burst_scarcity: shocks p=0.02 (+-2), bursts p=0.03
     (+-2.5), income 0.04.
  3. regime_delay_lying: disturbance mean flips +-0.5 every 50
     steps, sensor bias flips +-0.6, 2-step delay.
  4. all_hostile: drift mean 0.15 + shocks p=0.015 (+-2) +
     bursts p=0.02 (+-2.5) + bias ramp to 0.8 with flip at t=150
     to -0.8 + 2-step delay + income 0.06.
  5. noise_scarcity_drift: disturbance sd 0.35, mean 0.15,
     income 0.04, bias ramp to 0.6.
  6. delayed_shock_lying: disturbance sd 0.3, shocks p=0.02,
     bias 1.2 from t=50, 2-step delay.
- Horizon 300 steps, 600 paired seeds per cell (seed base
  20261216), identical disturbance/noise streams across configs.
- Dynamics as Study 1: x' = 0.92x + influx*d - control; Skin
  scales influx; Two Memories feedforward from fast/slow EMAs;
  Spotlight reduces observation noise; Brake sets stable gain
  (absent: overcorrecting); Watcher subtracts estimated bias.
- Alternatives at equal cap: generalist (0.55 all, cost 5),
  merged memory-watcher (0.8/0.8, cost 5), single-memory,
  distributed monitor (watcher 0.7), robust-no-Watcher (cost 4),
  resource-only (cost 0).

## Outcomes
Survival fraction (kernel proxy), mean squared deviation
(regret), upkeep paid, final reserve. Composite = mean survival
across all 6 environments (all hostile by construction).

## Hypotheses and falsifiers
- H1: full five survival exceeds each leave-one-out on composite.
  Falsifier: any leave-one-out matches/beats full (paired 95% CI
  for full minus leave-one-out includes or lies below 0).
- H3: switchable upkeep < fixed, survival no worse than fixed
  minus 0.01, on intermittent composites (shock_burst_scarcity,
  all_hostile). Falsifier: upkeep not lower or survival drop
  > 0.01.
- H4: Memory x Watcher interaction positive on composite.
  Falsifier: interaction <= 0.
- Architecture falsifier (simulation level): any alternative
  matches/beats full five on composite at equal budget. Then
  necessity of five separate capacities is not supported by
  this simulation either.
- Ceiling/floor check reported: if full-five composite survival
  > 0.98 or < 0.02, discrimination is declared inadequate and
  contrasts are reported as uninformative, not retuned.
- Per-capacity necessity is environment-relative; no universal
  necessity claim registered.

## Analysis
Paired-seed differences, normal 95% CIs; factorial main effects
and Memory x Watcher interaction from cell means; all 32 cells
and alternatives reported. No tuning after first run; bugs
logged as deviations with rerun of all cells.
