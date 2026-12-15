# Preregistration — Batch-12 root-cause follow-up studies (F1–F12)

Date: 2026-12-15 (frozen before any run in this batch). Each study
addresses one root cause from `DIAGNOSTIC_ALL_FAILURES.md`. Standing
rules: script SHA-256 committed before dispatch; synthetic self-test
gates each run; one-shot per study; no tuning after results; all
cells/arms reported regardless of verdict.

Frozen scripts (commit `889c63e` in `supermaxlol/eoir-data`):

| Script | SHA-256 |
|---|---|
| `scripts/batch12_sims.py` (F1,F2,F3,F4,F12) | `88b43857b3fe2a700ced493b9abf9894bdde1c052d527021afc955793c6246c1` |
| `scripts/ltee_citrate_permutation.py` (F10) | `c037a0ab70ee06bed3cba6a9f4276fdcab84f4fae3949ef9193a168d95224145` |
| `scripts/ltee_antimutator_freq.py` (F11) | `4ea24d4825007ce7f39ff7f5369859aa0438a4e317352062ea1c3c60388c08ed` |

Workflows: `eoir-batch12-sims.yml` (dispatch input = study id),
`eoir-batch12-data.yml` (input F10/F11; checked-out data by pinned
SHA where needed). Pre-freeze disclosure: F10's first synthetic
asserted p < 0.05 for a pool whose exact null probability is
C(50,2)/C(100,2) ≈ 0.247 — assertion arithmetic error, fixed by
changing the synthetic pool (90×0 + 10×100) before freezing;
analysis code unchanged.

## Runnable now (dispatched under this registration)

### S-F2 — Observability sweep (addresses F2 redundancy)
Sim (batch12_sims F2): hidden binary regime D ∈ {10,100}, cue
accuracy q ∈ {0.55,…,1.0}; EMA(α=0.1, upkeep 0.02) benefit vs
reactive, 200 paired episodes/cell, seed master 20261220.
**Criterion:** benefit(D100, q=0.55) ≥ benefit(q=0.75) >
benefit(q=0.95) **and** benefit(q=1.0) ≤ 0.005.

### S-F3 — Feedback × audit factorial (addresses F3)
Scalar loop (θ switches q100 steps; y = θ + N(0,0.3); m = EMA(y);
x ← (1−k+δ)x + (θ−m) + ε; audit resets m on 5 consecutive
|y−m|>1.2). Arms δ ∈ {0,0.3,0.6} × audit {off,on}, k=0.25, 100 paired
episodes. **Criterion:** at δ=0.6, audit-on beats audit-off (paired
CI > 0) **and** audit-off δ=0.6 trails audit-off δ=0 (CI < 0).

### S-F4 — Brake boundary map (addresses F4)
Same loop, δ=0, audit off; k ∈ {0,0.1,0.25,0.4} × switch scale
σθ ∈ {0.3,1,2}; score −mean|x| − 0.05k. **Criterion:**
benefit(k=0.25, σ=2) > 0 **and** benefit(k=0.25, σ=0.3) ≤ 0 **and**
benefit(σ=0.3) < benefit(σ=2).

### S-F12 — Adaptive-α single store (addresses F12 transient/upkeep)
Three EMAs (α ∈ {0.02,0.1,0.3}) in one store-selection policy
(expert accuracy, decay 0.99, tie→α=0.1; single upkeep 0.02) vs
fixed α=0.1. Envs: D ∈ {50,100,250} + mixed blocks (Study 111 gen),
hidden cues, 200 paired episodes/cell, seed 20261223.
**Criterion:** adaptive > fixed at D=100, D=250, **and** mixed
(paired CI excludes 0 above at each).

### S-F1 — Component degeneracy ablation (addresses F1)
Cue-task agents, 32 configs of (BND median-filter, MEM EMA,
ATT action-hold, BRK flip-limit, AUD reset-on-disagreement;
costs MEM 0.02, ATT 0.005), envs {hidden D10, hidden D100,
observable D100}, 60 paired episodes/env, seed 20261224.
**Criterion:** in ≥1 environment, some ≤3-component config beats
the full 11111 config (paired CI excludes 0 above). Top-3 configs
per environment reported regardless.

### S-F10 — Citrate permutation test (addresses F10 power)
Blount Table 1 pinned counts (imported from frozen H2 script;
totals asserted in-run). Combined statistic = sum of mutant
generations over all experiments; null = per-experiment draws
without replacement from screened pools, 200,000 draws, seed
20261225. **Criterion:** combined one-sided p ≤ 0.01.
Per-experiment p reported.

### S-F11 — Population-specific sweep timing (addresses F11)
Good trajectories (pinned) + clone acquired/baseline sets (H10
definitions, primary pops Ara+3/Ara−2/Ara−4). Statistic = Σ_pops
(mean first-≥50% gen of acquired-sweeping genes − mean of
baseline-sweeping genes); null = 10,000 within-pop label
permutations, seed 20261226. **Criterion:** p ≤ 0.01 and statistic
> 0. Candidate lists (acquired genes first ≥50% in [30000,45000])
reported descriptively.

## Registered but DEFERRED (designs frozen here; runs await data)

### S-F5 — Payment contingency, adequately powered replication
Root cause F5 was specificity absence + instability + power.
Design: new field sample sized ex ante for the SI×shock interaction
at family α=0.01 with ≥30 clusters/arm (wild bootstrap + Holm as in
Gate 2), owned-plot specificity arm retained, train/holdout split by
village pre-registered. **Trigger to run:** new VDSA-equivalent
panel data obtained and pinned. No rerun on Gate-2 data.

### S-F6/F7 — EOIR correction *direction* (new mechanism)
Root cause F6/F7 was wrong-level attribution for correction
*occurrence*. New estimand: among corrected appeals, predict
correction direction (remand/BCR-type vs sustain-type outcomes as
coded in the successor dictionary) from pre-appeal extremity,
respondent arm primary, government specificity arm, uniform ≤3y
follow-up (C-design), hash-split primary — on the **next EOIR
archive edition** (2027+) so no outcome is reused from Gate 1 /
successor analyses. **Trigger:** new edition bridged (hash, decided
shares) under the Gate-1 successor bridge protocol. Design-only
until then; no outcome codes on seen editions.

### S-F8 — HMDA permutation-floor repair replication
Root cause F8 was 50-permutation floor. Design: fresh HMDA year
holdout replicating Study 104's five terms with ≥5,000 permutations
for all permutation contrasts (floor 1/5001 ≪ Holm threshold).
**Trigger:** fresh-year HMDA data pinned. (Study 104 already passed
all terms on its holdout; this is a durability replication, not a
rescue of 102.)

### S-F9 — Source-switch replication at honest size
Root cause F9 was an optimistic registered floor (+0.05 vs observed
+0.034). Design: independent proteome-allocation dataset (Schmidt
et al. 2016 PRIDE PXD000458-class deposit, pinned by accession +
hashes) with the Study 103 estimand and floor set at the *observed*
Study-103 effect size as the minimum interesting effect, frozen
before download outcomes are examined. **Trigger:** dataset pinned
and bridge-validated. No re-registration on Study-103 data.

Deliverables per runnable study: results JSON from its one-shot run
(`eoir-data/evidence/batch12_*`) + section in
`EMPIRICAL_RESULTS_BATCH12.md` (this batch's results document,
written after all runnable studies complete). Deferred studies
produce no results until their triggers fire.

## Amendment A1 (2026-12-15, pre-results for F3/F4/F12/F1)

F2 completed under the original script hash (`88b43857…`, run
49674727569) and stands. The first F3 dispatch (run 49674787387)
**failed with no results written**: at feedback δ=0.6 the loop state
diverges by design (gain 1−k+δ = 1.35 > 1) and float scores overflowed
in the summary statistics. No outcome/verdict was produced or seen.
Fix (commit `48a1652`, new script SHA-256
`928f973acced941edd549f0ea8c6965ed15908e2d7fa16857446ba9f2a55bcc3`):
loop state saturates at ±100 after each update (clipped-buffer
convention of the earlier sims), and the self-test now includes a
δ=0.6 finiteness case. The clip binds only in the unstable regime
(F3 δ=0.6 audit-off arm; rarely F4 k=0 arm) and is part of the frozen
design for F3/F4 reruns. F12/F1 do not use `loop_score` and are
unaffected by the clip; their runs proceed under the new script hash.
F10/F11 scripts/hashes unchanged.
