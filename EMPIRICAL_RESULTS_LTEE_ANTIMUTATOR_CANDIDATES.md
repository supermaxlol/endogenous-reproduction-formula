# Empirical Results — Study 107 H10 (T2): antimutator compensation candidates

**Status: complete. Primary criterion NOT met** (no excess recurrent
post-peak acquisition across the three fixed-driver mutator
populations). Secondary late-all statistic exceeds its null, shown
below to be the previously established convergence signal rather than
a post-peak acquisition effect. Candidate generation only, as
registered; no locus is confirmed or nominated by this study.

| Item | Value |
|---|---|
| Registration | `REAL_MEASUREMENT_LTEE_REGISTRATION.md` H10 amendment (frozen 2026-12-15, before the run) |
| Script | `eoir-data/scripts/ltee_antimutator_candidates.py` SHA-256 `ec97185afeccf4466a9f9971f37539f962d2cd2737b0a63b3bb4d3c1ffec7958` @ commit `0ee748f` |
| Data | `barricklab/LTEE-Ecoli@2307710381e66f9ee9b651bb850fdb15b2002a53` (checked out by SHA in-workflow; hashes recorded in-run) |
| Run | GitHub Actions `49670637830` (success; synthetic self-test passed in-run) |
| Evidence | `eoir-data/evidence/ltee_antimutator_candidates_results.json` (+ script/genomes/reference hashes) |

## Abstract

H6–H8 established that in Ara+3, Ara−2 and Ara−4 the first-hit
mutator allele remains fixed while the mutation-accumulation slope
declines after its peak — a within-lineage compensation signature —
without identifying compensatory loci. H10 asked whether
post-peak clones show recurrent second-site gene hits across these
three populations beyond a length-weighted null. They do not:
observed recurrent acquisition (S = 337) sits *below* the null mean
(375.9; p = 0.9931). Whatever slows accumulation after the peak in
these populations is not shared second-site CDS hits detectable at
clone sampling resolution. The secondary late-all statistic does
exceed its null (1,686 vs p95 1,595), but that set retains baseline
hits and is dominated by the parallel-evolution genes already
established by H3/H9; it is not evidence for post-peak compensation
loci.

## 1. Background

H4 dated mutator onsets (repair-gene hits coincident with
3.5–8.4× accumulation jumps). H6 resolved epoch slopes: mutator-group
accumulation peaks in E2 (5,000–20,000 generations) and declines
thereafter (Ara−2 to baseline). H7 tracked exact driver alleles in
clones: in Ara+3 (*mutS* INS + *mutH* SNP), Ara−2 (*mutL* INS) and
Ara−4 (*mutL* DEL) the driver stays fixed in sampled clones through
50,000 generations while slopes fall — decoupling consistent with
within-lineage compensation rather than lineage replacement (the
Ara+6/Ara−1 pattern). H8 confirmed population-frequency fixation
for Ara+3/Ara−4-type drivers. H10 tests the natural genomic
follow-up: are there *recurrent* second-site mutations acquired
after the peak that could implement compensation?

## 2. Methods

### 2.1 Data and gene-hit definition

Barrick-lab clone genome diffs (`.gd` positions vs REL606) at the
pinned commit; gene hit = mutation position inside a CDS span of
`reference/REL606.csv` (as H3/H4/H7). Common timepoints only
(500; 1,000; 1,500; 2,000; 5,000; 10,000; 15,000; 20,000; 30,000;
40,000; 50,000 generations; equal effort). Ara−3's extra
intermediate clones fall outside common timepoints except where
noted; Ara−3 is a descriptive comparator only.

### 2.2 Windows and sets (frozen)

- **Baseline window:** generations ≤20,000 (16 clones/population in
  the primary set).
- **Post-peak window:** generations ≥30,000 (6 clones/population).
- **Acquired set** (primary): post-peak gene hits − baseline gene
  hits − H4 mutator set {*mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ*}
  (second-site only; the driver genes themselves cannot be
  candidates).
- **Late-all set** (secondary): post-peak gene hits − mutator set
  (baseline hits retained).

### 2.3 Statistic, null, and criterion (frozen)

Primary populations: Ara+3, Ara−2, Ara−4. Statistic
\(S_{acq}=\sum_g\binom{k_g}{2}\) over acquired sets (max 3 per gene).
Null: 10,000 length-weighted samples without replacement from the
CDS-name universe excluding the mutator set (4,259 genes), preserving
each population's acquired count (Efraimidis–Spirakis keys, seed
20261217; H3/H9 method). Criterion: excess recurrent acquisition
supported iff observed \(S\) > null p95; empirical
\(p=P(S_{null}\ge S_{obs})\) reported regardless. Secondary:
late-all sets, 2,000 permutations, no verdict. Ara+6, Ara−1, Ara−3:
counts only.

### 2.4 Verification

Synthetic self-test (statistic + sampler logic) passed locally and
in-workflow before the outcome step; workflow records script,
code, genomes, and reference hashes pre-run. Bridge counts computed
during design (acquired 797/519/596; observed \(S=337\)) match the
registered run exactly, confirming file parsing and set construction.

## 3. Results

**Table 1.** Per-population clone/gene counts (mutator set excluded
from acquired/late counts as registered).

| Population | Baseline clones | Baseline genes | Post-peak clones | Acquired genes | Late-all genes |
|---|---:|---:|---:|---:|---:|
| Ara+3 (primary) | 16 | 1,010 | 6 | 797 | 1,490 |
| Ara−2 (primary) | 16 | 1,056 | 6 | 519 | 1,391 |
| Ara−4 (primary) | 16 | 648 | 6 | 596 | 1,125 |
| Ara+6 (comparator) | 16 | 1,352 | 6 | 1,018 | 2,084 |
| Ara−1 (comparator) | 16 | 48 | 6 | 1,216 | 1,258 |
| Ara−3 (comparator) | 20 | 60 | 8 | 839 | 878 |

**Table 2.** Registered statistics.

| Analysis | Observed \(S\) | Null mean | Null p95 | Empirical p | Verdict |
|---|---:|---:|---:|---:|---|
| Primary: acquired sets | 337 | 375.9 | 403 | 0.9931 | **Not supported** (obs < null mean) |
| Secondary: late-all sets | 1,686 | 1,551.2 | 1,595 | 0.000 | Exceeds null (no verdict registered) |

299 genes are acquired-recurrent in ≥2 primary populations and 19 in
all three (ECB_02652, *bioB*, *cadC*, *cycA*, *dcuD*, *fhuA*, *fldB*,
*glgX*, *lacZ*, *nrdF*, *phoA*, *sgcE*, *srlD*, *yagU*, *ybjD*, *yddE*,
*ygiF*, *yicC*, *yjiH*) — but at counts *below* length-weighted
expectation given the acquired-set sizes, so recurrence at this
sampling resolution carries no excess signal. The late-all all-three
list (227 genes) contains the established parallel genes (*nadR*,
*iclR*, *pykF*, *malT*, *hslU*, *thrA*, …), identifying the secondary
excess as H3/H9 convergence retained in late clones, as anticipated
in the registration's reading rules.

## 4. Interpretation (bounded)

The H10 primary result is a clean negative for the specific
hypothesis tested: post-peak compensation in Ara+3/Ara−2/Ara−4 is
**not** implemented by recurrent second-site CDS hits shared across
the three populations at detectable clone frequency. Remaining
explanations, none distinguished by these data: (i) compensation
loci are population-specific (parallel phenotypic solution,
different genes — consistent with 19 all-three genes being at/below
null expectation); (ii) causative changes are regulatory/intergenic
or outside CDS-overlap detection; (iii) slope decline reflects
purifying selection on mutation load / changing clonal-interference
regime rather than antimutator alleles; (iv) causative alleles rose
to frequencies below clone-sampling detection (2 clones/timepoint)
in post-peak windows. A locus-level claim would require
population-frequency trajectories for specific candidates
(registered separately, if pursued) — H10 nominates none.

## 5. Limitations

1. Sparse sampling: 2 clones/timepoint; “acquired” means first
   *observed* in post-peak clones — a gene can appear acquired by
   baseline sampling miss (16 baseline clones mitigate but do not
   eliminate this; the null preserves set sizes, not detection
   histories).
2. CDS-overlap hits only; regulatory, intergenic, and synonymous-
   mediated effects are invisible to this design.
3. Windows are coarse brackets (≤20k vs ≥30k); onset/decline timing
   within windows is unresolved (H6 epoch resolution is the finer
   clock, and it is clone-count based).
4. Three-population statistic: max \(S\) contribution per gene is 3;
   power to detect weak recurrence is limited — the observed
   *below-null* point estimate nonetheless excludes the strong
   recurrent-second-site pattern the design targeted.
5. Comparator populations are descriptive only (Ara−3 denser
   sampling disclosed in Table 1 clone counts).

## 6. Reproducibility

- Rerun: `python3 scripts/ltee_antimutator_candidates.py genomes evidence/ltee_antimutator_candidates_results.json`
  with `barricklab/LTEE-Ecoli@2307710381…` checked out at `genomes/`
  (numpy required for the null sampler; workflow installs it).
- Evidence (run 49670637830): results JSON, script/genomes/reference
  hashes, self-test output, log — `eoir-data/evidence/`.
- Registration: H10 amendment in
  `REAL_MEASUREMENT_LTEE_REGISTRATION.md` (commit `6eb5fe9`, frozen
  before dispatch).

Files: registration above; script
`eoir-data/scripts/ltee_antimutator_candidates.py`; this document.
H10 does not alter H1–H9 or Study 108.
