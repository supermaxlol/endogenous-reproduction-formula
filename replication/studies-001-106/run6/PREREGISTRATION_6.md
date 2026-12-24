# Study 6 Pre-registration: Redesigned Memory Test

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 6 run. No tuning after run.

## Question
Study 5 falsified slow-environment memory value for the old
implementation at every timescale and indicted the mechanism:
feedforward gain tuned to the raw disturbance over-cancels the
effective disturbance (Skin already divides it), prediction carries
filtered noise through a 2-step delay, and trust never falls when
prediction error rises. Permanent memory is also the wrong model:
what is learned early must decay, be revised, and be forgotten as
the system and environment change. Study 6 tests a redesigned
memory mechanism, specified from that diagnosis before the run,
against the same registered timescale sweep.

## Redesigned memory (specified a priori, not optimised)
State: fast estimate, slow estimate, error tracker.
- Prediction: pred = 0.6*fast + 0.4*slow (as before, to isolate
  the redesign; single-memory alternative uses fast only).
- Effective-disturbance gain: memory control term is
  eff_memory * trust * 0.7/(1 + 0.8*eff_skin) * pred, i.e. a 0.7
  cancellation fraction of the disturbance that actually reaches
  the state after Skin, not of the raw disturbance. Old term was
  0.7*eff_memory*pred regardless of Skin.
- Error-weighted trust: err = d_t - pred (prediction before update);
  err_ema = 0.9*err_ema + 0.1*err^2, initialised at 0.1;
  trust = 1/(1 + err_ema/0.45^2). Trust falls after regime flips
  and bursts, recovers as errors decay.
- Decay / forgetting: fast = 0.6*fast + 0.4*d_t;
  slow = 0.93*slow + 0.07*d_t (faster forgetting than the old
  0.95/0.05 slow timescale); error tracker itself decays at 0.9.
  No permanent store: every trace decays geometrically.

## Design
- Identical dynamics, budget, death rule, environments and sweep
  to Study 5: reserve 8.5 + banked unspent cap, income 0.10/step,
  upkeep 0.025/capacity switchable with activation lag and
  switching cost, damage 0.0125*x^2, death |x| > 2.875 or
  reserve <= 0, horizon 250, 800 paired seeds per cell, fresh
  seed base 20270301 (streams not reused from Study 5).
- All 32 configurations of Skin, Memory, Spotlight, Brake,
  Watcher with redesigned Memory (switchable upkeep primary;
  fixed upkeep for completeness), plus alternatives at equal
  budget cap: generalist, merged memory-watcher, single-memory,
  distributed monitor, robust-no-Watcher, resource-only, and
  old_memory_full (full five with the Study 5 memory mechanism,
  same streams, direct mechanism comparator).
- Environment: disturbance d_t = mu_t + noise(0, 0.25) + bursts
  (1% chance, +/-2.0); regime mean mu_t = +/-0.45 flipping with
  dwell L in 2, 5, 10, 20, 40, 80, 160, effectively constant;
  sensor bias zero; 2-step control delay throughout.
- Primary outcome: survival. Secondary: regret (mean x^2 alive).
- E_new(L) = survival(full five, redesigned) -
  survival(full five minus Memory), paired by seed.
  E_old(L) likewise against old_memory_full.

## Primary confirmatory family (Bonferroni, family of 4, alpha 0.05)
- P1 Slow redesigned memory pays: E_new at slowest two
  timescales (160, constant) pooled > 0.
- P2 Redesign beats old mechanism: survival(full redesigned) -
  survival(old_memory_full) pooled across all 8 timescales > 0.
- P3 Trend: E_new(L) increases with log2(L); slope > 0
  (per-seed regression, constant coded L = 500).
- P4 Fast harm reduced: E_new at fastest two timescales (2, 5)
  pooled minus E_old at fastest two pooled > 0.
Per-test alpha 0.0125, 98.75% CIs reported.

## Secondary exploratory family (BH FDR q = 0.05)
E_new(L) at each timescale; E_old(L) at each timescale;
leave-one-out for other four capacities pooled; full redesigned
vs each alternative pooled; Memory regret contrast by timescale.
Exploratory only.

## Falsification
- If P1 fails, redesigned memory still does not pay in slow
  environments in this dynamics; memory value claim withdrawn
  for this mechanism family, not rescued by regime choice.
- If P2 fails, the redesign is not an improvement on the old
  mechanism on identical streams.
- If P3/P4 fail, timescale-relativity / harm-reduction claims
  are not supported as registered.
- Ceiling/floor polarisation (e.g. dwell-5 resonance in Study 5),
  if present, is reported as a defect, not retuned away.
- Parameters above were fixed from the Study 5 mechanism
  diagnosis before this run; any parameter search after seeing
  results would be a new study requiring fresh holdout streams.

## Non-claims
Simulation only. One redesigned mechanism. No real-system claim.
Necessity of five separate capacities is not established by this
study whatever the outcome; merged/sparse alternatives may win.
