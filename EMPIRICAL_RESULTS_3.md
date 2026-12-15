# Empirical Results 3: Intermediate-Budget Hostile-Composite Ablation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim is made from this study.
Pre-registration frozen and SHA-256 hashed before the run
(`a35fcc4c...`); no pilot, no parameter tuning after the run.

## Calibration

Study 1 saturated at ceiling (full-five hostile survival 0.983).
Study 2 overshot to floor (full-five composite 0.152, zero in five
of six composites). Study 3 kept Study 2's six hostile composite
environments unchanged and set every budget/severity parameter at
the arithmetic midpoint of its Study 1 and Study 2 values, by a
rule registered before running: initial reserve 8.5 + banked,
income 0.10 (scarcity composites 0.045, all_hostile 0.0725),
upkeep 0.025, damage 0.0125 x^2, death at |x| > 2.875, horizon
250, 600 paired seeds per cell (new seed base), all 32
configurations of Skin, Two Memories, Spotlight, Brake, Watcher,
switchable vs fixed upkeep, and six alternative architectures at
equal budget cap.

## Data

- Full five composite survival: **0.559**, between Study 1's
  ceiling and Study 2's floor. By environment:
  drift_lying_delay 1.000, regime_delay_lying 1.000,
  shock_burst_scarcity 0.927, delayed_shock_lying 0.425,
  all_hostile 0.000, noise_scarcity_drift 0.000. The registered
  discrimination check passes (composite inside [0.02, 0.98];
  full-five at 0 or 1 in four, not five, of six environments),
  but environments remain polarised: two ceiling, two floor.
  Contrasts are driven mainly by shock_burst_scarcity and
  delayed_shock_lying, plus leave-one-out rescue in all_hostile.
- Leave-one-out (full minus removed, composite, paired 95% CI):
  Brake +0.404 [0.397, 0.411]; Skin +0.115 [0.106, 0.125];
  Watcher +0.034 [0.027, 0.042]; Spotlight +0.032 [0.022, 0.042];
  Memory **-0.145** [-0.154, -0.136] (removing Memory raised
  survival, chiefly all_hostile +0.625 for the no-Memory cell and
  delayed_shock_lying +0.247: stale feedforward under delay and
  bias flip is a liability in this dynamics, as in Studies 1-2).
- Regret (removed minus full, composite): Brake +1.471,
  Skin +0.322, Watcher +0.280, Spotlight +0.236, Memory -0.138.
- Best cells were sparse and Memory-free: Skin+Spotlight+Brake
  ("10110") composite 0.807; Skin+Brake+Watcher ("10011") 0.786;
  Skin+Spotlight+Brake+Watcher ("10111") 0.703; Skin+Brake
  ("10010") 0.694. Main effects: Brake +0.325, Skin +0.114,
  Spotlight +0.033, Watcher -0.009, Memory -0.086.
  Memory x Watcher interaction -0.030.
- Alternatives (full minus alternative, composite): generalist
  +0.408 [0.401, 0.414] (full far better); resource-only +0.378
  [0.370, 0.387]; single-memory +0.052 [0.045, 0.059];
  robust-no-Watcher +0.034 [0.027, 0.042]; distributed monitor
  +0.015 [0.011, 0.019]; merged memory-watcher **-0.006**
  [-0.009, -0.002] (merged beat full five, as in Study 1).
- Switchable upkeep: survival far above fixed in
  shock_burst_scarcity (+0.927; fixed upkeep bankrupts the full
  configuration) with upkeep paid lower by 7.31 units; in
  all_hostile both modes floor at 0.000 survival, switchable
  upkeep still lower by 0.93. H3 supported on its registered
  terms.

## Verdict against registered falsifiers

- H1 falsified: Memory removal beats full five on composite.
  Brake, Skin, Spotlight, Watcher each separate positively at
  this intermediate budget — the first regime in which four of
  five leave-one-out contrasts are positive and significant.
- H3 supported: switchable upkeep cheaper and survival no worse.
- H4 falsified: Memory x Watcher interaction -0.030, not positive.
- Architecture falsifier triggered again: merged memory-watcher
  matches/beats full five at equal budget. Necessity of five
  *separate* capacities is not supported by this simulation
  either, even in the discriminating intermediate regime.
- What the three studies jointly show: necessity is
  regime-relative. Generous budget: ceiling, little separates.
  Tight budget: carrying all five is a liability, sparse
  Skin+Brake wins. Intermediate budget: Brake and Skin are
  strongly load-bearing, Spotlight and Watcher modestly so,
  Memory as implemented (feedforward from fast/slow EMAs) is
  harmful under delay and regime flip, and merging Memory with
  Watcher loses nothing. The five demands may be real; five
  separate organs, and this Memory mechanism, are not vindicated.
- Defects stated, not retuned: environment polarisation (two
  ceiling, two floor), Memory mechanism is one implementation
  (stale feedforward), simulation only. Next discriminating step
  is measurement validation on real systems, not a fourth
  simulation regime.
