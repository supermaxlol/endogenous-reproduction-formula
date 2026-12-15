# Empirical Results — Study 111 (T8): mixed-timescale environments

**Status: complete. Registered verdict FAIL (C1 and C2 not met).**
In mixed fast/slow-block episodes — the home environment for a
timescale-separation claim — expert-weighted dual EMA still loses to
single EMA (net benefit vs reactive: adaptdual +0.0346, fixeddual
+0.0410, single +0.0414; adapt − single = −0.0068, 95% CI
[−0.0084, −0.0051]). Block decomposition explains the tie-breaking:
duals win fast blocks (+0.04 vs single) and lose slow blocks
(−0.04…−0.05), netting to ≈ single overall for fixed weights and
below single for adaptive weights. With Studies 109–110, this closes
the dual-EMA line in this task family under three registered
combination rules/environments. Single-rate α = 0.1 was not beaten
by any dual variant tested.

| Item | Value |
|---|---|
| Registration | `PREREGISTRATION_MEMORY_MIXED.md` (frozen 2026-12-15, before the run) |
| Script | `eoir-data/scripts/memory_mixed_sweep.py` SHA-256 `2c543e05c136afcf0bc0d6f0efb3e6733e998d92c121d7009fc46dddc03ed229` @ commit `714f51d` |
| Run | GitHub Actions `49673450188` (success; synthetic self-test passed in-run) |
| Evidence | `eoir-data/evidence/memory_mixed_results.json` (+ hash, self-test) |

## Abstract

Studies 109–110 falsified dual-rate EMA memory in single-timescale
environments (equal weights; expert accuracy weights). Study 111
tested the same policies — byte-identical in design, fresh seeds —
in mixed-timescale episodes (500-step blocks alternating mean regime
durations D = 5 and D = 250), the environment class where timescale
separation should pay if it ever does. It does not: hidden-arm net
benefits vs reactive are single +0.0414, fixeddual +0.0410,
adaptdual +0.0346; paired adapt − single = −0.0068 [−0.0084, −0.0051]
and adapt − fixeddual = −0.0064 [−0.0075, −0.0053] (both CIs below
zero). Mean slow-weight by block moves correctly (fast blocks 0.25,
slow blocks 0.51) but only halfway, and the slow-block deficit
(−0.05 vs single) cancels the fast-block gain (+0.04). Observable-arm
redundancy control passes (adapt benefit −0.109 ≤ 0.005). **Verdict:
FAIL as registered (C1, C2 false; C3 true).**

## 1. Background

Study 108: single-EMA benefit monotone in persistence \(D\)
(−0.180 @ D=2 → +0.213 @ D=1000; observable ≤ 0). Study 109: fixed
equal-weight dual (α_fast = 0.3, α_slow = 0.02) loses to single at
D ≥ 25 gross and net. Study 110: expert-weighted dual (next-cue
accuracy, temperature 0.02) also loses at D = 100/250 and trails
fixeddual there; slow-weight rises with \(D\) (0.11 → 0.79) but
arrives too weak. Study 110's record closed the line for
single-timescale environments and named exactly one successor: a
mixed-timescale environment, where a fast store and a slow store
each have regimes they are matched to. Study 111 is that test, with
policies frozen from Study 110 (no retuning) and fresh seeds.

## 2. Methods

Full frozen protocol in `PREREGISTRATION_MEMORY_MIXED.md`.
Episodes: \(T=2000\), burn-in 100; 4 × 500-step blocks alternating
\(D_{fast}=5\) / \(D_{slow}=250\) (starting type randomized per
episode; regime carries across blocks). Hidden cues accuracy 0.75;
observable exact. Policies: reactive; single (α = 0.1, upkeep 0.02);
fixeddual (0.5/0.5, upkeep 0.04); adaptdual (Study 110 expert
weighting verbatim, upkeep 0.04). 200 episodes/arm. Criteria:
**C1** hidden: adaptdual > single (paired CI excludes 0 above);
**C2** hidden: adaptdual > fixeddual (paired CI excludes 0 above);
**C3** observable: adaptdual benefit ≤ 0.005. Verdict = C1 ∧ C2 ∧ C3.
Synthetic self-test (weight-direction checks with block labels)
passed locally and in-workflow.

## 3. Results

**Table 1.** Hidden mixed arm (primary).

| Policy | Net benefit vs reactive | Gross benefit | Net score, fast blocks | Net score, slow blocks |
|---|---:|---:|---:|---:|
| Single | +0.0414 | +0.0614 | 0.6384 | 0.9418 |
| Fixeddual | +0.0410 | +0.0810 | 0.6792 | 0.9002 |
| Adaptdual | +0.0346 | +0.0746 | 0.6760 | 0.8906 |
| Reactive (ref) | — | — | 0.7494 | 0.7475 |

Paired: adapt − single = −0.0068 [−0.0084, −0.0051]; adapt −
fixeddual = −0.0064 [−0.0075, −0.0053]. Mean \(w_{slow}\): fast
blocks 0.248, slow blocks 0.508.

**Table 2.** Observable mixed arm (control).

| Policy | Net benefit vs reactive |
|---|---:|
| Single | −0.1745 |
| Fixeddual | −0.1348 |
| Adaptdual | −0.1086 (C3 pass: ≤ 0.005) |

**Criteria:** C1 **FAIL**, C2 **FAIL**, C3 **pass**. **Verdict: FAIL.**

### Reading (bounded)

- Block decomposition is the whole story: duals beat single in fast
  blocks (0.676–0.679 vs 0.638) and lose in slow blocks (0.891–0.900
  vs 0.942). Episode totals therefore tie (fixeddual) or slightly
  lose (adaptdual). Expert weighting moves \(w_{slow}\) in the right
  direction by block (0.25 fast / 0.51 slow) but, as in Study 110,
  only halfway — in slow blocks ~49% fast-store weight still injects
  cue noise, leaving adaptdual *below* fixeddual there and overall.
- Adaptation is worse than no adaptation in this environment
  (C2 fail): equal weights happen to balance the two block types'
  losses better than accuracy-chasing weights do.
- Three registered dual failures now span combination rules
  (equal, expert) × environments (single-D, mixed-D). The remaining
  dual-EMA space (different rates, learned combiners, Bayesian
  filters) is a different policy class; exploring it by successive
  retuning on this benchmark would be fitting, and this programme
  stops here. Study 108's single-rate result is unaffected.

## 4. Limitations

1. One mixed schedule (500-step alternation, D = 5/250, 50/50 duty
   cycle, randomized phase). Other schedules are different claims.
2. Expert signal = next-cue accuracy (Study 110 form, frozen);
   hazard-estimating combiners untested.
3. Binary geometric regimes within blocks; cue accuracy 0.75;
   EMA class only; simulation only.

## 5. Reproducibility

- Rerun: `python3 scripts/memory_mixed_sweep.py evidence/memory_mixed_results.json`
  at commit `714f51d` (standard library only, integer seeds).
- Evidence (run 49673450188): results JSON, script hash, self-test.
- Registration: `PREREGISTRATION_MEMORY_MIXED.md` (commit `e418dd7`,
  frozen before dispatch).

Study 111 does not alter Studies 108–110, H10, or T3.
