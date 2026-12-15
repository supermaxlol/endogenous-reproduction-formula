# Empirical Results 2: Harder Hostile-Composite Ablation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim is made from this study.
Pre-registration frozen and SHA-256 hashed before the run
(`0d0ee046...`); no parameter tuning after the first run.

## Why harder

Study 1 used single-demand environments and survival saturated
in 7 of 8 (ceiling effects). Study 2 used six hostile composite
environments with simultaneous demands (drift + lying sensor +
delay; shock + burst + scarcity; regime switch + delay + lying;
all-hostile; noise + scarcity + drift; delayed shock + lying),
a tighter budget (initial reserve 7 + banked, income
0.08/0.06/0.04, upkeep 0.03, damage 0.015 x^2, death at
|x| > 2.75), horizon 300, 600 paired seeds per cell, all 32
configurations of Skin, Two Memories, Spotlight, Brake,
Watcher, switchable vs fixed upkeep, and six alternative
architectures at equal budget cap.

## Data

- Full five composite survival: **0.152**. By environment:
  shock_burst_scarcity 0.913; all other five composites 0.000.
  The tighter budget overshot: five environments floor for the
  full configuration (reserve exhaustion), replacing Study 1's
  ceiling with a floor. Composite discrimination is therefore
  limited and contrasts below are reported with that defect
  stated, not retuned away.
- Leave-one-out (full minus removed, composite, paired 95% CI):
  Skin +0.099 [0.092, 0.105]; Memory +0.001 [-0.000, 0.001];
  Spotlight 0.000 [-0.002, 0.002]; Brake 0.000 [-0.002, 0.002];
  Watcher 0.000 [0.000, 0.000]. Only Skin separates on survival.
- Regret (removed minus full, composite): Brake +1.350,
  Skin +0.303, Spotlight +0.230, Watcher +0.225, Memory -0.133
  (removing Memory reduced regret again, as in Study 1).
- Best cells were sparse: Skin+Brake only ("10010") composite
  0.645; Spotlight+Brake 0.550; Skin+Brake+Watcher 0.527.
  Banking unspent budget and paying less upkeep beat carrying
  all five under this budget. Main effects: Brake +0.138,
  Skin +0.036, Spotlight -0.064, Watcher -0.098,
  Memory -0.156. Memory x Watcher interaction -0.002.
- Alternatives (full minus alternative, composite): generalist
  +0.003 [0.001, 0.005] (full better); merged memory-watcher
  0.000 (tie); single-memory +0.000 (CI includes 0);
  distributed monitor 0.000 (tie); robust-no-Watcher 0.000
  (tie); resource-only -0.011 [-0.017, -0.006] (resource-only
  beat full five, driven by noise_scarcity_drift survival
  0.955 where full five died by reserve exhaustion).
- Switchable vs fixed upkeep (full five): shock_burst_scarcity
  survival +0.913 for switchable (fixed upkeep bankrupts),
  upkeep saving 1.260; all_hostile survival 0.000 both,
  upkeep saving 0.746.

## Verdict against registered falsifiers

- H1 (full beats each leave-one-out): **falsified** for Memory,
  Spotlight, Brake, Watcher on survival (CIs include 0); Skin
  supported.
- H3 (switchable cheaper, survival not worse): **supported**.
- H4 (Memory x Watcher interaction positive): **falsified**
  (-0.002).
- Architecture falsifier: **triggered**. Merged, distributed,
  and robust-no-Watcher tied full five; resource-only beat it.
  Necessity of five separate capacities is not supported by
  this simulation.
- Ceiling/floor check: composite 0.152 is inside the registered
  (0.02, 0.98) band, but five of six environments floor at
  0.000 for full five, so per-environment discrimination failed.
  This is a defect of the registered parameters, reported as
  such. A Study 3 would need intermediate budget/demand
  calibration registered in advance, not tuned on these results
  beyond choosing a less extreme registered range.

## Interpretation

Under simultaneous demands with a tight budget, carrying all
five capacities at full strength was a liability in this model:
upkeep plus damage exhausted reserve, Memory feedforward again
hurt, and sparse Skin+Brake with banked budget survived best.
This does not refute the capacities; it refutes unconditional
separate necessity and shows budget/demand regime decides.
Watcher, Spotlight, and Brake carried regret rather than
survival here. Exactly-five universality remains not claimed.
