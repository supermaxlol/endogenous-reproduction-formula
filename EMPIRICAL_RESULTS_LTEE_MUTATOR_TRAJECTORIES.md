# Empirical Results — Study 107 H8: mutator allele frequency trajectories

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` H8 amendment (frozen;
script SHA-256 `dd9c97a7…0274e` @ `eoir-data 29beda7`; data
`benjaminhgood/LTEE-metagenomic@6eec1338…`, Good et al. 2017).
Run: 49667180898 (success; synthetic self-test passed in-run).
Descriptive analysis as registered: per mutator population, the
mutator-gene row (H4 gene set) first reaching frequency ≥0.50 in
the population timecourse (AC/DP every 500 generations to 60,000),
plus later mutator-gene rows first reaching ≥0.25 as compensation
candidates. Source caveat (found at bridge, pre-freeze): Good
et al.’s indel encoding differs from clone-diff representation,
and each file carries 20 extra clone-encoded columns
(generation codes 1,000,500+); the reported driver generations
and 60,000 frequencies use only the ≤60,000 population
timepoints, and spans below are truncated to ≤60,000.

## Driver alleles (population frequency resolution)

| Population | Driver | First ≥0.50 | Freq at 60,000 | ≥0.50 span (≤60k) |
|---|---|---:|---:|---|
| Ara+3 | *mutS* indel @2752473 | 3,000 | 1.0 | 3,000–60,000 |
| Ara−2 | *mutL* indel @4375766 (repeat row) | 2,500 | 0.0 | 2,500–41,000 |
| Ara−4 | *mutL* indel;-6 @4375766 | 8,000 | 1.0 | 8,000–60,000 |
| Ara+6 | *dnaQ* missense @239636 | 21,000 | 1.0 | 21,000–60,000 |
| Ara−3 | *mutS* nonsense @2753768 | 35,000 | 1.0 | 35,000–60,000 |
| Ara−1 | *mutY* missense @2988792 | 30,000 | 0.57 | 30,000–60,000 (intermittent, n=19) |

## Refinements of H4–H7 (descriptive)

- **Exact allele concordance where positions match:** Ara+3’s
  driver is the *mutS* INS at 2,752,473 seen in H7 clones —
  population frequency passes 0.50 by generation 3,000 and stays
  fixed to 60,000, while H6 slopes decline after E2. Ara−1’s
  driver is the *mutY* SNP at 2,988,792 from H7, but at
  population level it reaches ≥0.50 only intermittently
  (peak ~0.8 near 30,500, ~0.27–0.57 late) — clonal-interference
  polymorphism, consistent with H7’s clone-level loss/polymorphism.
  Ara−3’s driver is one of the two *mutS* SNPs in H7
  (@2,753,768): population sweep begins at 35,000 (clones first
  show it at 40,000) and fixes by ~45,000.
- **Ara+6’s sweeping driver is *dnaQ*** (@239,636, first ≥0.50 at
  21,000, fixed to 60,000) — not the *mutY* allele in 1/2 clones
  at 20,000 that H7 tracked as lost. The population driver rose
  between 20,000 (freq 0.19) and 25,000 (freq 1.0), matching
  H6’s E2 slope jump to 0.087.
- **Later mutator-gene alleles are common** (compensation
  candidates, descriptive only): rows first reaching ≥0.25 after
  the driver’s ≥0.50 crossing number 8 (Ara+3), 10 (Ara+6),
  4 (Ara−1), 2 (Ara−2), 5 (Ara−3), 3 (Ara−4), including further
  *mutS* alleles in Ara+6/Ara−3 and *mutM* alleles reaching
  frequency 1.0 in Ara+3/Ara−1/Ara−4. These are candidates for
  hitchhiking, second-site, or antimutator changes; H8 does not
  distinguish them.
- **Ara−2 discordance (flagged, not smoothed over):** the Good
  et al. *mutL* repeat-indel row (@4,375,766; complex allele
  string) falls from 0.88 at ~41,000 to 0.0 by 51,000–60,000,
  whereas H7 clone diffs show the *mutL* INS allele in sampled
  clones at 50,000 and H6 slopes collapse to baseline by E4.
  The two measurements disagree in detail — most plausibly
  because Good et al.’s row aggregates repeat-length variants
  at this locus rather than tracking the exact clone allele —
  but they agree that the high-accumulation regime ends in
  Ara−2 after ~40,000 generations. Ara−4’s *mutL* row at the
  same position stays fixed to 60,000, so the row is not
  uniformly uninformative; the Ara−2 read is reported as
  discordant/encoding-sensitive.

## Interpretation (bounded)

At population resolution the H7 mechanism split holds with
sharper dates: drivers sweep and fix while accumulation slopes
(H6) later decline in Ara+3/Ara−4/Ara+6/Ara−3 (within-lineage
persistence), Ara−1 remains polymorphic under clonal
interference, and Ara−2’s regime ends earliest. No new
significance claim is registered for H8; frequencies are the
authors’ published AC/DP timecourses re-tabulated under the
frozen rule above.

Files: `eoir-data/evidence/ltee_mutator_trajectory_results.json`
(+ hashes); script `scripts/ltee_mutator_trajectories.py`;
registration above.
