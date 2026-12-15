# Empirical Results 6: Redesigned Memory Test

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim is made from this study.
Pre-registration frozen and SHA-256 hashed before the run
(`a689ddb0...`); no tuning after the run. Fresh seed base
20270301; streams not reused from Study 5.

## Why a redesigned memory

Study 5 falsified slow-environment memory value for the old
implementation at every timescale and indicted the mechanism:
feedforward gain tuned to the raw disturbance over-cancels the
effective disturbance (Skin already divides it), prediction
carries filtered noise through a 2-step delay, and trust never
falls when prediction error rises. Permanent memory is also the
wrong model: what is learned early must decay and be forgotten
as the system and environment change; a childhood model frozen
into adulthood is a liability. Study 6 specified a redesigned
memory from that diagnosis, before the run:

- Effective-disturbance gain: memory term
  eff_memory * trust * 0.7/(1 + 0.8*eff_skin) * pred, a 0.7
  cancellation fraction of the disturbance reaching the state
  after Skin (old: 0.7*eff_memory*pred regardless of Skin).
- Error-weighted trust: err_ema = 0.9*err_ema + 0.1*err^2 with
  err = d_t - pred; trust = 1/(1 + err_ema/0.45^2). Trust falls
  after regime flips and bursts, recovers as errors decay.
- Decay / forgetting: fast = 0.6*fast + 0.4*d_t;
  slow = 0.93*slow + 0.07*d_t (faster forgetting than the old
  0.95/0.05); error tracker decays at 0.9. No permanent store.

Same dynamics, budget, environments and dwell sweep
(2, 5, 10, 20, 40, 80, 160, effectively constant) as Study 5,
800 paired seeds, horizon 250, all 32 configurations with
redesigned Memory, six alternatives, plus old_memory_full
(full five, old mechanism, identical streams) as direct
mechanism comparator. E_new(L) = survival(full redesigned) -
survival(full minus Memory); E_old(L) likewise. Primary family
of 4, Bonferroni; secondary Benjamini-Hochberg FDR q = 0.05.

## Data: Memory leave-one-out by timescale

| Dwell L | Full redesigned | No Memory | E_new(L) | E_old(L) same streams |
|---|---|---|---|---|
| 2 | 0.964 | 0.970 | -0.006 | -0.149 |
| 5 | 0.000 | 0.000 | 0.000 | 0.000 |
| 10 | 0.856 | 0.908 | -0.051 | -0.363 |
| 20 | 0.848 | 0.895 | -0.048 | -0.288 |
| 40 | 0.835 | 0.885 | -0.050 | -0.314 |
| 80 | 0.866 | 0.894 | -0.028 | -0.258 |
| 160 | 0.904 | 0.936 | -0.033 | -0.189 |
| constant | 0.913 | 0.936 | -0.024 | -0.119 |

The redesign removes most of the harm: E_new ranges -0.006 to
-0.051 against E_old -0.119 to -0.363 on identical streams.
But E_new is still negative at every non-floor timescale, and
Memory still raised regret at every timescale (regret
no-Memory minus full -0.065 to -0.008). Best cell at every
non-floor timescale remained sparse and Memory-free:
Skin+Spotlight+Brake ("10110", pooled 0.803 vs full five
0.773). Pooled main effects: Brake +0.340, Skin +0.271,
Spotlight +0.108, Watcher 0.000 (bias zero by design),
Memory -0.010 (Study 5 pooled main effect was -0.057 on its
streams). Merged memory-watcher again beat full five pooled
(full minus merged -0.010); two-memory beat single-memory
(+0.014).

## Primary confirmatory family (Bonferroni, family of 4)

- P1 Slow redesigned memory pays (dwell 160 + constant pooled
  > 0): **falsified**. Effect -0.028, 98.75% CI
  [-0.041, -0.015]. Even with effective-disturbance gain,
  error-weighted trust and faster forgetting, memory did not
  pay in slow environments in this dynamics.
- P2 Redesign beats old mechanism pooled: **confirmed**.
  Effect +0.180, CI [+0.168, +0.192], adjusted p < 0.001.
  The mechanism diagnosis was correct: most of the old harm
  was over-cancellation and unweighted trust.
- P3 Trend, E_new(L) increasing in log dwell: **not
  confirmed**. Slope -0.002 per doubling, CI [-0.004, -0.000].
  The dwell-5 floor (every configuration died, as in Study 5)
  and near-zero harm at dwell 2 distort the registered trend
  test; descriptively harm is largest at intermediate dwells
  10-40 and smallest at the extremes.
- P4 Fast harm reduced (E_new minus E_old, dwell 2 + 5
  pooled): **confirmed**. Effect +0.071, CI [+0.055, +0.087],
  adjusted p < 0.001.

## Reading, with defects stated

The dwell-5 resonance floor recurred exactly (survival 0.000
for every configuration), reported as a defect of the
registered sweep, not retuned away. Two conclusions survive
multiplicity correction. First, mechanism matters more than
regime: fixing gain, trust and forgetting cut memory harm by
roughly an order of magnitude on identical streams. Second,
by the registered falsification rule, memory value in this
dynamics is still not established: a well-behaved memory that
decays, forgets and distrusts itself after error merely
approaches harmless; it does not beat having no Memory and
banking the upkeep, at any timescale from dwell 2 to constant.

Plausible remaining mechanisms, stated as interpretation not
result: the 2-step delay means feedforward acts on a regime
estimate at least 2 steps stale; bursts enter the estimate
before trust can fall; and the upkeep/budget cost of carrying
Memory is paid in every environment while its benefit, if any,
is confined to persistent-regime periods that Skin+Brake
already handle. A memory that pays may need to predict
something the reactive capacities cannot already cancel -
hidden regime identity, not disturbance level - which is a
different mechanism, requiring its own pre-registration and
fresh holdout streams. Parameter search on these streams
would be tuning, and is not done.

## Verdict

- Decay, forgetting and error-weighted trust are necessary
  repairs: confirmed improvement over permanent, over-gained
  memory (+0.180 pooled, harm reduced at fast timescale).
- They are not sufficient: slow-environment memory value
  remains falsified for this mechanism family in this
  dynamics. Memory approaches harmless; it does not pay.
- Brake and Skin remain load-bearing, Spotlight positive,
  Watcher inert without sensor bias, merged architecture
  again above five separate, best cell sparse and
  Memory-free. Necessity of five separate capacities remains
  unsupported.
- Next step is measurement validation on real systems with
  directly measured capacities, and, if memory is revisited,
  a regime-identity memory pre-registered on fresh streams.
  Simulation only; no real-system claim.
