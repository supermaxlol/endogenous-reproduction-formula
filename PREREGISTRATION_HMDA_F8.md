# Preregistration — F8 HMDA durability replication of Study 104

Date: 2026-12-15 (frozen before the run). Addresses failure F8
(`DIAGNOSTIC_ALL_FAILURES.md`): Study 102's permutation floor made
its shuffled-grouping term unpassable; Study 104 repaired it at
1,000 permutations on Maine/Montana. This is a durability
replication on **fresh states and years** with 5,000 shuffles.

Script: `eoir-data/scripts/hmda104_replication.py` SHA-256
`eaa89647aabaed8d752256b0984a22b1ca9e35f5a55bedd67262526ccd10e6dc`
(commit `b0421c7`); workflow `eoir-hmda-f8.yml` downloads both
Data Browser CSVs in-run and asserts their SHA-256 pins, records
the script hash, and gates on a synthetic self-test (LOO aggregates
vs brute force; Newton gradient ≈ 0; AUC known case; end-to-end
synthetic run) — all passed locally before freezing.

**Declared reconstruction:** Study 104's code and preregistration
files are not present in either repository (only
`EMPIRICAL_RESULTS_104.md`). Where that record describes quantities
in prose (strata scores, the flat model's 8 detail indicators), this
registration re-specifies them explicitly in the script docstring
(strata = standardised county/LEI-mean extremeness and within-group
atypicality over the 4 nested variables, training medians split;
flat detail = 8 binary indicators listed there) and labels the
study a *reconstruction replication*, not a byte-identical rerun.
All other elements mirror Study 104 as documented: outcome
(denied=3 vs originated=1), equal 16-feature budget per model,
λ=10 ridge on standardised features (Newton implementation,
intercept unpenalised), n/(n+20) shrinkage (state target for
county, overall for LEI), LOO train / full-train test aggregates,
median imputation from train, post-decision & demographic
exclusions, Holm family α=0.01 over five one-sided contrasts,
floors (crossover ≥ 0.02, global advantage ≥ 0.01), <100 denials
per primary stratum ⇒ uninformative flag, bootstrap 2,000
(seed 20261227), shuffles seed 20261228.

## Fresh substrate (chosen after seeing only sizes/structure)

- States **New Hampshire + Idaho** (not used in 102 VT/WY or
  104 ME/MT; pairing mirrors 104: small New England + small
  Mountain West; 56 counties total vs 104's 72 — declared).
- Years: **train 2024, test 2025** (upper layer = last year's
  county/institution reporting applied to this year's applications).
- Files (Data Browser API, `actions_taken=1,3`, issued once each
  for the bridge on 2026-12-15; workflow re-downloads + asserts):
  2024: 99,982 rows, 37,941,729 bytes, SHA-256 `044fdcd98e148c1abc166befee8185380b94219f91cb6d502ece71eb000fb1fa`;
  2025: 114,712 rows, 43,520,874 bytes, SHA-256 `358a49f47d8dbea54f6ac105af3ab6f1a0fe560ceceeb39bda0dde905392c874`.
  Bridge counts (design only, no model fitted): 2024 NH 39,655
  (9,418 denied) + ID 60,327 (12,478); 2025 NH 45,122 (9,513) +
  ID 69,590 (12,983); core-field missingness ≤7.7%.

## Registered terms (identical logic to Study 104)

Five one-sided contrasts, Holm at family α = 0.01: (1) crossover
(global AUC diff − local AUC diff), (2) global AUC nested−flat,
(3) local AUC flat−nested, (4) true vs shuffled grouping on global
nested AUC with **5,000 permutations** (floor 1/5001 ≈ 0.0002 —
passable under Holm by construction, repairing F8), (5) global
calibration log-loss flat−nested. Bootstrap 2,000 within-stratum
resamples; shuffle refits warm-started (8 Newton iterations,
declared). **Strong support** requires all five Holm passes +
floors (crossover ≥ 0.02, global ≥ 0.01). Failure terms mirror 104:
crossover ≤ 0, crossover Holm-fail, or shuffled Holm-fail withdraws
the nested-benefit claim for this substrate (partial otherwise).

Scope unchanged from 104: reporting geometry for mortgage-denial
prediction in two small states. No claim about consciousness,
five-organ architecture, or economies beyond this geometry.

Deliverable: `EMPIRICAL_RESULTS_HMDA_F8.md` + evidence
(`eoir-data/evidence/hmda_f8_results.json`, data/script hashes,
self-test) from the one-shot run.
