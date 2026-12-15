# Empirical Results — Study 107 H7: mutator allele fate tracking

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` H7 amendment (frozen;
script SHA-256 `02ec9048…ac414` @ `eoir-data d19b550` after a
print-key engineering fix; genomes pinned `2307710381…`).
Runs: 49666049104 (results JSON complete; footer print crashed on
a key name) and rerun 49666334600 (success; results verified
byte-identical to the first run). Descriptive analysis as
registered; clone sampling is 2 clones/timepoint/population
(Ara−3 has 3–4 at some common timepoints from denser sampling
around citrate emergence, disclosed in tracks).

## First-hit alleles and their fates (≥40,000-generation clones)

| Population | First hit (common clones) | Allele(s) | Late classification |
|---|---:|---|---|
| Ara+3 | 5,000 | *mutS* INS 2752473 + *mutH* SNP 2864346 (both clones) | **Both fixed** in sampled clones at every later timepoint (2/2 through 50,000) |
| Ara−2 | 5,000 | *mutL* INS 4375786 | **Fixed** (2/2 through 50,000) |
| Ara−4 | 10,000 | *mutL* DEL 4375781 | **Fixed** (2/2 through 50,000) |
| Ara+6 | 20,000 | *mutY* SNP 2989642 (1/2 clones) | **Lost** (0/2 from 30,000 on); other mutator alleles appear later (8 distinct after first hit) |
| Ara−1 | 30,000 | *mutH* SNP 2864911 + *mutY* SNP 2988792 (clone 1), *mutH* SNP 2864970 (clone 2) | **Polymorphic/lost**: each first allele 1/2 at 30–40k, 0/2 at 50k; late clones carry other mutator alleles (frac any-hit ≥40k = 1.0) |
| Ara−3 | 40,000 | *mutS* SNP 2753451 + *mutS* SNP 2753768 | **Polymorphic → swept in sample**: 1/2 at 40k, 2/2 at 50k (both alleles co-occur) |
| Ara+1 (non-mutator flag) | 40,000 | *dnaQ* SNP 239002 | Polymorphic → 2/2 at 50k, with **no** accumulation-rate jump (H6 slope normal) — passenger/late-sublineage pattern |

## Mechanism reading (registered, descriptive)

- **Within-lineage persistence with slope decline** (Ara+3, Ara−2,
  Ara−4): first-hit alleles remain fixed in sampled clones through
  50,000 while H6 epoch slopes decline from their E2 peaks
  (Ara−2 to baseline). That decoupling — allele fixed, accumulation
  slowed — is the compensation signature (antimutator/second-site
  changes elsewhere in the genome and/or purifying selection on
  load), not allele loss. Additional distinct mutator-gene alleles
  after first hit: Ara+3: 5, Ara−2: 4, Ara−4: 2.
- **Lineage turnover** (Ara+6, Ara−1): first-hit alleles are lost
  or polymorphic while *other* mutator-gene alleles take over
  (Ara+6: 8 later alleles; late clones all carry some hit) —
  replacement of mutator sublineages, consistent with clonal
  interference among competing mutator clones.
- **Late sweeps in progress** (Ara−3 *mutS* pair at 40–50k;
  Ara+1 *dnaQ*): sampled clones at the final timepoint cannot
  distinguish a rising mutator sublineage from a passenger sweep;
  H6 slopes resolve Ara−3 as rate-jumping (0.0559 in E4) and
  Ara+1 as rate-normal, respectively.

## Limits

2 clones/timepoint cannot estimate allele frequencies; “fixed/lost”
means fixed/lost *in sampled clones*. Allele identity is position+
signature exact-match from .gd entries; regulatory mutations
outside CDS spans are not tracked (a mutator driver outside the
frozen gene set or span would be missed — Ara+6’s E2 slope jump
preceding its first detected gene hit is consistent with such a
detection lag). No significance claim is registered for H7.

Files: `eoir-data/evidence/ltee_mutator_allele_results.json`
(+ hashes); script `scripts/ltee_mutator_alleles.py`;
registration above.
