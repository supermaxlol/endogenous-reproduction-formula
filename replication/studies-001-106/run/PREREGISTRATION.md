# Pre-registration: simulation ablation (Stage 1)

Author: Shehzad Ahmed. Date frozen before any run: 2026-12-15.
Protocol: ../PROTOCOL.md section 5. This is simulation only.
No real-system claim is made from this study.

## Design
- Full factorial 2^5 over Skin, Two Memories, Spotlight, Brake, Watcher.
- Equal budget cap: each present capacity costs 1 budget unit;
  total cap 5; unspent budget is banked into initial reserve and
  reported. Upkeep 0.02 per active capacity-step.
- Upkeep modes: switchable (activation follows demand with lag,
  switching cost 0.005 per unit activation change) vs fixed
  (always active). Main ablation uses switchable; fixed run for
  comparison on all 32 configurations.
- Environments (8): benign, shock, drift, delayed feedback,
  lying sensor, burst exposure, scarcity, regime switch.
- Horizon 200 steps, 400 paired seeds per cell (seed base 20261215),
  identical disturbance/noise streams across configurations.
- Dynamics: deviation x, reserve R; x' = 0.92x + influx*d - control;
  death if |x| > 3 or R <= 0. Skin scales influx; Two Memories
  feedforward-predict disturbance from fast/slow EMAs; Spotlight
  reduces observation noise; Brake sets stable feedback gain
  (absent: overcorrecting gain); Watcher estimates and subtracts
  sensor bias. Income 0.12/step (0.05 scarcity); damage 0.01 x^2.
- Alternatives at equal cap: generalist (all functions at 0.55
  strength, cost 5), merged memory-watcher, single-memory,
  distributed monitor, robust-no-Watcher, resource-only.

## Outcomes
Survival fraction (kernel proxy: fraction of sampled starts viable
for full horizon), mean squared deviation (regret), upkeep paid,
final reserve. Recovery time omitted: no registered recovery event
definition survived design review; recorded as deviation from
protocol outcome list, decided before running.

## Hypotheses and falsifiers
- H1: full five survival exceeds each leave-one-out on the hostile
  composite (shock, drift, delayed, lying, burst, regime).
  Falsifier: any leave-one-out matches or beats full (paired 95% CI
  for full minus leave-one-out includes or lies below 0).
- H2: full five need not win benign or scarcity (upkeep/banking).
  No falsifier; reported either way.
- H3: switchable upkeep paid < fixed, survival no worse than
  fixed minus 0.01, on intermittent environments (shock, burst,
  regime). Falsifier: upkeep not lower, or survival drop > 0.01.
- H4: Memory x Watcher interaction positive on regime+lying
  survival. Falsifier: interaction <= 0.
- Architecture falsifier (simulation level): any alternative
  architecture matches or beats full five on hostile composite
  survival at equal budget. Then necessity of the five as separate
  capacities is not supported by this simulation, whatever the
  factorial effects show.
- Per-capacity necessity is environment-relative: a capacity whose
  removal costs nothing in an environment is reported not necessary
  there. No universal necessity claim is registered.

## Analysis
Paired-seed differences with normal 95% CIs; factorial main effects
and Memory x Watcher interaction from cell means; all 32 cells and
all alternatives reported, including any that beat the full five.
No parameter tuning after first run; bugs, if found, logged as
deviations with rerun of all cells.
