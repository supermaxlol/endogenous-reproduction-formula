# Study 10 Pre-registration: Forced-Mapping Battery

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 10 run. No tuning after run.
Simulation only. No real-system claim.

## Question
Forced-mapping predictions leave no freedom in which mechanism counts
as the capacity. This battery simulates the five forced predictions
registered in the empirical programme, each with its negative control,
and compares pass rate against hand-mapped (permuted-mapping)
predictions. Programme falsification criterion: if forced-mapping
tests fail at the hand-mapped rate, withdraw architecture claim to
"sufficient design pattern".

## Five forced tests (mechanism specified a priori, 800 replicates
## per dose/condition, fresh seed base 20270601)
- F1 Source switch: growth-resumption lag = 2 + 6*impairment +
  noise(0,1), impairment dose in {0,0.25,0.5,0.75,1}; negative
  control equivalent-source switch lag = 2 + noise (no dose effect).
  Prediction: dose slope > 0 in switch, |slope| < 0.5 in control.
- F2 Priming: second-pulse lag reduction = 3*(1-exp(-interval/
  tau_slow)) form with tau_slow = 40 fitted from priming curve;
  prediction: slow-timescale model predicts held-out intervals
  better (lower MSE) than fast-only tau = 4 model; control:
  unprimed lag shows no interval effect.
- F3 Osmotic step: survival logit depends on selective permeability
  s in [0,1], not total uptake u (independent): logit = -1 + 3s.
  Prediction: coefficient on s > 0 controlling u; coefficient on u
  within equivalence bound |beta| < 0.3 controlling s.
- F4 Delayed feedback: overshoot appears when gain*delay crosses
  stability boundary pi/2 (registered threshold): simulated
  second-order feedback, gain/delay grid; prediction: overshoot
  rate above boundary exceeds below by > 0.2; control zero-delay
  overshoot rate < 0.1 at all gains.
- F5 Planted sensor drift: residual monitor corrects drift within
  latency bound; disabling monitor at equal budget removes
  correction, first-order response unchanged. Prediction:
  correction rate with monitor exceeds without by > 0.2, and
  first-order step response difference within |diff| < 0.05.

## Hand-mapped comparator
Same five tests with mechanism labels permuted (each prediction
applied to a wrong mechanism's data, e.g. source-switch prediction
tested on osmotic data). Pass = same criteria. This estimates the
chance/analogy pass rate.

## Primary confirmatory family (Bonferroni, family of 5, alpha 0.05)
P1-P5 = F1-F5 each as joint prediction + negative-control
(intersection-union: largest leg p-value). Per-test alpha 0.01.
Battery verdict: forced pass count vs hand-mapped pass count
reported; programme criterion applied as registered above.

## Secondary exploratory family (BH FDR q = 0.05)
Individual legs, dose-level contrasts, effect sizes per test.

## Falsification
- Any F failing Bonferroni reported as failed forced prediction.
- If forced pass count <= hand-mapped pass count, architecture
  claim withdrawn to "sufficient design pattern" per programme rule.
- Defects reported, not retuned.

## Non-claims
Simulation of test logic only. Real forced-mapping tests require
real systems with measured mechanisms; passing here shows the
battery discriminates, not that nature passes it.
