# Empirical Results — Study 107 H3: LTEE parallel evolution (convergence)

Date: 2026-12-16. Registration: `REAL_MEASUREMENT_LTEE_REGISTRATION.md`
H3 amendment (frozen; script SHA-256 `78aeff62…db3f` @ `eoir-data f1b36a4`,
genomes pinned `barricklab/LTEE-Ecoli@2307710381…`). Run: 49663524506
(success; synthetic self-test passed in-run). Data: GenomeDiff (.gd)
clone files vs REL606 reference; CDS annotation from
`reference/REL606.csv` (4,328 CDS features parsed).

## Primary result (latest-generation clones, equal effort)

Gene-hit sets from the 2 clones/population sampled at generation
50,000 (all 12 populations). Statistic \(S=\sum_g\binom{k_g}{2}\):

- **Observed S = 7,754** (2,147 genes hit in ≥2 populations;
  1,140 in ≥3; 539 in ≥4).
- Length-weighted null (target-size by CDS length, per-population
  hit counts preserved): mean 6,931.7, 95th percentile 7,049;
  **p = 0/10,000** (no null replicate reached the observed S).
- Uniform null (sensitivity): mean 5,485.0, p95 5,574, p = 0/10,000.

Parallel evolution is therefore strongly enriched beyond both
target-size-weighted and uniform chance, at equal sampling effort.

Top parallel genes (populations hitting, of 12): *nadR*, *iclR*,
*pykF* (12/12); *hslU*, *malT*, *nmpC* (11/12); *thrA* (10);
*arcA*, *hsdS*, *metH*, *ybaL* (9); *spoT*, *manB*, *ycbB*, *araA* (8).

## Sensitivity (union over clones ≥20,000 generations)

S = 11,417 (2,577 genes ≥2 pops; 1,596 ≥3; 837 ≥4) vs
length-weighted null mean 10,345.6, p95 10,484, **p = 0/10,000**;
uniform null mean 8,372.1, p = 0/10,000. Same top genes
(*nadR/iclR/pykF/nmpC* in 12/12). Disclosed imbalance: Ara−3 has
44 clones ≥20,000 generations vs 8/population elsewhere, inflating
its union set — hence sensitivity only, as registered.

## Interpretation and caveats

- Per-population hit counts are dominated by mutator history:
  latest-clone gene counts range 44 (Ara+4) to 1,914 (Ara+6);
  the six Mutator.Ever populations in the 2013 fitness file are
  exactly the high-count ones. The null preserves each
  population’s count, so mutator-driven volume does not explain
  the excess — the *identity concentration* on specific genes does.
- Most mutations in mutator clones are neutral hitchhikers;
  gene-level parallelism at k ≥ 8–12 nevertheless far exceeds
  target-size chance, matching the published parallel-evolution
  literature (e.g. *pykF*, *nadR* dynamics in Barrick et al. and
  Blount et al.).
- Gene assignment is by CDS-span overlap of mutation position
  (overlapping CDSs both credited; intergenic mutations unassigned
  and excluded from sets). Clone sampling is 2 clones/population at
  50,000 generations; polymorphic mutations in unsampled lineages
  are missed equally across populations by design.
- Verdict under the frozen criterion: **H3 supported** — parallel
  hits are enriched beyond length-weighted chance in both the
  primary (equal-effort latest clones) and sensitivity sets.
  This is the convergence half of the LTEE pattern (H2 showed the
  contingent half: one citrate innovation in 12 populations,
  gated by prior state).

Files: `eoir-data/evidence/ltee_convergence_results.json` (+ hashes);
script `scripts/ltee_convergence.py`; registration above.
