# Study 106 completions registration (frozen pre-run, descriptive)

Date: 2026-12-16. Scope: the two named open items in
`EMPIRICAL_RESULTS_106.md` §6(3) — (i) Mori EV2/EV3 condition labels for
named Spotlight condition classes; (ii) Granados replicates file for
publisher `nucLocNorm` and replicate-level Brake inference.
Both are descriptive completions of already-run bridges, not new
primary claims. Scripts were frozen and hashed before either was run
on the real files; synthetic self-tests only were run locally.

## Frozen scripts and sources

- `eoir-data` commit `26334fd`:
  `scripts/mori_spotlight_classes.py` SHA-256
  `dfd6d9ce8953cf6e4d21245766ca708d36f10f7c4062cce48fc236226d927844`;
  `scripts/granados_replicates.py` SHA-256
  `3a57a9ae4a007d0a19b78abd7ef33a621cefc892f071bcb9302f6a6101e7942f`.
  Workflow `eoir-completions.yml` records both hashes in evidence
  before running, runs synthetic self-tests first.
- Mori sources: EuropePMC supplementary zip for PMC8144880
  (Mori et al. 2021, CC BY 4.0). EV8 file SHA-256
  `15795fc3…b854` and EV9 `50efbf4a…d244e74` — identical to the
  programme’s Study-103 pins (verified in-session). EV2 sample sheet
  (53 rows) and EV3 sample sheet (36 rows) from the same zip.
- Granados sources: Edinburgh DataShare `10.7488/ds/2214`
  (Granados et al. 2018, PNAS): `fig2_stress_type_expts.json`
  SHA-256 `5d9f9fa1…adcd5` (Study-106 pin, verified);
  `fig2_stress_type_replicates.json` (14,360,462 B;
  MD5 `f6f94871541f018c38689ddb2a98996f` as downloaded, to be
  re-verified in-run).

## Mori frozen analysis

- EV9 (36 samples): classes = EV3 `Group` column with forward-fill
  (EQ353 calibration samples / C-limitation / A-limitation /
  R-limitation). Pairwise L1 = Σ|Δmass fraction| (Study-106 units).
  Report mean-within vs between-group distances, per-group median
  within distances, and label-permutation p (2,000 shuffles,
  seed 20261215, one-sided within ≤ observed).
- EV8 (30 samples Lib-01…30): classes = EV2 `Description` column.
  Within-class pairs listed with L1 and percentile among all pairs
  (descriptive only; replicated classes are few).
- Files analysed separately; no cross-file (batch) comparisons.
  Column sums to 1 checked and reported.

## Granados frozen analysis

- Replicates file: hog1/nacl rep1 (211 cells) + rep2 (206 cells),
  publisher `nucLocNorm` matrices, origin index 49 both, 96 points.
  Per replicate: median/IQR of per-cell peak over indices
  [origin, origin+24] (~0–60 min at the files’ ~2.5 min spacing;
  no times vector is deposited in this file — assumption recorded),
  fraction peak > 1, median pre-origin value (baseline check).
- Expts file: reproduce Study 106’s derived quantity on hog1/nacl
  (210 cells): baseline median nucLoc over t∈[−60,0) from deposited
  per-cell times; peak over t∈[0,60] of nucLoc/baseline
  (published median 1.612 — sanity target, not a new estimand).
- No cell-level matching between reps and expts files (counts differ
  211+206 vs 210; no cell IDs deposited). Replicate consistency is
  reported descriptively with n = 2 replicates; no replicate-level
  significance claim is made. Bridge labels from Study 106 unchanged.
