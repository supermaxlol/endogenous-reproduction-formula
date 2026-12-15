# Empirical Results — Study 107 H6: mutator accumulation slopes by epoch

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` H6 amendment (frozen;
script SHA-256 `132122ca…ca58a` @ `eoir-data 12e605b`; genomes
pinned `2307710381…`). Run: 49665399941 (success; synthetic
self-test passed in-run). Descriptive analysis as registered;
no significance claim beyond the counts/ratios below.
Epoch slopes are endpoint differences of per-timepoint mean
mutation counts (2 clones/timepoint, common timepoints only;
Ara−3 extra intermediate clones excluded from primary).

## Group epoch slopes (mutations per generation)

| Epoch | Mutator pops (n=6) | Non-mutator pops (n=6) |
|---|---:|---:|
| E1 500→5,000 | 0.01207 | 0.00254 |
| E2 5,000→20,000 | **0.03632** | 0.00193 |
| E3 20,000→40,000 | 0.02766 | 0.00146 |
| E4 40,000→50,000 | 0.02730 | 0.00146 |

Mutator-group slope peaks in E2 and declines ~25% by E3–E4 while
remaining ~19× the non-mutator rate. Non-mutator slopes gently
decline across epochs (0.0025 → 0.0015).

## Per-population patterns

- **Early-onset mutators peak in E2 then decline:** Ara+3
  (first hit 5,000; E1 already 0.0337 → E2 0.0497 → E4 0.0162);
  Ara−2 (5,000; 0.0290 → 0.0349 → E4 0.00095, i.e. back to/below
  baseline by 40–50k — the strongest compensation/replacement
  signature in the set); Ara−4 (10,000; E1 normal 0.0026 →
  E2 0.0422 → E4 0.0213).
- **Ara+6** similarly jumps in E2 (0.0013 → 0.0872, the largest
  single-epoch slope) and declines thereafter (E3 0.0409,
  E4 0.0331) — resolving H4’s diluted cumulative ratio (1.15):
  onset was in the E2 window, first *detected* in sampled clones
  at 20,000.
- **Late-onset mutators still rising at E4:** Ara−1 (first hit
  30,000; E3 0.0358, E4 0.0364) and Ara−3 (first hit within common
  timepoints 40,000; E3 0.0106 → E4 0.0559, the highest E4 slope).
  No compensation window is observable for these within 50,000
  generations.
- Non-mutator Ara+1 (late dnaQ hit at 40,000 in H4) shows a normal
  declining slope profile (0.0039 → 0.0020) — consistent with a
  passenger hit in sampled clones, as noted in H4.

## Interpretation (bounded)

Within-population epoch slopes sharpen H4’s cumulative-average
picture into dated onsets: accumulation rate jumps by an order of
magnitude in the epoch containing each population’s first detected
repair-gene hit, peaks, and — for early-onset lineages — partially
declines thereafter (Ara−2 to baseline), the expected signature of
antimutator compensation and/or replacement by non-mutator
competitors under clonal interference. Clone sampling is sparse
(2 clones/timepoint), so onset epochs are brackets, not dates, and
no compensation *mechanism* (second-site repair restoration vs
lineage replacement) is distinguished by these data. That
distinction needs population allele-frequency trajectories
(Good et al. 2017 data), registered separately if pursued.

Files: `eoir-data/evidence/ltee_mutator_slopes_results.json`
(+ hashes); script `scripts/ltee_mutator_slopes.py`;
registration above.
