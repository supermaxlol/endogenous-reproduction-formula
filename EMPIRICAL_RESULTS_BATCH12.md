# Empirical Results — Batch-12 root-cause follow-ups (F1–F12)

Date: 2026-12-15. Registration: `PREREGISTRATION_BATCH12.md` (frozen
before all runs; Amendment A1 for the F3 overflow disclosed therein).
Scripts (commit `889c63e`, A1 `48a1652`): `batch12_sims.py`
(SHA-256 `88b43857…` for F2; `928f973a…` post-A1 for F3/F4/F12/F1),
`ltee_citrate_permutation.py` (`c037a0ab…`),
`ltee_antimutator_freq.py` (`4ea24d48…`). Runs: F2 49674727569,
F3 49674787387 (failed, overflow, no results — see A1) →
49674942402, F4 49674981785, F12 49675031579, F1 49675072532,
F10 49675199202, F11 49675260997 — all successful one-shot
dispatches under the frozen hashes. Evidence:
`eoir-data/evidence/batch12_*_results.json` (+ hashes/self-tests).

Each study below addresses one root cause from
`DIAGNOSTIC_ALL_FAILURES.md`. Verdicts are exactly as registered;
failed criteria are reported as failures with the root-cause
refinement they produced.

## S-F1 — Component degeneracy ablation: PASS

32 configurations of (BND, MEM, ATT, BRK, AUD) in a cue task,
3 environments. **Criterion met:** in every environment, ≥1
≤3-component configuration beats the full 11111 assembly (paired
CI excludes 0): hidden-D10 best ≤3 = BND-only (10000) 0.781 vs full
0.646; hidden-D100 best = MEM-only (01000) 0.908 vs full 0.842;
observable-D100 best = none (00000) 1.000 vs full 0.936. Different
single components win different environments (filter under fast
switching, memory under persistence, nothing under exact cues) —
degeneracy/multiple-realizability confirmed in-task; the full
assembly pays component costs and interferences (ATT hold, BRK flip
limit, AUD resets) without compensating gains here. This addresses
F1's root cause directly: separateness is not necessary; the
winning assembly is environment-dependent.

## S-F2 — Observability sweep: FAIL as registered (refined root cause)

EMA(α=0.1) benefit vs reactive, D=100: q=0.55 → +0.072, 0.65 → +0.182,
0.75 → +0.162, 0.85 → +0.075, 0.95 → −0.022, 1.0 → −0.072. Registered
criterion required benefit(0.55) ≥ benefit(0.75) — **false**: benefit
peaks at intermediate cue informativeness (q≈0.65) and declines both
ways (too little cue information → the past is uninformative too;
too much → redundancy, confirmed at q=1). D=10 benefits are ≤0 at
all q (stale regime throughout). The redundancy half of F2's root
cause is confirmed (benefit → ≤0 as q→1, cf. Study 108); the
low-q ordering prediction was wrong and is corrected here: memory
value is an inverted-U in *observability* as well as in persistence.

## S-F3 — Feedback × audit factorial: FAIL as registered (design lesson)

At δ=0.3 and δ=0.6 both audit arms saturate at the ±100 state clip
(mean scores ≈ −99.8…−100.0); audit rescue diff = 0.000 exactly.
Feedback harm (δ=0.6/audit-off vs δ=0: −99.54) triggers trivially by
saturation. **Root cause found:** the audit lever acts on the
*estimate* \(m\), but divergence lives in the *state* \(x\) whose
gain (1−k+δ = 1.35) exceeds 1 — resetting \(m\) cannot bound \(x\).
Reconciliation must gate the feedback gain/state itself to rescue a
diverging loop. The registered criterion (rescue > 0) fails; the
mechanism lesson is recorded for any successor design (which would
need its own registration; none started).

## S-F4 — Brake boundary map: FAIL as registered (boundary in magnitude)

Brake (k=0.25) benefit vs k=0 is positive at every switch scale
(σ=0.3: +9.07; σ=1: +10.62; σ=2: +14.38; score units −mean|x| − 0.05k),
monotone increasing in σ. Registered criterion required
benefit(σ=0.3) ≤ 0 — **false**: in a no-delay loop the brake always
pays (damping reduces |x| variance at every scale; the 0.05k cost is
negligible against random-walk divergence of the k=0 arm). The F4
boundary from Studies 28–100 (pays only at higher mismatch cost)
is therefore a *magnitude* gradient here, not a sign flip; a sign
flip requires delay (known to destabilise brake loops) or
scale-matched costs — a different design, not pursued by retuning
this one.

## S-F12 — Adaptive-α single store: FAIL overall (mixed component passes)

Adaptive-α (expert-selected α ∈ {0.02,0.1,0.3}, single upkeep 0.02)
vs fixed α=0.1 net benefit differences: D=50 −0.0044, D=100 −0.0079,
D=250 −0.0041 (all CIs below 0); **mixed +0.0129 [+0.0115, +0.0144]**
(CI above 0). Registered criterion required wins at D=100, D=250
**and** mixed — **false** as a conjunction. Reading: store-selection
helps exactly in the mixed-persistence environment it was built for
(the first dual-family win anywhere), but pays a small selection-noise
tax in single-D environments where fixed α=0.1 was already matched.
With Studies 109–111 this closes the EMA-store-selection family in
this task: no variant beats fixed α=0.1 in single-D regimes, and the
mixed-regime gain (+0.013) does not offset the single-D losses under
any environment prior tried. Recorded as a component pass inside an
overall registered fail; not re-registered by tuning.

## S-F10 — Citrate permutation test: PASS

Authors'-method mean-generation Monte Carlo (200,000 draws, seed
20261225) on the pinned Blount Table 1: combined statistic
Σ mutant generations = 508,000; **combined p = 0.0017 ≤ 0.01
(criterion met)**. Per-experiment p: Exp1 0.0081, Exp2 0.00058,
Exp3 0.082. This addresses F10's root cause directly: the BIC
comparison was the wrong resolution tool for 17 rare events; the
permutation test on the same pinned counts supports potentiation
(state-dependent accessibility) at the registered standard, with
Exp3 alone still non-significant (fewest mutants per screened
culture). H2's verdict stands as recorded (BIC mixed); S-F10 is a
separately registered test with its own verdict.

## S-F11 — Population-specific sweep timing: PASS (candidate list descriptive)

Acquired genes (H10 sets) sweep to ≥50% later than baseline-hit
genes in all three primary populations: mean first-≥50% differences
Ara+3 +16,992 generations (640 acquired-sweeping vs 796
baseline-sweeping genes), Ara−2 +16,053 (318 vs 844), Ara−4 +21,028
(412 vs 517); combined statistic 54,072, label-permutation
**p = 0.0001 ≤ 0.01 (criterion met)**. Candidate lists (acquired
genes first ≥50% in [30,000, 45,000], full lists in evidence JSON)
are descriptive priorities only. **Caveat stated plainly:** acquired
status is defined from late clone hits, which correlates with late
population presence; the permutation null (label shuffles within
sweeping genes) does not fully remove detection correlation, so
this supports "post-peak-acquired genes sweep late, population-
specifically" — it does not confirm any gene as an antimutator.
Locus-level claims require separately registered trajectory tests.

## Deferred studies (registered designs, triggers in PREREGISTRATION_BATCH12.md)

- **S-F5 payment replication:** awaits new field panel (≥30
  clusters/arm). Not run.
- **S-F6/F7 EOIR correction-direction:** awaits next EOIR edition
  (2027+) bridge. Design frozen in registration; no outcome codes
  on seen editions. Not run.
- **S-F8 HMDA durability replication (≥5,000 permutations):** awaits
  fresh-year data pin. Not run.
- **S-F9 source-switch replication:** awaits pinned proteome
  deposit bridge. Not run.

## Batch summary

| Study | Addresses | Verdict |
|---|---|---|
| S-F1 degeneracy ablation | F1 | **PASS** |
| S-F2 observability sweep | F2 | FAIL (inverted-U in q found instead) |
| S-F3 feedback × audit | F3 | FAIL (audit lever on wrong state variable) |
| S-F4 brake boundary | F4 | FAIL as registered (magnitude gradient, no sign flip in no-delay loop) |
| S-F12 adaptive-α | F12 | FAIL overall (mixed component passes) |
| S-F10 citrate permutation | F10 | **PASS** (p = 0.0017) |
| S-F11 sweep timing | F11 | **PASS** (p = 0.0001; candidates descriptive) |
| S-F5, S-F6/F7, S-F8, S-F9 | F5, F6/F7, F8, F9 | Deferred with frozen designs + triggers |

Net root-cause progress: F1 (degeneracy confirmed in-task), F2
(refined to inverted-U in observability), F10 (resolved by correct
test), F11 (population-specific late sweeps confirmed as pattern,
loci unconfirmed), F12 (mixed-environment component win located,
overall fail). F3/F4 produced design lessons (audit must gate gain;
brake sign-flip needs delay). F5/F6/F7/F8/F9 remain data-gated by
design, not by difficulty of registration.
