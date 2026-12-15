# Empirical Results 7: Regime-Identity Memory

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`f520665d...`). Fresh seed base 20270401, 800 paired seeds per
cell, horizon 250, dwell sweep 2, 5, 10, 20, 40, 80, 160,
effectively constant, 2-step delay, sensor bias zero. All 32
configurations with regime-identity Memory, plus alternatives
including Study 6 redesigned feedforward and Study 5 old
feedforward on identical streams. Primary family of 4,
Bonferroni; secondary BH FDR q = 0.05, exploratory only.

Regime-identity memory stores only which regime the system is in
and how sure it is: belief log-odds over regime mean +/-0.45,
decaying at 0.97/step (forgetting), updated by scaled
log-likelihood evidence, action a confidence-gated setpoint
offset cancelling 70% of the regime-mean component reaching
the state after Skin. It never predicts or cancels noise,
bursts, or within-regime deviation.

## Data
Full five survival by dwell: 0.876 / 0.000 / 0.665 / 0.766 /
0.854 / 0.846 / 0.899 / 0.965. No-Memory: 0.971 / 0.000 /
0.903 / 0.889 / 0.910 / 0.904 / 0.915 / 0.940. Dwell-5 floor
recurred (every configuration died), reported as a defect,
not retuned away.

Memory leave-one-out E_regime(L): dwell 2: -0.095; 5: 0.000
(floor); 10: -0.238; 20: -0.123; 40: -0.056; 80: -0.058;
160: -0.016; constant: +0.025. First positive memory effect
in any study, at constant regime only. Regret contrast also
turns positive at dwell 160 (+0.027) and constant (+0.066).

Comparators on identical streams: redesigned feedforward
leave-one-out -0.008 to -0.055, never positive; old feedforward
-0.119 to -0.343. Regime-identity full pooled survival 0.734,
redesigned 0.773, old 0.591. Best cell Skin+Spotlight+Brake
(0.804 pooled; Memory-free at every non-floor dwell except
constant, where full-minus-Watcher wins). Merged
memory-watcher beat full five by 0.022. Memory main effect
-0.022 pooled.

## Primary verdicts (Bonferroni, family of 4)
- P1 Slow regime-identity memory pays: not confirmed
  (+0.004, 98.75% CI [-0.010, +0.019], adjusted p = 0.91).
  Constant-regime effect is positive, dwell-160 still negative;
  pooled slow claim fails as registered.
- P2 Regime-identity beats redesigned feedforward pooled:
  falsified (-0.039, CI [-0.048, -0.031]). Identity storage is
  worse than redesigned feedforward across the sweep, because
  belief lag after flips costs more than feedforward noise.
- P3 Trend: confirmed (slope +0.015 per doubling of dwell,
  CI [+0.012, +0.018], adjusted p < 0.001). Memory value rises
  monotonically-ish with environmental timescale, crossing zero
  only at constant regime.
- P4 Fast harm reduced vs old: confirmed (+0.023,
  CI [+0.009, +0.036], adjusted p < 0.001).

Secondary: 35/44 pass BH FDR, exploratory only.

## Interpretation
Direction as hypothesised, magnitude insufficient. Storing
regime identity rather than a feedforward signal is the first
memory mechanism to pay anywhere (constant regime, +0.025
survival, regret also improved), and its value rises with
dwell as registered. But it still harms at every finite dwell,
loses pooled to redesigned feedforward, and the best cell
remains Memory-free except at constant regime. By the
registered rule, slow-memory-pays is not confirmed and the
memory value claim stays withdrawn for this dynamics; what
survives is timescale-relativity itself, now with a confirmed
trend and a located crossover beyond dwell 160.

Necessity of five separate capacities remains unsupported.
Next step is measurement validation on real systems, not
further simulation tuning; any belief-rate or gain search
would require fresh holdout streams.
