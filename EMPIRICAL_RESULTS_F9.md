# Empirical Results — F9 proteome source-switch replication

Author: Shehzad Ahmed, Dhaka, 16 December 2026. Registered before
analysis: `PREREGISTRATION_F9_PROTEOME.md` (formula repo, commit
`bf2e431`). Script `eoir-data/scripts/proteome_f9.py` SHA-256
`8fb3d1bb4ddf00bba699c480c16f9282f00116431490b6c2976f8712cd95d20f`;
one-shot run 49684766237 (success; in-run hashes match the frozen
pins: xlsx `3280a13f…241912f`, script as above). Evidence:
`eoir-data/evidence/proteome_f9_results.json` (commit `4ebcfc4`).

## Verdict: FAIL at the registered size

Support required family delta ≥ 0.034 **and** permutation
p ≤ 0.01. Observed: **family delta +0.0020** (median +0.0021;
unit-bootstrap 95% CI [+0.0009, +0.0030]; positive in 10 of 11
carbon units), permutation p = 0.00050 (the 1/2001 floor; permuted
family effects median −0.0011, p95 +0.0005). The direction term
passes decisively; the size term fails by a factor of ~17. The CI
excludes both zero and anything near 0.034. Recorded as a failure
at the registered size, per the preregistration; no smaller floor
is adopted on these data.

Per-unit deltas (r_competitor → r_selective): Glucose +0.0011
(0.969→0.970), Acetate −0.0018 (0.976→0.974), Fumarate +0.0012,
Glucosamine +0.0005, Glycerol +0.0021, Pyruvate +0.0007, Xylose
+0.0044, Mannose +0.0035, Galactose +0.0030, Succinate +0.0026,
Fructose +0.0046. Analysis set as bridged: 2,359 sheet rows →
2,358 after UniProt dedupe → 2,057 complete-positive (all dataset
2), matching the outcome-blind bridge exactly.

## Root cause (extends F9 diagnosis)

The Study-103 estimand does not transfer at its registered size
because the substrate's headroom differs by an order of magnitude.
In Study 103 the median competitor predicted held-out source
fitness at r = 0.854, leaving +0.146 of correlation headroom; the
selective increment +0.034 used about a quarter of it. In the
Schmidt proteome the competitor already predicts held-out carbon
conditions at r ≈ 0.958–0.982 (protein identity dominates
log-abundance across carbon sources), leaving at most ~+0.02–0.04
of headroom for *any* predictor — the 0.034 floor sat at or above
the mathematical ceiling for most units before the run began.
The class-mean signal is real (permutation floor, 10/11 units
positive, CI away from zero) and minuscule (it closes roughly
5–10% of the remaining 1 − r gap). This is the same failure type
as the original F9 — a precisely estimated effect smaller than
the registered minimum — amplified by a ceiling artefact of the
correlation-difference scale on a high-baseline substrate.

## What this does and does not change

- Study 103's A-P1 verdict stands unchanged (failed at 0.05 on
  Keio; the +0.034 estimate was honest). F9 now adds: the same
  estimand at the 103-observed size does **not** replicate on an
  independent proteome-allocation substrate. Source-switch
  selective impairment generalises strongly in fitness space
  under stress (A-P2, +0.303) and weakly across nutrient sources
  (+0.034), and in abundance space it is detectable but
  negligible as a correlation increment (+0.002).
- No rescue is registered on the Schmidt substrate: re-flooring
  at, say, 0.001 because the CI excludes it would repeat the
  exact post-hoc move F9 was created to forbid. A future test of
  abundance-space source-switching would need a different
  estimand (e.g. improvement on a residual/1 − r² scale, where
  the ceiling does not bind) frozen before outcomes on a fresh
  substrate — this run's numbers may motivate that design choice
  but cannot confirm it.
- Scope as registered: allocation-geometry bridge only. Nothing
  here bears on organ benefit claims in either direction.
