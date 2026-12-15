# Empirical Results 9: Institutional / Economic Analogue Ablation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation analogue only. No claim about real institutions.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`ab427fd3...`). Same dynamics and midpoint budget as Studies 3-4,
Memory as Study 6 redesigned institutional memory with forgetting,
fresh seed base 20270501, 800 paired seeds, horizon 250. All 32
configurations plus six alternatives at equal budget cap; switchable
vs fixed upkeep. Six institutional environments: demand shock,
credit-freeze scarcity, regulatory drift, delayed policy,
misreporting, regime-switch hostile. Analogue mapping (boundary =
credit/trade gating, Brake = feedback regulation, Watcher = audit /
contestability, etc.) stated in the pre-registration as simulation
structure only, explicitly not a measurement bridge.
Primary family of 5, Bonferroni; secondary BH FDR, exploratory only.

## Data
Full-five composite survival 0.782. By environment: demand shock
1.000, credit-freeze scarcity 1.000, regulatory drift 1.000,
delayed policy 0.975, misreporting 0.715, regime-switch hostile
0.000. Environments polarised into ceiling and floor — a defect of
the registered parameters, reported not retuned; composite
contrasts are driven by the discriminating environments.
Leave-one-out composite: Brake +0.283, Skin +0.198, Spotlight
+0.074, Watcher +0.033, Memory -0.026 (removing institutional memory
still helps, even redesigned with forgetting). Best cell
Skin+Spotlight+Brake 0.849; full five 0.782; merged memory-watcher
0.779. Main effects: Brake +0.187, Skin +0.151, Spotlight +0.052,
Watcher +0.030, Memory -0.018.

## Primary verdicts (Bonferroni, family of 5)
- P1 Brake (regulation) load-bearing: confirmed (+0.283,
  99% CI [0.275, 0.290], adjusted p < 0.001).
- P2 Skin (boundary) load-bearing: confirmed (+0.198,
  CI [0.186, 0.209], adjusted p < 0.001).
- P3 Watcher (audit) pays under misreporting: confirmed (+0.190,
  CI [0.154, 0.226], adjusted p < 0.001).
- P4 Merged non-inferior to five separate: confirmed
  (merged - full = -0.003, CI [-0.007, 0.000], within the 0.01
  margin; full five nominally ahead by 0.003).
- P5 Switchable upkeep: confirmed (upkeep saved 0.827 units,
  survival difference +0.500 on intermittent environments,
  adjusted p < 0.001). Survival leg is inflated by the hostile
  floor under fixed upkeep; reported as such.

## Interpretation
The analogue replicates the earlier pattern: regulation and boundary
load-bearing, audit pays specifically where reports lie, attention
modest, institutional memory as implemented still a liability,
merged architecture non-inferior, switchable upkeep supported,
sparse Skin+Spotlight+Brake best. Necessity of five separate
capacities remains unsupported. Nothing here is evidence about
firms, banks or economies: a real institutional test requires
capacities measured directly (Study 8 logic), not this mapping.
