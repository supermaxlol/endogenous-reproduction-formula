# Preregistration — Study 110 (T7): adaptive-weight dual memory

Date: 2026-12-15 (frozen before any outcome run). Follows Study 109
(`PREREGISTRATION_MEMORY_TWORATE.md`, verdict FAIL for fixed
equal-weight dual). Script: `eoir-data/scripts/memory_adaptive_sweep.py`
SHA-256 `47ef16e2454513dc812c3cd15582014684ee0a830475df6ec225978f2bbe6a9a`
(commit `d9336ee`); workflow `eoir-memory-adaptive.yml` records the
hash and gates on a synthetic self-test.

## Question

Study 109 falsified fixed equal-weight dual-rate memory: the fast
store's cue noise dragged the combined estimate down wherever
regimes persist. Does **adaptive combination** — weighting fast/slow
stores by each store's recent cue-prediction accuracy — recover a
dual-rate advantage over single-rate EMA, net of doubled upkeep,
where persistence is long? Parameters below are frozen a priori;
nothing is tuned on the outcome grid.

## Frozen design (mirrors the script docstring exactly)

- Environment identical to Studies 108/109 (\(T=2000\), burn-in 100;
  \(D\in\{2,5,10,25,50,100,250,1000\}\); hidden cue accuracy 0.75;
  observable exact; reward = match − upkeep).
- Policies (paired streams): reactive; **single** EMA α = 0.1
  (upkeep 0.02); **fixeddual** (α_fast = 0.3, α_slow = 0.02, weights
  0.5/0.5, upkeep 0.04 — Study 109 reference arm, descriptive);
  **adaptdual**: same stores, per-store accuracy EMAs (init 0.5;
  \(a_i\leftarrow0.99a_i+0.01\mathbf1[\text{store}_i\text{ action at }t-1=X_t]\));
  \(w_{slow}=\sigma((a_{slow}-a_{fast})/0.02)\) recomputed each step
  before acting; combined \(m=(1-w_{slow})m_{fast}+w_{slow}m_{slow}\);
  upkeep 0.04/step.
- 200 episodes/cell; master seed 20261218. Benefits paired vs
  reactive; adaptdual−single and adaptdual−fixeddual paired
  differences with 95% CI; mean tail \(w_{slow}\) reported per cell
  (manipulation check).
- Synthetic self-test (must pass pre-run): bursty-noise persistent
  regime → adaptive gross > reactive **and** \(w_{slow}\) tail > 0.5;
  block-2 exact regimes → \(w_{slow}\) tail < 0.5. (Pre-freeze note:
  an initial period-4 synthetic was non-discriminating — both stores'
  actions saturate to 1, accuracies equal, w = 0.5 exactly — and was
  replaced by the bursty pattern above before freezing; analysis
  code unchanged by that fix. The weight-direction assertions, not
  accuracy assertions alone, are the point of the synthetic.)

## Registered criteria

- **C1:** hidden, \(D\in\{100,250\}\): adaptdual net benefit > single
  net benefit, paired 95% CI of (adaptdual − single) excludes 0 above.
- **C2:** hidden: adaptdual benefit(\(D=2\)) < adaptdual benefit(\(D=100\)).
- **C3:** observable, \(D\in\{100,250\}\): adaptdual net benefit ≤ 0.005.

**Verdict = C1 ∧ C2 ∧ C3.** Adaptdual-vs-fixeddual reported
descriptively (no criterion). All cells reported regardless.

## Limitations stated in advance

Frozen temperature (0.02), decay (0.99), rates and weights-from-
accuracy form are a priori choices; other expert-weighting schemes
could differ and would need separate registration. Accuracy against
*next cue* (not latent regime) is the agent-available signal; in the
observable arm it coincides with regime accuracy. Binary geometric
regimes, single cue accuracy, EMA class only. Simulation only.

Deliverable: `EMPIRICAL_RESULTS_MEMORY_ADAPTIVE.md` + evidence in
`eoir-data/evidence/`.
