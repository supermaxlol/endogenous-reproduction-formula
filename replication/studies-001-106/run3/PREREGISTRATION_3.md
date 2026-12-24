# Pre-registration: intermediate-budget hostile-composite ablation (Study 3)

Author: Shehzad Ahmed. Date frozen before any Study 3 run: 2026-12-15.
Simulation only. No real-system claim is made from this study.

Motivation: Study 1 (single-demand environments, generous budget)
saturated at ceiling: full-five hostile survival 0.983. Study 2
(hostile composites, tight budget) overshot to floor: full-five
composite survival 0.152, with 0.000 in five of six composites.
Neither regime discriminated necessity well. Study 3 keeps Study 2's
six hostile composite environments unchanged (simultaneous demands
are the hypothesis-relevant feature) and sets every budget/severity
parameter at the arithmetic midpoint of its Study 1 and Study 2
values. This is a pilot-free calibration rule: no Study 3 pilot,
no parameter search, no tuning after the run. Midpoint table:

- Initial reserve: Study 1 10, Study 2 7, Study 3 8.5 (+ banked).
- Base income: 0.12, 0.08, Study 3 0.10 per step.
  Scarcity composites: 0.05, 0.04, Study 3 0.045.
  all_hostile income: midpoint of base and scarcity, 0.0725.
- Upkeep: 0.02, 0.03, Study 3 0.025 per active capacity-step.
- Damage: 0.01, 0.015, Study 3 0.0125 x^2.
- Death threshold: |x| > 3, |x| > 2.75, Study 3 |x| > 2.875
  (or reserve <= 0).
- Horizon: 200, 300, Study 3 250 steps.

## Design
- Full factorial 2^5 over Skin, Two Memories, Spotlight, Brake,
  Watcher. Equal budget cap 5, each present capacity cost 1,
  unspent banked into initial reserve.
- Upkeep modes: switchable (demand-following activation, lag,
  switching cost 0.005) vs fixed (always active), all 32 configs.
- Environments (6), identical to Study 2: drift_lying_delay,
  shock_burst_scarcity, regime_delay_lying, all_hostile,
  noise_scarcity_drift, delayed_shock_lying, with Study 2
  disturbance/bias/delay definitions unchanged. Note: all_hostile
  bias flip at t=150 retained; horizon 250.
- 600 paired seeds per cell (seed base 20261217, new seeds not used
  in Studies 1-2), identical streams across configurations.
- Dynamics as Studies 1-2: x' = 0.92x + influx*d - control; Skin
  scales influx; Two Memories feedforward from fast/slow EMAs;
  Spotlight reduces observation noise; Brake sets stable gain
  (absent: overcorrecting); Watcher subtracts estimated bias.
- Alternatives at equal cap: generalist (0.55 all, cost 5),
  merged memory-watcher (0.8/0.8, cost 5), single-memory,
  distributed monitor (watcher 0.7), robust-no-Watcher (cost 4),
  resource-only (cost 0).

## Outcomes
Survival fraction (kernel proxy), mean squared deviation (regret),
upkeep paid, final reserve. Composite = mean survival across the
6 hostile composites.

## Hypotheses and falsifiers
- H1: full five survival exceeds each leave-one-out on composite.
  Falsifier: any leave-one-out matches/beats full (paired 95% CI
  for full minus leave-one-out includes or lies below 0).
- H3: switchable upkeep < fixed, survival no worse than fixed
  minus 0.01, on intermittent composites (shock_burst_scarcity,
  all_hostile). Falsifier: upkeep not lower or survival drop > 0.01.
- H4: Memory x Watcher interaction positive on composite.
  Falsifier: interaction <= 0.
- Architecture falsifier (simulation level): any alternative
  matches/beats full five on composite at equal budget. Then
  necessity of five separate capacities is not supported by this
  simulation either.
- Discrimination check reported: if full-five composite survival
  > 0.98 or < 0.02, or full-five survival is 0 or 1 in at least
  five of six environments, discrimination is declared inadequate
  and contrasts reported as uninformative, not retuned.
- Per-capacity necessity is environment-relative; no universal
  necessity claim registered.

## Analysis
Paired-seed differences, normal 95% CIs; factorial main effects
and Memory x Watcher interaction from cell means; all 32 cells
and alternatives reported, including any beating full five.
No tuning after first run; bugs logged as deviations with rerun
of all cells.
