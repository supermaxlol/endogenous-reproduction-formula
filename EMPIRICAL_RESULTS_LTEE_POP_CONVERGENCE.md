# Empirical Results — Study 107 H9: population-level convergence

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` H9 amendment (frozen;
script SHA-256 `a57d09dc…f41ae` @ `eoir-data c9aac60`; data
`benjaminhgood/LTEE-metagenomic@6eec1338…` (all 12 annotated
timecourses) + `barricklab/LTEE-Ecoli@2307710381…` REL606 CDS
lengths, 4,266 CDS genes). Run: 49668269555 (success; synthetic
self-test passed in-run). Only CDS-mapped genes and generations
≤60,000 enter (1,000,000+ clone-encoded columns excluded, per
registration).

## Primary result (genes with an allele reaching ≥50%)

Statistic \(S=\sum_g \binom{k_g}{2}\) over per-population
≥0.50 gene sets, as in H3:

| Quantity | Value |
|---|---:|
| Observed \(S\) | **13,817** |
| Length-weighted null mean (10,000 permutations) | 12,606.6 |
| Null p95 | 12,752 |
| Empirical p | **0 / 10,000** |
| Criterion (obs > p95) | **Met** |

Per-population ≥0.50 gene counts are dominated by the mutator
populations (Ara+6: 2,358; Ara+3: 1,879; Ara−1..4: 1,083–1,450)
versus 83–163 in the six non-mutator populations. The null
preserves each population’s count, so the ~10% excess is
concentration of high-frequency gene hits on shared genes, not
mutator volume. Five genes reach ≥0.50 in all 12 populations
(*pykF*, *nadR*, *iclR*, *malT*, ECB_01992) — the first three are
exactly H3’s clone-level 12/12 genes.

## Secondary (any-row distinct-gene sets, no verdict registered)

Observed \(S=41{,}571\) vs null mean 38,517.3 (p95 38,730,
0/2,000 ≥ obs); 26 genes have ≥1 annotated row in all 12
populations. Reported beside the primary as registered.

## Interpretation (bounded, as registered)

Population-level convergence holds at the ≥50% frequency scale,
extending H3’s clone-level result to Good et al.’s
within-population trajectories and to 60,000 generations. The
excess over the length-weighted null is modest (~1.10× primary,
~1.08× secondary) because sampling without replacement from
4266 genes at mutator set sizes (up to 2,358) forces substantial
overlap even under the null. Stated limit from the registration:
≥0.50 gene sets include hitchhiking alleles that rode selective
sweeps, so the statistic measures shared high-frequency gene
*occupancy*, not parallel selection on each gene. H9 does not
alter H1–H8.

Files: `eoir-data/evidence/ltee_pop_convergence_results.json`
(+ hashes); script `scripts/ltee_population_convergence.py`;
registration above.
