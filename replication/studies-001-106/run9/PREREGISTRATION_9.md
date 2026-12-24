# Study 9 Pre-registration: Institutional / Economic Analogue Ablation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 9 run. No tuning after run.
Simulation only. Analogue, not evidence about real institutions.

## Question
Does the ablation pattern from Studies 1-7 (Brake/Skin load-bearing,
Memory harmful as feedforward, merged >= five separate, switchable
upkeep supported) replicate when the same dynamics are read as an
institutional/economic system, with Memory implemented as redesigned
institutional memory with forgetting (Study 6 mechanism)?

## Analogue mapping (stated, not claimed as bridge)
State x = deviation of liquidity/inventory from target; reserve =
buffer capital. Skin = selective boundary (credit/trade gating
attenuating external shocks). Memory = institutional memory of recent
shock regime, with decay/forgetting and error-weighted trust.
Spotlight = attention allocation over signals (observation noise).
Brake = feedback regulation damping overshoot. Watcher = audit /
contestability correcting misreported state (sensor bias).
This mapping is an analogue for simulation structure only; no real
institution is claimed to instantiate it. That is exactly the
hand-mapping failure this programme refuses in empirical claims.

## Design
- Dynamics/budget as Studies 3-4 midpoint: reserve 8.5 + banked
  unspent cap, income 0.10/step (scarcity variants lower), upkeep
  0.025/capacity switchable with lag and switching cost, damage
  0.0125*x^2, death |x| > 2.875 or reserve <= 0, horizon 250,
  800 paired seeds per cell, fresh seed base 20270501.
- Memory = Study 6 redesigned mechanism (effective-disturbance gain,
  error-weighted trust, decay 0.93 slow / 0.6 fast, no permanent store).
- All 32 configurations, switchable (primary) and fixed upkeep,
  equal budget cap 5 unspent banked; six alternatives at equal cap:
  generalist, merged memory-watcher, single-memory, distributed
  monitor, robust-no-Watcher, resource-only.
- Six institutional environments, fresh parameters: demand_shock,
  credit_freeze_scarcity, regulatory_drift, delayed_policy,
  misreporting (lying reports), regime_switch_hostile. Simultaneous
  demands; delay in delayed_policy, misreporting, regime_switch.

## Primary confirmatory family (Bonferroni, family of 5, alpha 0.05)
Composite = mean survival across six environments, paired seeds.
- P1 Brake (regulation) load-bearing: full - no-Brake > 0.
- P2 Skin (boundary) load-bearing: full - no-Skin > 0.
- P3 Watcher (audit) pays under misreporting: full - no-Watcher
  in misreporting environment > 0.
- P4 Merged memory-watcher non-inferior to five separate:
  merged - full > -0.01.
- P5 Switchable upkeep: on intermittent environments
  (credit_freeze_scarcity, regime_switch_hostile) upkeep paid lower
  than fixed AND survival no worse than fixed - 0.01
  (intersection-union).
Per-test alpha 0.01, 99% CIs.

## Secondary exploratory family (BH FDR q = 0.05)
Other leave-one-outs composite and per environment; alternatives vs
full; main effects; best cells. Exploratory only.

## Falsification
- Primary failures reported as not confirmed in analogue.
- If full composite > 0.98 or < 0.02, contrasts uninformative,
  reported not retuned.
- Necessity of five separate capacities not established whatever
  the outcome; merged/sparse may win.

## Non-claims
Simulation analogue only. No claim about firms, banks, economies.
Real institutional test requires measured capacities (Study 8 logic),
not this mapping.
