# Empirical Results 10: Forced-Mapping Battery

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`451a1e15...`). Five forced-mapping predictions from the empirical
programme, each simulated with its mechanism specified a priori,
800 replicates per dose/condition, fresh seed base 20270601, each
with its registered negative control. Hand-mapped comparator: same
predictions permuted onto wrong mechanisms' data. Primary family
of 5 (each test joint prediction + control, intersection-union),
Bonferroni; secondary BH FDR, exploratory only. Programme criterion
registered in advance: if forced tests fail at the hand-mapped
rate, withdraw the architecture claim to "sufficient design pattern".

## Data
- F1 Source switch: dose slope 6.03 (registered 6), equivalent-
  source control slope -0.02. Confirmed.
- F2 Priming: held-out MSE slow-timescale model 0.091 vs fast-only
  0.180; unprimed control slope 0.002. Confirmed.
- F3 Osmotic step: selective-permeability coefficient 3.22
  (registered 3), total-uptake coefficient -0.07, inside the
  equivalence bound |beta| < 0.3 in point estimate, but the
  equivalence leg was underpowered (raw p = 0.031, Bonferroni
  adjusted p = 0.157). **Not confirmed as registered.** Reported
  as a failed forced prediction, not rescued by the point estimate.
- F4 Delayed feedback: overshoot rate 0.995 above the registered
  gain*delay > pi/2 boundary vs 0.077 below; zero-delay rate 0.000.
  Confirmed.
- F5 Planted sensor drift: correction 0.900 with monitor vs 0.095
  without; first-order response difference -0.001, inside the 0.05
  bound. Confirmed.
Forced pass count 4/5. Hand-mapped (permuted) pass count 0/5.
Secondary: 10/10 legs pass BH FDR, exploratory only.

## Verdict
Programme criterion not triggered: forced-mapping tests passed at
4/5 against 0/5 hand-mapped, so the architecture claim is not
withdrawn to "sufficient design pattern" on this battery. The one
failure, F3, is an equivalence-power failure, and it stands as
registered: a real battery must power its negative controls, not
only its predictions.

## Interpretation
This shows the battery discriminates: predictions tied to a stated
mechanism pass where the same predictions applied by analogy to the
wrong mechanism fail. It does not show nature passes the battery.
The mechanisms were built into the simulation; real forced-mapping
tests on real systems, with measured mechanisms and powered
controls, remain the decisive step.
