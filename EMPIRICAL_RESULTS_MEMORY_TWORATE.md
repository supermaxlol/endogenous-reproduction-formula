# Empirical Results — Study 109 (T6): two-timescale vs single-timescale memory

**Status: complete. Registered verdict FAIL (C1 not met).** The frozen
dual-rate instantiation (fast α = 0.3 + slow α = 0.02, equal weights,
double upkeep) does **not** beat single-rate EMA (α = 0.1) where
regimes persist: it loses at D = 50 and D = 100 on both net and gross
scores, with paired CIs excluding zero. It wins only where single
memory is itself harmful (D ≤ 10). Stale-tail (C2) and
observable-redundancy (C3) controls behave as registered. This
falsifies the dual-rate advantage *as instantiated here*; it does not
falsify two-timescale memory in general (weights, rates, upkeep, and
adaptive combination are all free parameters this study froze).

| Item | Value |
|---|---|
| Registration | `PREREGISTRATION_MEMORY_TWORATE.md` (frozen 2026-12-15, before the run) |
| Script | `eoir-data/scripts/memory_tworate_sweep.py` SHA-256 `8960ccd2d5ced1decf035594af6996c3f3696d5a6ee06931a6f9d99334681269` @ commit `ed1cab8` |
| Run | GitHub Actions `49672437927` (success; synthetic self-test passed in-run) |
| Evidence | `eoir-data/evidence/memory_tworate_results.json` (+ hash, self-test) |

## Abstract

Study 108 established single-rate EMA memory benefit rising with
regime persistence in a hidden-regime cue task. Study 109 asked
whether a frozen dual-rate memory (fast α = 0.3, slow α = 0.02,
equal weights, upkeep 0.04/step vs 0.02 single) beats the single
rate where persistence is long. It does not: at D = 50 dual − single
= −0.0282 [−0.0296, −0.0267] and at D = 100 −0.0409 [−0.0420, −0.0398]
(net). Dual also trails on gross score (e.g. D = 100: 0.1607 vs
0.1816), so the deficit is not an upkeep artefact: the equal-weight
fast store injects cue noise (accuracy 0.75) into the combined
estimate faster than the slow store's persistence benefit accrues.
Dual wins only at D ≤ 10 (+0.03…+0.04), where both memories are
net-harmful and the fast store merely lessens the stale damage.
C2 (stale tail) and C3 (observable redundancy, dual ≤ 0) pass.
Verdict: **FAIL as registered.**

## 1. Background

Study 108 (`EMPIRICAL_RESULTS_MEMORY_TIMESCALE.md`) found
single-EMA (α = 0.1) net benefit monotone in regime duration D:
−0.180 (D=2) → +0.213 (D=1000), zero between D=10–25, and ≤ 0 in the
observable arm at all D. The Two-Memories question (Part V) predicts
timescale separation should help when the environment contains
regularities at multiple persistence scales. Study 109 freezes one
concrete dual instantiation — chosen a priori from retention-time
reasoning (fast ≈ 3 steps, slow ≈ 50 steps), equal combination
weights, per-store upkeep — so the claim can fail cleanly.

## 2. Methods

Identical environment to Study 108 (binary regime, switch prob 1/D,
\(D\in\{2,5,10,25,50,100,250,1000\}\); hidden cue accuracy 0.75;
observable exact; T = 2000, burn-in 100; 200 paired episodes/cell;
master seed 20261217). Policies: reactive; single EMA α = 0.1
(upkeep 0.02); dual EMA (α_fast = 0.3, α_slow = 0.02, combined
0.5/0.5, upkeep 0.04). Benefits paired vs reactive; dual−single
paired difference with 95% CI. Criteria (frozen): **C1** hidden
D ∈ {50,100}: dual > single with CI excluding 0 above; **C2** dual
benefit(D=2) < dual benefit(D=50); **C3** observable D ∈ {50,100}:
dual benefit ≤ 0.005. Verdict = C1 ∧ C2 ∧ C3. Synthetic self-test
(passed locally and in-workflow): persistent noisy regime dual
gross 1.000 > reactive 0.750; block-2 exact regimes dual gross
0.967 < reactive 1.000. Full design in the registration.

## 3. Results

**Table 1.** Net benefits vs reactive and paired dual−single differences.

| Cell | Reactive | Single net | Dual net | Dual gross | Dual−single net [95% CI] |
|---|---:|---:|---:|---:|---:|
| Hidden D=2 | 0.7500 | −0.1797 | −0.1376 | −0.0976 | +0.0421 [+0.0410, +0.0432] |
| Hidden D=5 | 0.7507 | −0.1099 | −0.0665 | −0.0265 | +0.0433 [+0.0422, +0.0445] |
| Hidden D=10 | 0.7505 | −0.0427 | −0.0111 | +0.0289 | +0.0316 [+0.0302, +0.0331] |
| Hidden D=25 | 0.7508 | +0.0567 | +0.0516 | +0.0916 | −0.0051 [−0.0065, −0.0037] |
| Hidden D=50 | 0.7498 | +0.1158 | +0.0877 | +0.1277 | **−0.0282 [−0.0296, −0.0267]** |
| Hidden D=100 | 0.7498 | +0.1616 | +0.1207 | +0.1607 | **−0.0409 [−0.0420, −0.0398]** |
| Hidden D=250 | 0.7497 | +0.1933 | +0.1539 | +0.1939 | −0.0394 [−0.0405, −0.0383] |
| Hidden D=1000 | 0.7491 | +0.2142 | +0.1839 | +0.2239 | −0.0303 [−0.0311, −0.0296] |
| Observable D=50 | 1.0000 | −0.1105 | −0.0899 | −0.0499 | +0.0206 [+0.0195, +0.0217] |
| Observable D=100 | 1.0000 | −0.0719 | −0.0728 | −0.0329 | −0.0010 [−0.0018, −0.0001] |

(Observable D=2…1000 single/dual values in evidence JSON; all dual
observable benefits ≤ −0.033, hence ≤ 0.005.)

**Criteria:** C1 **FAIL** (D=50 and D=100 dual−single negative, CIs
exclude 0 *below* zero). C2 **pass** (dual D=2 −0.138 < D=50 +0.088).
C3 **pass** (observable dual benefits −0.090, −0.073 ≤ 0.005).
**Verdict: FAIL.**

### Reading (bounded)

- The dual deficit at D ≥ 25 is present in **gross** scores (e.g.
  D=100 gross dual 0.1607 vs single 0.1816), so doubled upkeep
  (0.02 of the 0.041 net gap) is only half the story. Mechanistically
  in this task: with cue accuracy 0.75, the fast store (retention
  ~3 steps) mostly tracks cue noise; giving it 50% weight in the
  combined estimate flips actions on noise even when the slow store
  is right. The single α = 0.1 store (retention ~10) is simply
  better matched to this grid's persistence range.
- Dual's only wins are in the stale region (hidden D ≤ 10), where
  faster tracking lessens harm — dual is still net-negative there.
  A dual architecture with regime-adaptive weights (trust fast store
  when switching is fast, slow store when persistent) is a different
  claim — closer to Study 108's switchable arm, which itself paid an
  opportunity cost at large D — and would need its own registration.
- Nothing here contradicts Study 108 (single-rate timescale
  matching) or T3 (bacterial dilution). It narrows the Two-Memories
  claim: timescale separation with fixed equal weights is not
  sufficient; combination must itself be regime-sensitive.

## 4. Limitations

1. One frozen instantiation (α ∈ {0.3, 0.02}, weights 0.5/0.5,
   upkeep 0.02/store). Other rates/weights/upkeep could differ —
   exploring them post hoc on this grid would be tuning; any variant
   needs a fresh registration (ideally fresh seeds).
2. Binary geometric regimes, single cue accuracy (0.75), symmetric
   rewards — fast-store noise penalty is calibrated to these.
3. EMA class only; a Bayesian multi-timescale filter is a different
   policy class not tested here.
4. Simulation only; no organism/economy inference drawn.

## 5. Reproducibility

- Rerun: `python3 scripts/memory_tworate_sweep.py evidence/memory_tworate_results.json`
  at commit `ed1cab8` (standard library only, integer seeds).
- Evidence (run 49672437927): results JSON, script hash, self-test.
- Registration: `PREREGISTRATION_MEMORY_TWORATE.md` (commit
  `df75150`, frozen before dispatch).

Study 109 does not alter Study 108, T2/H10, or T3.
