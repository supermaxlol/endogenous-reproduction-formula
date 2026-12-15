# Empirical Results — Study 108 (T1): memory payoff vs environmental timescale

**Status: complete. Registered criteria C1 ∧ C2 ∧ C3 met; C4 also met.**
Simulation study. No real-economy, organismal, or consciousness claim
is made or implied.

| Item | Value |
|---|---|
| Registration | `PREREGISTRATION_MEMORY_TIMESCALE.md` (frozen 2026-12-15, before any outcome run) |
| Script | `eoir-data/scripts/memory_timescale_sweep.py` SHA-256 `43afb2283b9d46681efb6c955b9dc9d7d3de30628d993130593962bef4a59270` @ commit `92521b1` |
| Workflow | `eoir-memory-timescale.yml` (hash recorded in-run; synthetic self-test gates the outcome) |
| Run | GitHub Actions `49670128122` (success), `supermaxlol/eoir-data` |
| Evidence | `eoir-data/evidence/memory_timescale_results.json` (+ `script_sha256.txt`, `selftest.json`, log) |
| Software | Python 3 standard library only (no third-party dependencies); deterministic integer seeds, master seed 20261216 |

## Abstract

We tested the §33 timescale-matching condition for memory value in a
minimal cue-task simulation: a binary latent regime switches with mean
duration \(D\); agents observe a noisy cue (hidden arm, accuracy
0.75) or an exact cue (observable arm) and are scored for matching
the regime, net of a per-step memory upkeep cost. A reactive
(no-memory) policy is compared, on identical paired episode streams,
with fixed exponential-moving-average (EMA) memory and a
switchable-upkeep EMA. Across \(D\in\{2,5,10,25,50,100,250,1000\}\)
(200 paired episodes per cell, 2,000 steps/episode), fixed-memory
net benefit in the hidden arm rises monotonically from −0.180
(\(D=2\), memory actively harmful) through zero (between \(D=10\)
and \(D=25\)) to +0.213 (\(D=1000\)). In the observable arm memory
benefit is ≤ 0 at every \(D\), as required by the redundancy control.
All three registered inverted-U criteria pass. The result supports
the timescale-matching condition *inside this task family*; it does
not revive the withdrawn integrated-model memory-benefit claim
(Studies 28–100, different harness and task), and it is not evidence
about any biological or economic system.

## 1. Background and hypothesis derivation

The Full Formula (§33) states memory value is approximately

\[
\text{Value of memory} \approx
I(\text{past};\text{best future action}\mid\text{present observation})
\times P(\text{memory survives until reuse}) - \text{upkeep}.
\]

Three consequences follow. (i) If switching is much faster than
retention, stored state is stale at reuse and memory should harm.
(ii) If the present observation already identifies the optimal
action, memory is redundant and its benefit should be ≤ 0 (net of
upkeep). (iii) If the regime is hidden but persistent relative to
retention, memory is the only channel carrying decision-relevant
past information and should help, increasingly with persistence.
Prior evidence was split: in the integrated radCAD model (Studies
28–100) memory benefit was 0/6 (present-tense reporting already
sufficed there), while in *E. coli* lag memory measured cleanly with
a dwell-decay shape (Study 106 completion family). Study 108 tests
whether a single controlled task family exhibits all three regimes
in one sweep — the inverted-U in \(D\) with an observable-arm
redundancy control.

## 2. Methods

### 2.1 Environment

Per episode (\(T=2000\) steps; first 100 steps are burn-in and unscored):

- Latent regime \(R_t\in\{0,1\}\), \(R_0\) uniform; switches each
  step with probability \(1/D\) (geometric durations, mean \(D\)).
- Hidden arm: cue \(X_t=R_t\) with probability \(q=0.75\), else flipped
  (independent each step).
- Observable arm: \(X_t=R_t\) exactly.
- Reward \(r_t=\mathbf 1[a_t=R_t]\) minus upkeep \(0.02\) for each
  step a memory policy is active. Gross scores (before upkeep) are
  also recorded.

### 2.2 Policies (identical streams, paired by construction)

- **Reactive:** \(a_t=X_t\). No memory, no upkeep.
- **Fixed EMA memory:** \(m_t=0.9\,m_{t-1}+0.1X_t\) (\(m\) initialised
  at the first cue); \(a_t=\mathbf 1[m_t\ge0.5]\); upkeep charged
  every scored step. Effective retention ≈ 10 steps.
- **Switchable EMA:** same EMA, plus a hysteresis gate on the
  disagreement rate between EMA action and cue action over the last
  50 steps: memory disables (\(a_t=X_t\), no upkeep) when the rate
  exceeds 0.35 and re-enables when it falls below 0.20 (evaluated
  every step from step 50). Frozen exactly as coded.

### 2.3 Design, seeds, and estimands

Full factorial: \(D\in\{2,5,10,25,50,100,250,1000\}\) ×
{hidden, observable} × 3 policies; 200 episodes per cell. Per-cell
integer seeds derived from master seed 20261216 (script-frozen);
the same \((R_t,X_t)\) streams feed all three policies within an
episode, so policy contrasts are paired. Primary estimand per cell:
mean paired net benefit (policy − reactive) over episodes, with 95%
CI from episode-level differences (normal approximation). Secondary:
gross benefit, switchable active fraction (manipulation check).

### 2.4 Registered criteria (frozen pre-run, computed by the script)

- **C1 (middle benefit):** hidden, \(D\in\{50,100\}\): fixed net
  benefit \(>0\) and 95% CI excludes 0.
- **C2 (stale left tail):** hidden \(D=2\): fixed benefit \(\le0.01\)
  and benefit(2) < benefit(50).
- **C3 (observable redundancy):** observable \(D\in\{50,100\}\):
  fixed benefit \(\le0.005\) (point estimate).
- **C4 (reported):** hidden \(D=2\): switchable benefit > fixed benefit.
- **Inverted-U verdict = C1 ∧ C2 ∧ C3.**

### 2.5 Verification (executed before and inside the run)

- Synthetic self-test (must pass before any outcome is computed):
  persistent regime with 75%-correct cues — EMA gross accuracy must
  exceed reactive (observed 1.000 vs 0.750); block-3 regimes with
  exact cues — EMA must lag (0.667 vs reactive 1.000). Passed both
  locally and in-workflow.
- Internal sanity: reactive hidden-arm mean score ≈ 0.75 in every
  cell (equals cue accuracy \(q\)); reactive observable score = 1.000
  exactly. Both hold in the results (see Table 1), confirming the
  streams and scoring implement the registered environment.
- Hash gate: the workflow records the script SHA-256 and code commit
  before the self-test and asserts no outcome runs if it fails.

### 2.6 Amendments and deviations

One pre-dispatch engineering amendment, disclosed in the
registration: the first committed script (`7d4f1d2`) failed its local
synthetic self-test because the synthetic case used period-2 cue
alternation, to which a 0.1-EMA phase-locks at steady state
(EMA gross = reactive = 1.000; assertion error in the *test design*,
not the analysis). The synthetic was changed to block-3 regimes
(commit `92521b1`, hash above) before any outcome was computed;
policy/analysis code was unchanged. No other deviations. No tuning
after the run; no reruns.

## 3. Results

Table 1 gives every cell. The verdict row follows.

**Table 1.** Net benefit vs reactive (paired episodes, n = 200/cell),
95% CI for fixed memory, and switchable manipulation check.

| Cell | Reactive net | Fixed net benefit [95% CI] | Fixed gross benefit | Switchable net benefit | Sw. active frac. |
|---|---:|---:|---:|---:|---:|
| Hidden D=2 | 0.7511 | −0.1797 [−0.1813, −0.1781] | −0.1597 | −0.0029 | 0.016 |
| Hidden D=5 | 0.7494 | −0.1124 [−0.1148, −0.1101] | −0.0924 | −0.0027 | 0.021 |
| Hidden D=10 | 0.7486 | −0.0423 [−0.0446, −0.0401] | −0.0223 | −0.0042 | 0.079 |
| Hidden D=25 | 0.7510 | +0.0537 [+0.0509, +0.0566] | +0.0737 | +0.0148 | 0.290 |
| Hidden D=50 | 0.7503 | +0.1169 [+0.1143, +0.1195] | +0.1369 | +0.0567 | 0.482 |
| Hidden D=100 | 0.7502 | +0.1615 [+0.1593, +0.1637] | +0.1815 | +0.1023 | 0.636 |
| Hidden D=250 | 0.7501 | +0.1938 [+0.1919, +0.1957] | +0.2138 | +0.1397 | 0.720 |
| Hidden D=1000 | 0.7493 | +0.2133 [+0.2118, +0.2147] | +0.2333 | +0.1629 | 0.764 |
| Observable D=2 | 1.0000 | −0.3385 [−0.3393, −0.3378] | −0.3185 | −0.0051 | 0.015 |
| Observable D=5 | 1.0000 | −0.3027 [−0.3036, −0.3017] | −0.2827 | −0.0862 | 0.279 |
| Observable D=10 | 1.0000 | −0.2483 [−0.2496, −0.2470] | −0.2283 | −0.2014 | 0.808 |
| Observable D=25 | 1.0000 | −0.1651 [−0.1667, −0.1634] | −0.1451 | −0.1622 | 0.983 |
| Observable D=50 | 1.0000 | −0.1093 [−0.1110, −0.1077] | −0.0893 | −0.1092 | 0.999 |
| Observable D=100 | 1.0000 | −0.0719 [−0.0735, −0.0703] | −0.0519 | −0.0719 | 1.000 |
| Observable D=250 | 1.0000 | −0.0422 [−0.0432, −0.0413] | −0.0222 | −0.0422 | 1.000 |
| Observable D=1000 | 1.0000 | −0.0257 [−0.0263, −0.0252] | −0.0057 | −0.0257 | 1.000 |

**Criteria:** C1 **pass** (D=50: +0.1169 [0.1143, 0.1195];
D=100: +0.1615 [0.1593, 0.1637]). C2 **pass** (D=2: −0.1797 ≤ 0.01
and < benefit(50)). C3 **pass** (observable D=50: −0.1093;
D=100: −0.0719; both ≤ 0.005). C4 **pass** (switchable −0.0029 >
fixed −0.1797 at hidden D=2). **Inverted-U verdict: PASS.**

### Reading of the pattern (within the frozen design)

- Hidden-arm fixed benefit is monotone increasing in \(D\) across
  the whole grid, crossing zero between \(D=10\) and \(D=25\)
  (descriptive log-scale interpolation puts the crossing near
  \(D\approx15\), i.e. regime durations modestly longer than the
  EMA retention horizon of ~10 steps; this interpolation is not a
  registered estimand). Gross benefit has the same ordering at
  every \(D\); upkeep (0.02) shifts levels, never signs of the
  ordering.
- Observable-arm benefit is negative at every \(D\) and increases
  toward zero only as switches become rare (at \(D=1000\) the EMA
  is wrong only briefly after each switch; gross −0.006). Memory
  never helps when the present cue is exact — the redundancy
  control behaves as §33 requires, with no leakage.
- Switchable upkeep works where it should and fails where the gate
  is blind: at hidden D ≤ 10 it disables memory almost entirely
  (active 1.6–7.9%) and holds benefit ≈ 0 instead of the fixed
  arm's −0.04…−0.18. At hidden D ≥ 25 it pays an opportunity cost
  (benefit below fixed at every D ≥ 25; active fraction only
  0.29–0.76 because disagreement stays above the re-enable
  threshold much of the time even when memory is helping). In the
  observable arm at D ≥ 10 the disagreement gate rarely triggers
  (active 0.81–1.00), so switchable ≈ fixed and does not rescue
  the (already ≤ 0) cost — reported as a gate-design limitation,
  not hidden.

## 4. Limitations

1. **Single task family.** Binary regime, geometric (memoryless)
   durations, one cue accuracy (0.75), one EMA rate (α = 0.1), one
   upkeep (0.02), symmetric rewards. The crossing point and effect
   sizes are properties of this calibration; the registered content
   is the *pattern* (signs/orderings in C1–C3), not the magnitudes.
2. **One-track retention.** Real systems (and the Formula's Two
   Memories question) use multiple timescales; a single EMA cannot
   test fast+slow interactions. A multi-rate extension would need
   its own registration.
3. **EMA ≠ optimal filtering.** A Bayesian regime tracker would
   dominate the EMA here; the study tests the timescale-matching
   *shape* for a simple, widely-used memory class, not optimality.
4. **Observable arm is an idealisation** (exact cues). It functions
   as a leakage/redundancy control, not as a realistic environment.
5. **Switchable gate is heuristic** (disagreement-rate hysteresis);
   its mid-\(D\) opportunity cost is reported above. A principled
   gate (estimated hazard vs retention) is future work, separately
   registered if pursued.
6. **Simulation only.** No inference to organisms, agents in the
   wild, or economies is drawn. Consistency with the *E. coli*
   dwell pattern is qualitative (both show benefit collapsing when
   retention mis-matches regime persistence); mechanisms differ
   (EMA vs molecular dilution) and neither result evidences the other.

## 5. Reproducibility

- Exact rerun: `python3 scripts/memory_timescale_sweep.py evidence/memory_timescale_results.json`
  in `supermaxlol/eoir-data` at commit `92521b1`; standard-library
  only, integer-seeded, platform-independent stream generation
  (`random.Random` with integer seeds).
- Evidence bundle (run `49670128122`): results JSON (all 16 cells,
  both benefit types, CIs, criteria), `script_sha256.txt`,
  `code_commit.txt`, `selftest.json`, full log.
- Registration (this study's frozen protocol, criteria, and
  amendment history): `PREREGISTRATION_MEMORY_TIMESCALE.md`, committed
  (`a17fbdc`) before dispatch.

## 6. Conclusion

In this task family, memory value obeys the registered
timescale-matching pattern: harmful when regimes switch much faster
than retention, worthless-to-harmful when the present observation
already suffices, and increasingly valuable as hidden regimes
persist — with switchable upkeep protecting the stale regime at a
measurable opportunity cost elsewhere. The inverted-U verdict
passes as registered. This narrows, but does not settle, the
empirical status of §33: the condition survives a controlled test
designed to be able to fail it, in a simulation whose limits are
stated above.
