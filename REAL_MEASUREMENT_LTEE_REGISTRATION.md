# Study 107 — LTEE calibration registration (v1.0: H2 frozen; H1 deferred)

Date: 2026-12-16. Purpose (decision-maker, 2026-12-16): use the Lenski
long-term evolution experiment as the falsification/calibration
playground for the formula — known \(S_0\), constant \(T\) (daily
1:100 transfer), replicated \(\Gamma\) (mutation+selection), frozen
archive of past states enabling replay counterfactuals.

## H2 (frozen now): citrate potentiation — state-dependent accessibility

- Data: Blount, Borland & Lenski (2008) PNAS 105:7899–7906, Table 1
  (PMC2430337, fetched 2026-12-16), transcribed in script with totals
  asserted (Exp1 72 reps/4 mutants; Exp2 340/5; Exp3 2800/8).
- Script: `eoir-data` commit `318e08c`,
  `scripts/ltee_citrate_potentiation.py` SHA-256
  `411354adbcde11979ab8afccf0ae68fa0a35f0b64ad96cf164515aca9efe2448`.
  Committed with this registration **before** the analysis run;
  workflow records the hash in evidence and gates on a synthetic
  self-test. No H2 model was fit before this commit.
- Models (per experiment Exp1/2/3 separately, Exp1 primary):
  constant rate vs step at breakpoint \(G^*\) (scan over observed
  generations; per-experiment pre/post rates free; shared-breakpoint
  combined scan supportive). BIC comparison (step counts breakpoint).
  Binomial for Exp1 (binary replay populations); Poisson rate for
  Exp2/Exp3 (mutant counts per replicate-exposure; units differ by
  design, hence supportive only). Fisher enrichment at G*=20,000
  (paper-highlighted) and at scan-best breakpoint (selection reported).
- Prediction being tested: a constant-hazard (rare-mutation) model
  cannot explain the replay distribution; a potentiated step
  (accessibility switches on after a state change) can, with
  breakpoint in the 20,000–30,500 region. Falsifier: constant model
  BIC ≤ step model BIC combined, or best breakpoint at the earliest
  generation with no pre/post separation.

## H1 (deferred): fitness-trajectory shape — data pin pending

Design ready (fit power-law vs exponential-saturation on
generations ≤20,000, predict 40,000–60,000 means out-of-sample),
but the trajectory dataset is not yet pinned under programme rules:
Dryad `gd3dq`/`0hc2m` file downloads now require a bearer token
(401 in-session), Science supplement returns 403, and the legacy
Lenski lab site is bot-blocked. H1 will be frozen by amendment once
the file is obtained and hash-pinned (candidate: Dryad gd3dq
`All.Hands.Concatenated.Data.csv`, 67,983 B). No H1 fit is run here.

## Scope note

H2 tests one calibrated claim of the formula (state-dependent
accessibility of a \(\Gamma\) move; §33/§36 potentiation in the
canonical proof copy, `papers/full_formula_unified_theory.md` in the
five-organ working folder). It does not test convergence statistics
(H3, genome data in `barricklab/LTEE-Ecoli`) or mutator dynamics;
those are listed as future amendments, not silently added.
