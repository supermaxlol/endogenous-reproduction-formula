# Preregistration — Study 111 (T8): mixed-timescale environments

Date: 2026-12-15 (frozen before any outcome run). Follows Studies
108–110; task queue `TASKS.md` (T8). Script:
`eoir-data/scripts/memory_mixed_sweep.py` SHA-256
`2c543e05c136afcf0bc0d6f0efb3e6733e998d92c121d7009fc46dddc03ed229`
(commit `714f51d`); workflow `eoir-memory-mixed.yml` records the hash
and gates on a synthetic self-test.

## Question

Studies 109–110 closed the dual-rate line in *single-timescale*
environments: fixed equal-weight and expert-weighted dual EMA both
lost to single EMA (\(\alpha=0.1\)) where regimes persist, because
the fast store injects cue noise and next-cue accuracy barely
separates the stores. The timescale-separation claim's home turf is
an environment whose persistence itself varies within an episode.
Study 111 tests exactly that, with **policies byte-identical in
design to Study 110** (no retuning of rates, weights, temperature,
or upkeep — the only change is the environment class and fresh
seeds). If adaptive dual cannot win here, timescale separation via
dual EMA stores has no remaining case in this task family.

## Frozen design (mirrors the script docstring exactly)

- Episodes: \(T=2000\) steps, burn-in 100; 4 blocks × 500 steps
  alternating fast (\(D=5\)) and slow (\(D=250\)) mean regime
  durations; starting block type randomized per episode; regime
  value carries across block boundaries. Hidden arm cue accuracy
  0.75; observable arm exact cues. Reward = match − upkeep.
- Policies (paired streams): reactive; single EMA α = 0.1 (upkeep
  0.02); fixeddual (0.5/0.5, upkeep 0.04); adaptdual (Study 110
  expert weighting verbatim: accuracy EMAs decay 0.99 init 0.5,
  \(w_{slow}=\sigma((a_{slow}-a_{fast})/0.02)\), upkeep 0.04).
- 200 episodes per arm (hidden/observable); master seed 20261219.
  Benefits paired vs reactive; adaptdual−single and
  adaptdual−fixeddual paired differences with 95% CI. Per-block-type
  (fast/slow steps) net scores and mean \(w_{slow}\) by block type
  reported descriptively.
- Synthetic self-test (must pass pre-run): Study 110 synthetics
  adapted to block labels — bursty persistent cues (all-slow labels):
  adaptive gross > reactive and \(w_{slow}\)(slow steps) > 0.5;
  block-2 exact regimes (all-fast labels): \(w_{slow}\)(fast steps)
  < 0.5.

## Registered criteria

- **C1:** hidden mixed: adaptdual net benefit > single net benefit,
  paired 95% CI of (adaptdual − single) excludes 0 above.
- **C2:** hidden mixed: adaptdual net benefit > fixeddual net
  benefit, paired 95% CI of (adaptdual − fixeddual) excludes 0 above.
- **C3:** observable mixed: adaptdual net benefit ≤ 0.005 (point
  estimate; redundancy/leakage control).

**Verdict = C1 ∧ C2 ∧ C3.** All cells reported regardless; no
tuning after the run; no rerun of Studies 109/110 estimands.

## Limitations stated in advance

Block schedule (500-step alternation, D = 5/250) is one mixed
environment, chosen a priori; other schedules/duty cycles are
different claims. Expert weighting inherits Study 110's frozen
form (next-cue accuracy signal). Upkeep doubling for duals as in
109/110. Binary geometric regimes within blocks; EMA class only.
Simulation only — no organism/economy inference. A pass would
support timescale separation specifically under mixed persistence;
a fail closes the dual-EMA line in this task family altogether,
and that closure will be recorded as such.

Deliverable: `EMPIRICAL_RESULTS_MEMORY_MIXED.md` + evidence in
`eoir-data/evidence/`.
