# Preregistration — Study 112: exact Bayesian regime filter vs fixed EMA

Date: 2026-12-15 (frozen before the run). Menu item 1 of
`MECHANISM_EXPANSION.md`'s non-EMA memory line, written after the
dual-rate line closed (Studies 109–111, F12): the exact HMM forward
filter is the optimal filter for the binary geometric-switching
task and bounds what any causal memory variant can gain gross of
upkeep. No weight/rate retuning on the 108–111 grids is involved.

Script: `eoir-data/scripts/memory_bayes112.py` SHA-256
`23d349cdc33fe2a31f0a5c6d078786ac67cce685a9b4510102c9cbd86756d2fc`
(commit `d22ab57`), importing the frozen Study-108 module
`memory_timescale_sweep.py` (SHA-256 `43afb228…59270`) unchanged for
the generator, reactive/EMA policies, constants and per-cell seeds
(master 20261216) — streams are therefore identical to Study 108
and paired against its policies. Workflow `eoir-memory112.yml`
records both hashes and gates on a synthetic self-test (exact-cue
Bayes≡reactive identity; constant-cue posterior steady state;
persistent-regime Bayes ≥ EMA gross), passed locally pre-freeze.

## Frozen additions (only these differ from Study 108)

- **bayes**: exact forward filter, hazard p = 1/D known per cell,
  emission q = 0.75 (hidden arm) / exact observation (observable
  arm), prior 0.5, action 1[posterior ≥ 0.5] after observing X_t
  (Study-108 timing), upkeep 0.02/step charged identically.
- **bayesD100**: same filter with hazard fixed p = 1/100 in every
  cell (misspecified-hazard robustness; descriptive only).
- Grid, episodes (200/cell), T = 2000, burn-in 100: identical.

## Registered criteria

Primary cells: hidden arm, D ∈ {50, 100, 250} (where fixed-EMA
benefit was positive in Study 108).

- **B1 (gap exists):** paired gross gap (bayes − fixed EMA) > 0
  with 95% CI (episode-level paired differences) excluding 0 in
  all three primary cells.
- **B2 (gap material):** gross gap at D = 100 ≥ 0.010. Anchor:
  half the per-step upkeep, and the size of the diagnostic
  oracle-dual gross edge (+0.010–0.015) that still lost net to
  upkeep in Study 111's decomposition — a Bayes gap below this
  could not have rescued any same-upkeep variant family.
- **Verdict "material Bayes gap" = B1 ∧ B2.** Otherwise the gap is
  recorded at its measured size (exists-but-immaterial if B1
  only; ≈0 if neither). Observable arm, D ∈ {2,5,10,25,1000},
  bayesD100, and net gaps are reported descriptively.

Interpretation bounds: the known-hazard filter is an upper bound
purchasable only with the true switching rate; bayesD100 prices
that assumption descriptively. Simulation only — no claim about
biological memory systems. If ≈0, the memory-class search in this
task is finished per the menu; if material, the gap localises
where a better single-store filter (menu item 2) could in
principle win, and any such study needs its own registration.

Deliverable: results section added to `EMPIRICAL_SYNTHESIS.md`
scorecard + evidence (`eoir-data/evidence/memory112_results.json`).
