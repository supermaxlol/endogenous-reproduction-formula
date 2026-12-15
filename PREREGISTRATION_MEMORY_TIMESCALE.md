# Preregistration — Study 108 (T1): memory payoff vs environmental timescale

Date: 2026-12-15 (frozen before any outcome run). Task queue: `TASKS.md` T1.
Script: `eoir-data/scripts/memory_timescale_sweep.py` SHA-256
`43afb2283b9d46681efb6c955b9dc9d7d3de30628d993130593962bef4a59270`
(commit `92521b1`); workflow `eoir-memory-timescale.yml` records the
script and code hashes and gates on a synthetic self-test (persistent
regime: EMA must beat reactive; block-3 regimes: EMA must lag).

Why a new minimal harness: the Studies 28–100 radCAD simulation code
is not present in either repository (only its preregistration JSON
and results documents), and the coupled-simulation harness in
`five-organ-theory/analysis/coupled/` has no observation channel, so
it cannot express the “present observation already suffices” arm.
This study therefore uses a small purpose-built cue-task simulation
whose every parameter is frozen below; the observable arm is a
pre-declared failure/leakage control (memory must not help there).

## Question

Is memory benefit an inverted-U in regime duration relative to
retention time — harmful/stale when regimes switch faster than
memory retention, redundant when the present observation is fully
informative, positive for hidden-but-persistent regimes, and larger
with switchable upkeep? (Formula §33 value condition.)

## Frozen design (mirrors the script docstring exactly)

- Episode: T = 2,000 steps, burn-in 100 scored out. Latent regime
  \(R_t\in\{0,1\}\), switch probability \(1/D\) per step (mean
  duration \(D\in\{2,5,10,25,50,100,250,1000\}\)).
- Hidden arm: cue \(X_t=R_t\) w.p. 0.75, else flipped. Observable
  arm: \(X_t=R_t\) exactly.
- Reward: \(1[a_t=R_t]\) minus upkeep 0.02/step while memory active.
- Policies on identical paired streams: reactive (\(a_t=X_t\));
  fixed EMA memory (\(m_t=0.9m_{t-1}+0.1X_t\), act on \(m_t\ge0.5\),
  upkeep every step); switchable EMA (same EMA + hysteresis gate on
  EMA-vs-cue disagreement over last 50 steps: disable above 0.35,
  re-enable below 0.20; no upkeep while disabled).
- 200 episodes per cell; master seed 20261216 (per-cell integer
  seeds in script). Benefit = policy net score − reactive net score
  (paired episodes); 95% CI from episode-level differences.

## Registered criteria

- **C1 middle benefit:** hidden arm, \(D\in\{50,100\}\): fixed-memory
  net benefit \(>0\) with 95% CI excluding 0.
- **C2 stale left tail:** hidden \(D=2\): fixed benefit \(\le 0.01\)
  and benefit(2) < benefit(50).
- **C3 observable redundancy:** observable \(D\in\{50,100\}\):
  fixed benefit \(\le 0.005\) (point estimate).
- **C4 (reported, not in verdict):** hidden \(D=2\): switchable
  benefit > fixed benefit.

**Inverted-U verdict = C1 ∧ C2 ∧ C3**, computed by the frozen script.
Gross (pre-upkeep) benefits and switchable active fractions are
reported for every cell regardless of verdict.

## Transparency notes

- Pre-dispatch engineering history: first commit `7d4f1d2` failed its
  local synthetic self-test (assertion error in the *synthetic case
  design*: a 0.1-EMA phase-locks to period-2 alternation, so
  “EMA must lag” was false for correctly computed EMA actions).
  Fixed by changing the synthetic to block-3 regimes (commit
  `92521b1`, new hash above) **before any outcome was computed**;
  analysis/policy code unchanged by the fix.
- No tuning after the run. If the in-workflow self-test fails, no
  outcome is computed; any fix requires an amendment + new hash
  before dispatch.
- Simulation only: no claim about real economies, organisms, or
  consciousness. A pass supports the §33 condition inside this
  task family; a fail falsifies the inverted-U shape as implemented
  here and is reported as such.

Deliverable: `EMPIRICAL_RESULTS_MEMORY_TIMESCALE.md` + evidence in
`eoir-data/evidence/` (results JSON + hashes).
