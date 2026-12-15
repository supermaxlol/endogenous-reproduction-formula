# Preregistration — Study 109 (T6): two-timescale vs single-timescale memory

Date: 2026-12-15 (frozen before any outcome run). Extends Study 108
(`PREREGISTRATION_MEMORY_TIMESCALE.md`); task queue `TASKS.md` (T6).
Script: `eoir-data/scripts/memory_tworate_sweep.py` SHA-256
`8960ccd2d5ced1decf035594af6996c3f3696d5a6ee06931a6f9d99334681269`
(commit `ed1cab8`); workflow `eoir-memory-tworate.yml` records the
hash and gates on a synthetic self-test.

## Question

Study 108 showed single-rate EMA memory benefit rises with regime
persistence \(D\) in a hidden-regime cue task. Does a **dual-rate**
memory (fast + slow stores) beat the single-rate memory where
regimes persist long enough for the slow store to matter — net of
its doubled upkeep — while retaining the stale-tail and
observable-redundancy controls? This tests the Two-Memories
timescale-separation claim (§33/Part V) inside the same task family,
with parameters fixed by retention-time reasoning, not tuned.

## Frozen design (mirrors the script docstring exactly)

- Environment identical to Study 108: \(T=2000\) steps, burn-in 100;
  binary regime, switch prob \(1/D\),
  \(D\in\{2,5,10,25,50,100,250,1000\}\); hidden arm cue accuracy
  0.75; observable arm exact cues; reward = match − upkeep.
- Policies on identical paired streams: reactive (\(a_t=X_t\));
  **single** EMA \(\alpha=0.1\), upkeep 0.02/step (identical to
  Study 108 fixed arm); **dual** EMA: fast \(\alpha=0.3\) +
  slow \(\alpha=0.02\), combined \(0.5m_{fast}+0.5m_{slow}\), upkeep
  0.04/step (0.02 per store, predeclared). No switchable arm in
  this study (isolates the timescale-count contrast).
- 200 episodes/cell; master seed 20261217 (per-cell integer seeds as
  in Study 108). Benefits paired vs reactive; dual−single paired
  with 95% CI. Gross benefits reported for every cell.
- Synthetic self-test: persistent noisy regime (dual gross >
  reactive) and block-2 exact-cue regimes (dual gross < reactive);
  must pass before any outcome is computed.

## Registered criteria

- **C1:** hidden, \(D\in\{50,100\}\): dual net benefit > single net
  benefit **and** paired 95% CI of (dual − single) excludes 0 above.
- **C2:** hidden: dual benefit(\(D=2\)) < dual benefit(\(D=50\))
  (stale tail preserved under dual rate).
- **C3:** observable, \(D\in\{50,100\}\): dual net benefit ≤ 0.005
  (point estimate; redundancy/leakage control).

**Verdict = C1 ∧ C2 ∧ C3**, computed by the frozen script. All
cells reported regardless of verdict; no tuning after the run.

## Limitations stated in advance

Fixed weights (0.5/0.5) and rates chosen a priori — a tuned dual
could do better and a badly weighted one worse; this tests the
specific frozen instantiation. Upkeep doubling is a modelling
choice (per-store cost) stated here so gross/net decomposition can
be inspected. Binary geometric regimes only; EMA class only (no
Bayesian tracker). Simulation only — no organism/economy claim.
A pass supports timescale separation for this memory class in this
task family; a fail falsifies the dual-rate advantage as
instantiated and is reported as such.

Deliverable: `EMPIRICAL_RESULTS_MEMORY_TWORATE.md` + evidence in
`eoir-data/evidence/`.
