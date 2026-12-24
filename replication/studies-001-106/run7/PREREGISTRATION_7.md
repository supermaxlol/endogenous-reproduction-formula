# Study 7 Pre-registration: Regime-Identity Memory Test

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 7 run. No tuning after run.

## Question
Studies 5-6 falsified memory-as-feedforward: predicting the
continuous disturbance and cancelling it harmed survival at every
timescale, even after decay, forgetting, error-weighted trust and
effective-disturbance gain (harm cut ~10x, still negative). The
remaining memory hypothesis is different in kind: memory stores
regime identity and decision-relevant distinctions, not a
feedforward signal. Which regime am I in, and what does that regime
require, is a classification that can persist while the exact
disturbance value is not predicted at all. Study 7 tests that
mechanism on fresh streams.

## Regime-identity memory (specified a priori, not optimised)
State: belief log-odds b that the regime mean is +0.45 rather
than -0.45; no continuous disturbance estimate is stored.
- Update: each step, evidence e = d_t (observed disturbance);
  log-likelihood-ratio increment for Gaussian noise sd 0.25 and
  means +/-0.45 is (2*0.45/0.25^2)*d_t, scaled down by 0.25 to
  allow for bursts/outliers: b += 0.25*(0.9/0.0625)*d_t
  = 3.6*d_t, then forgetting: b = 0.97*b before update, so
  identity evidence decays and old regimes are forgotten.
  b clipped to [-6, 6].
- Identity: regime_hat = sign(b); confidence = |tanh(b/2)|
  (posterior margin). Distinction stored is only which regime
  and how sure, nothing else.
- Action: regime-specific setpoint offset only, gated by
  confidence: mem_term = eff_memory * 0.7/(1+0.8*eff_skin)
  * 0.45 * tanh(b/2). At full confidence this cancels 70% of
  the regime mean component reaching the state after Skin;
  at zero confidence it does nothing. It never cancels noise,
  bursts, or the within-regime deviation, unlike feedforward.
- No permanent store: belief decays at 0.97/step toward
  uncertainty; a regime flip is relearned from evidence.

## Design
- Identical dynamics, budget, death rule, environments and sweep
  to Studies 5-6: reserve 8.5 + banked unspent cap, income
  0.10/step, upkeep 0.025/capacity switchable with activation
  lag and switching cost, damage 0.0125*x^2, death |x| > 2.875
  or reserve <= 0, horizon 250, 800 paired seeds per cell,
  fresh seed base 20270401 (streams not reused).
- All 32 configurations of Skin, Memory, Spotlight, Brake,
  Watcher with regime-identity Memory (switchable upkeep
  primary; fixed upkeep for completeness), plus alternatives at
  equal budget cap: generalist, merged memory-watcher,
  single-memory (belief decay 0.90, faster forgetting),
  distributed monitor, robust-no-Watcher, resource-only,
  redesigned_memory_full (Study 6 mechanism, same streams),
  old_memory_full (Study 5 mechanism, same streams).
- Environment: disturbance d_t = mu_t + noise(0, 0.25) + bursts
  (1% chance, +/-2.0); regime mean mu_t = +/-0.45 flipping with
  dwell L in 2, 5, 10, 20, 40, 80, 160, effectively constant;
  sensor bias zero; 2-step control delay throughout.
- Primary outcome: survival. Secondary: regret (mean x^2 alive).
- E_regime(L) = survival(full five, regime-identity) -
  survival(full five minus Memory), paired by seed.
  E_new6(L), E_old(L) likewise for comparators.

## Primary confirmatory family (Bonferroni, family of 4, alpha 0.05)
- P1 Slow regime-identity memory pays: E_regime at slowest two
  timescales (160, constant) pooled > 0.
- P2 Regime-identity beats redesigned feedforward: survival(full
  regime-identity) - survival(redesigned_memory_full) pooled
  across all 8 timescales > 0.
- P3 Trend: E_regime(L) increases with log2(L); slope > 0
  (per-seed regression, constant coded L = 500).
- P4 Fast harm reduced vs old: E_regime at fastest two
  timescales (2, 5) pooled minus E_old at fastest two pooled > 0.
Per-test alpha 0.0125, 98.75% CIs reported.

## Secondary exploratory family (BH FDR q = 0.05)
E_regime(L) each timescale; E_new6(L), E_old(L) each timescale;
leave-one-out other four capacities pooled; full regime-identity
vs each alternative pooled; Memory regret contrast by timescale.
Exploratory only.

## Falsification
- If P1 fails, regime-identity memory still does not pay in slow
  environments in this dynamics; memory value claim withdrawn
  for this mechanism family too, not rescued by regime choice.
- If P2 fails, identity storage is not an improvement on
  redesigned feedforward on identical streams.
- If P3/P4 fail, timescale-relativity / harm-reduction claims
  are not supported as registered.
- Ceiling/floor polarisation (e.g. dwell-5 resonance), if
  present, is reported as a defect, not retuned away.
- Parameters fixed a priori above; any search after seeing
  results is a new study requiring fresh holdout streams.

## Non-claims
Simulation only. One regime-identity mechanism. No real-system
claim. Necessity of five separate capacities is not established
by this study whatever the outcome; merged/sparse alternatives
may win.
