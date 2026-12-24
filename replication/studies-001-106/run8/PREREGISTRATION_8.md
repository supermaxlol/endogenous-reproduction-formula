# Study 8 Pre-registration: Measurement Validation Simulation

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 8 run. No tuning after run.
Simulation only. No real-system claim.

## Question
Earlier real-system tests hand-mapped capacities onto genes, structures
and balance-sheet quantities by analogy. This study tests, in a ground-
truth simulation, whether direct capacity measurement (graded dose-
response assays, manipulation checks independent of outcome) recovers
true capacities and predicts held-out survival better than hand-mapped
proxy labels assigned by analogy to a salient trait.

## Ground truth (specified a priori)
- 2,400 systems, true capacities theta in [0,1]^5 (Skin, Memory,
  Spotlight, Brake, Watcher), independent Beta(2,2).
- Survival in an environment: Bernoulli with logit =
  -1.2 + sum_i w_i(env)*theta_i + 0.8*theta_brake*theta_skin,
  weights differ between training and held-out environments
  (demand profile rotates; same capacities, new demands).
- Direct measurement: for each capacity, graded doses
  d in {0, 0.5, 1, 2}, assay response = theta_i*d + noise(0, 0.15),
  4 replicates per dose; estimate = regression slope through origin.
  Assay is independent of survival outcome by construction.
- Hand-mapped measurement: proxy trait z_i correlated with theta_i
  only through a confounder in the training environment
  (z_i = 0.3*theta_i + 0.7*c + noise, c shared); label assigned by
  analogy: mapped score = z_i rescaled. In held-out environment the
  confounder correlation reverses sign (c enters with -0.7), as when
  an analogy that held in one domain fails in another.
- Manipulation check: perturb theta_i by +0.3 (clipped) for a random
  half; direct assay for capacity i must move, other assays must not
  (specificity), and survival must move in the predicted direction.

## Primary confirmatory family (Bonferroni, family of 4, alpha 0.05)
- P1 Recovery: mean correlation(direct estimate, theta) across five
  capacities exceeds mean correlation(hand-mapped, theta) by > 0.2.
- P2 Held-out prediction: logistic model on direct estimates has
  higher held-out log-likelihood per system than model on hand-mapped
  scores (both fitted on training environment only).
- P3 Manipulation specificity: mean own-assay shift minus mean
  cross-assay shift > 0.1 (direct measurement).
- P4 Dose-response monotonicity: direct assay response increases with
  dose (mean slope > 0) for all five capacities jointly
  (intersection-union: largest p-value is the P4 p-value).
Per-test alpha 0.0125, 98.75% CIs where applicable. Bootstrap over
systems (2,000 resamples, seed fixed) for P1/P2 differences.

## Secondary exploratory family (BH FDR q = 0.05)
Per-capacity recovery correlations both methods; per-capacity
manipulation shifts; training-environment prediction (where hand-
mapping is expected to look deceptively good); calibration slopes.

## Falsification
- If P1 or P2 fails, direct measurement as specified does not beat
  hand-mapping even in ground-truth simulation; bridge methodology
  claim withdrawn pending redesign.
- If P3/P4 fail, assay is not specific / not dose-responsive and
  cannot serve as a bridge.
- Ceiling/floor or degenerate results reported as defects, not retuned.

## Non-claims
Simulation only. Shows measurement logic, not that any real assay
measures a real capacity. Real measurement validation remains required.
