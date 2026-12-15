# Study 107 — LTEE calibration registration (v1.0: H2 frozen; H1 deferred)

Date: 2026-12-16. Purpose (decision-maker, 2026-12-16): use the Lenski
long-term evolution experiment as the falsification/calibration
playground for the formula — known \(S_0\), constant \(T\) (daily
1:100 transfer), replicated \(\Gamma\) (mutation+selection), frozen
archive of past states enabling replay counterfactuals.

## H2 (frozen now): citrate potentiation — state-dependent accessibility

- Data: Blount, Borland & Lenski (2008) PNAS 105:7899–7906, Table 1
  (PMC2430337, fetched 2026-12-16), transcribed in script with totals
  asserted (Exp1 72 reps/4 mutants; Exp2 340/5; Exp3 2800/8).
- Script: `eoir-data` commit `318e08c`,
  `scripts/ltee_citrate_potentiation.py` SHA-256
  `411354adbcde11979ab8afccf0ae68fa0a35f0b64ad96cf164515aca9efe2448`.
  Committed with this registration **before** the analysis run;
  workflow records the hash in evidence and gates on a synthetic
  self-test. No H2 model was fit before this commit.
- Models (per experiment Exp1/2/3 separately, Exp1 primary):
  constant rate vs step at breakpoint \(G^*\) (scan over observed
  generations; per-experiment pre/post rates free; shared-breakpoint
  combined scan supportive). BIC comparison (step counts breakpoint).
  Binomial for Exp1 (binary replay populations); Poisson rate for
  Exp2/Exp3 (mutant counts per replicate-exposure; units differ by
  design, hence supportive only). Fisher enrichment at G*=20,000
  (paper-highlighted) and at scan-best breakpoint (selection reported).
- Prediction being tested: a constant-hazard (rare-mutation) model
  cannot explain the replay distribution; a potentiated step
  (accessibility switches on after a state change) can, with
  breakpoint in the 20,000–30,500 region. Falsifier: constant model
  BIC ≤ step model BIC combined, or best breakpoint at the earliest
  generation with no pre/post separation.

## H1 (frozen by amendment, 2026-12-16): fitness-trajectory shape

Design ready (fit power-law vs exponential-saturation on
generations ≤20,000, predict 40,000–60,000 means out-of-sample),
but the trajectory dataset is not yet pinned under programme rules:
Dryad `gd3dq`/`0hc2m` file downloads now require a bearer token
(401 in-session), Science supplement returns 403, and the legacy
Lenski lab site is bot-blocked. **Amendment (data pin obtained via
Dryad API account token, 2026-12-16):** `Concatenated.LTEE.data.all.csv`
(Dryad 0hc2m file 21092; 68,275 B; SHA-256 `d9a4802f…2115b`), committed
as `eoir-data/data/ltee_fitness_2013.csv` @ `b2ad1a4` (928 assay rows,
generations 0–50,000, 12 populations, 9 Complete=Yes). Script
`scripts/ltee_fitness_shape.py` SHA-256
`4b0ef6b478b7ec21e5f4d7ac6421d92a3d3e166e92e166f42e5ef19302460d54`,
frozen before the H1 run; workflow records both hashes and gates on
a synthetic self-test. Frozen analysis: per-population-generation
mean fitness (replicates averaged); grand mean over Complete=Yes
populations (equal weights). Fit generations ≤20,000; validation
>20,000 (no parameter tuned on validation). Models: power
\(w=1+a t^b\) (k=2), exponential saturation \(w=A+B e^{-t/\tau}\)
(k=3, tau grid), linear comparator. **Primary criterion:** grand-mean
validation RMSE, power < exp. Secondary: per-population winner counts
and in-sample BIC. AllHands 40–60k data (different reference
competitor) are not used in H1 v1.0.

## Scope note

H2 tests one calibrated claim of the formula (state-dependent
accessibility of a \(\Gamma\) move; §33/§36 potentiation in the
canonical proof copy, `papers/full_formula_unified_theory.md` in the
five-organ working folder). It does not test convergence statistics
(H3, genome data in `barricklab/LTEE-Ecoli`) or mutator dynamics;
those are listed as future amendments, not silently added.

## H3 amendment (frozen, 2026-12-16): convergence statistics

Script `eoir-data/scripts/ltee_convergence.py` SHA-256
`78aeff6220eb1a3238ac9419dc60a82ab8a283f3ed452e7a53fe3178ee7fdb3f`
(commit `f1b36a4`), frozen before the run; workflow records the hash
and gates on a synthetic self-test. Data: `barricklab/LTEE-Ecoli`
pinned at `2307710381e66f9ee9b651bb850fdb15b2002a53` (checked out by
SHA in-workflow; genome-diff `.gd` positions + `reference/REL606.csv`
CDS annotation, 4,328 CDS features parsed at bridge).
Frozen analysis: PRIMARY sets = clones at each population’s maximum
sampled generation (50,000; 2 clones × 12 populations, equal effort);
gene hit = CDS overlap of ≥1 mutation position in those clones.
Statistic \(S=\sum_g \binom{k_g}{2}\). PRIMARY null: per-population
length-weighted sampling without replacement from the CDS universe
(10,000 Monte Carlo, seed 20261215), p = fraction \(S_{null}\ge S_{obs}\).
SENSITIVITY (no verdict): uniform-weight null; union over clones with
TIME ≥20,000 (Ara−3 has 44 such clones vs 8/population — imbalance
disclosed). Top parallel genes (k≥3) listed descriptively.

## H4 amendment (frozen, 2026-12-16): mutator dynamics

Script `eoir-data/scripts/ltee_mutator_dynamics.py` SHA-256
`f728798eb5bb2ae2173a2760d75867d9da2ea84373b905ef2d8dbabcf9ccbb10`
(commit `00f1276`), frozen before the run; workflow records script,
code, genomes-commit and `REL606.csv`
(SHA-256 `57d90d1e…1bd3`) hashes and gates on a synthetic self-test.
Frozen gene set: {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ}
(canonical MMR/GO/helicase/proofreading; presence in annotation
bridge-checked). Per population: first clone generation with a
mutator-gene hit; concordance vs Mutator.Ever flags in the pinned
2013 fitness file (Yes: Ara+3, Ara+6, Ara−1, Ara−2, Ara−3, Ara−4)
is a validation check, not a fitted parameter. Accumulation rate =
pooled mutations/clone-generation, pre-hit vs post-hit per mutator
population and pooled; non-mutator populations split at median clone
generation (descriptive control). Latest-window (≥40,000) rates
reported descriptively for compensation. No significance claim is
registered for H4 beyond the descriptive rate ratios and concordance
counts — clone sampling is sparse (2 clones/timepoint/population).

*Amendment (label fix, 2026-12-16):* first run 49664273711 completed
rates correctly but its Mutator.Ever concordance field compared
spaced 2013-file names (`Ara + 3`) against unspaced filename pops
(`Ara+3`), reading all False. Fix normalizes spaces only; rates,
hits and estimands are unchanged (verified identical on rerun).
New script SHA-256 `5a4848f5…3bb` @ `aaf6080`, superseding
`f728798e…` for the rerun reported in results.

## H5 amendment (frozen, 2026-12-16): AllHands 40–60k extension

Script `eoir-data/scripts/ltee_allhands_extension.py` SHA-256
`eeac0cc2e5fc9bce59d42d24a2d6fb97ca1497231534a2f2143f7c3d70f16eeb`
(commit `05dbe1c`), frozen before the run; workflow records script
and data hashes and gates on a synthetic self-test.
Data: 2013 concatenated fitness file as in H1
(SHA-256 `d9a4802f…2115b`) + Dryad gd3dq
`All.Hands.Concatenated.Data.csv` (67,983 B; SHA-256
`9646dea0…5182f`), committed as `data/ltee_allhands.csv`.
Estimator (authors’ R script): drop zero/missing-count rows;
generations \(\log_2((X_3\cdot2\times10^9)/(X_0\cdot2\times10^3))\)
per type; fitness vs the 40,000-generation common competitor
(REL10948 lineage) = evolved generations / competitor generations,
by Arabinose marker arm as in the script; median per
population-generation (42 assays per cell).
Frozen test: per-population power/exp/linear fits on 2013
generations ≤20,000 (H1 functions); PRIMARY metric = RMSE over
9 populations × {50,000, 60,000} of predicted vs observed growth
ratios \(W(t)/W(40{,}000)\) (competitor constant cancels);
criterion power RMSE < exp RMSE. SECONDARY: chained absolute
fitness (× 2013 Ara−5 mean fitness at 40,000) RMSE at 40/50/60k,
and Ara−5-vs-competitor sanity at 40,000 (expected ≈1).

## H6 amendment (frozen, 2026-12-16): mutator accumulation slopes

Script `eoir-data/scripts/ltee_mutator_slopes.py` SHA-256
`132122ca9b2df364256654ae168f4bbb470cfc6288d504a81dbf529540dca58a`
(commit `12e605b`), frozen before the run; workflow records script,
code, genomes and reference hashes and gates on a synthetic
self-test. Data: same pinned `barricklab/LTEE-Ecoli@2307710381…`
clone archive as H3/H4. Frozen analysis: common timepoints only
(500–50,000 as listed in script; equal effort, Ara−3 extras excluded);
per-population mean mutation count per timepoint (2 clones);
epoch slopes E1 500→5,000, E2 5,000→20,000, E3 20,000→40,000,
E4 40,000→50,000 (endpoint differences); group means for the six
Mutator.Ever populations vs the other six; first mutator-gene hit
recomputed within common timepoints (H4 gene set). **Descriptive
only** — no significance claim registered for H6 (n=6/group,
sparse clone sampling); compensation read as E4 slope vs each
population’s peak epoch slope. H4’s cumulative-rate ratios are not
recomputed or altered by H6.

## H7 amendment (frozen, 2026-12-16): mutator allele fate tracking

Script `eoir-data/scripts/ltee_mutator_alleles.py` SHA-256
`b359db67a1ab091c51b3b19deedc15dfad4452d04f47165765bd1b72e41f31da`
(commit `9559530`), frozen before the run; workflow records script,
code, genomes and reference hashes and gates on a synthetic
self-test. Data: same pinned genomes commit as H3/H4/H6.
Frozen analysis: common timepoints only (equal effort; Ara−3 extra
intermediate clones excluded from primary tracks); allele key =
(gene, type, position, signature fields) for mutations inside the
H4 frozen gene set {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ}.
Per Mutator.Ever population: first-hit allele(s) tracked across
common timepoints; classification from ≥40,000-generation clones
(fixed-in-sampled / lost-in-sampled / polymorphic); gene-level
persistence = fraction of ≥40,000 clones with any mutator-gene hit;
additional distinct mutator alleles after first-hit generation
counted descriptively. Mechanism reading registered in advance:
allele/gene lost late ⇒ lineage replacement; allele fixed while
H6 epoch slope declines ⇒ within-lineage compensation candidates.
Clone sampling is 2 clones/timepoint — classifications are coarse
and no significance claim is registered for H7.

*Amendment (print-key fix, 2026-12-16):* first run 49666049104
wrote complete results JSON, then crashed printing
(`first_mutator_hit_gen_common` vs actual `first_hit_gen_common`)
in both the script footer and workflow summary. Fix corrects the
key name only; analysis code path producing results is unchanged.
New script SHA-256 `02ec9048…ac414` @ `d19b550`; rerun results
verified identical to the first run’s JSON before reporting.

## H8 amendment (frozen, 2026-12-16): mutator allele frequency trajectories

Script `eoir-data/scripts/ltee_mutator_trajectories.py` SHA-256
`dd9c97a73fe76159904d2fc2aecb9454207a6edf1e026c7485d98d10d650274e`
(commit `29beda7`), frozen before the run; workflow records script,
code and data hashes and gates on a synthetic self-test. Data:
`benjaminhgood/LTEE-metagenomic@6eec13381ccdeaa89c7651a8196c7adb6a970d4a`
(Good, McDonald & Desai 2017), `data_files/` annotated timecourses
for the six mutator populations only (p3=Ara+3, p6=Ara+6, m1=Ara−1,
m2=Ara−2, m3=Ara−3, m4=Ara−4 per the repo’s
`population_samples.csv`). Frozen analysis: rows with Gene in the
H4 set {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ}; frequency at each
generation = AC/DP (DP>0); candidate driver = mutator-gene row with
earliest first-reaching ≥0.50 (ties: highest max frequency), reported
with position/allele/annotation, first ≥0.50 generation, max
frequency, frequency at 60,000, generations ≥0.50, and a decimated
frequency series; compensation candidates = other mutator-gene rows
first reaching ≥0.25 after the driver’s first ≥0.50 generation;
per-population count of rows ever ≥0.50. **Descriptive only** — no
significance claim registered for H8. Note (bridge finding,
pre-freeze): Good et al.’s indel allele encoding differs from
clone-diff (.gd) representation, so H8 tracks gene-level rows by
position, not exact clone allele identity; header names are
space-padded in the source files and stripped by the script.
H8 refines H7’s 2-clone classifications to population frequencies
and extends to 60,000 generations; it does not alter H4–H7.

## H9 amendment (frozen, 2026-12-16): population-level convergence

Script `eoir-data/scripts/ltee_population_convergence.py` SHA-256
`a57d09dca52a942836fa68bf05b15b2ac81db2d6c061078f3876a365478f41ae`
(commit `c9aac60`), frozen before the run; workflow checks out both
pinned data repos by SHA, installs numpy, records script/code/data
hashes, and gates on a synthetic self-test. Data:
`benjaminhgood/LTEE-metagenomic@6eec1338…` annotated timecourses for
all 12 populations (p1–p6 = Ara+1..6, m1–m6 = Ara−1..6); CDS gene
lengths from `barricklab/LTEE-Ecoli@2307710381…` `reference/REL606.csv`
(as H3). Frozen analysis: only CDS-mapped gene names enter either set
(pseudo-categories intergenic/repeat/tRNA excluded); only population
timepoints with generation ≤60,000 are scanned (the files’
1,000,000+ clone-encoded columns excluded). PRIMARY set per
population = CDS genes with any allele row at frequency AC/DP ≥0.50
at some generation ≤60,000; statistic \(S=\sum_g \binom{k_g}{2}\) as
in H3; null = 10,000 length-weighted samples without replacement
preserving per-population set sizes (Efraimidis–Spirakis, seed
20261216), empirical p = P(null ≥ obs), pass if obs > null p95.
SECONDARY (no verdict): same statistic on any-row distinct-gene
sets (2,000 permutations). Per-population counts and top-shared
genes reported. Limit stated in advance: ≥0.50 sets include
hitchhiking alleles, so H9 is a population-level descriptive
refinement of H3, not an independent selection test. H9 does not
alter H1–H8.

## H10 amendment (frozen, 2026-12-15): antimutator compensation candidates (T2)

Script `eoir-data/scripts/ltee_antimutator_candidates.py` SHA-256
`ec97185afeccf4466a9f9971f37539f962d2cd2737b0a63b3bb4d3c1ffec7958`
(commit `0ee748f`), frozen before the run; workflow checks out the
pinned genomes repo by SHA, installs numpy, records script/code/
genomes/reference hashes, and gates on a synthetic self-test. Data:
`barricklab/LTEE-Ecoli@2307710381…` clone archive (as H3/H4/H6/H7);
common timepoints only. Background registered in H6–H8: Ara+3,
Ara−2, Ara−4 keep fixed driver alleles while accumulation slopes
decline after the E2 peak. Frozen analysis: baseline window =
generations ≤20,000; post-peak window = generations ≥30,000
(common timepoints); per-population acquired set = post-peak gene
hits (CDS overlap) minus baseline gene hits minus the H4 mutator
gene set {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ} (second-site
only). PRIMARY statistic \(S_{acq}=\sum_g\binom{k_g}{2}\) over the
three primary populations; null = 10,000 length-weighted samples
without replacement from the CDS-name universe excluding the
mutator set, preserving per-population acquired counts (seed
20261217); “excess recurrent acquisition” supported iff obs > null
p95, empirical p reported either way. SECONDARY (no verdict): same
statistic on late-all sets (2,000 permutations). Ara+6/Ara−1/Ara−3
reported descriptively (counts only). **Candidate generation
only** — no confirmatory claim about any locus is registered; a
positive H10 prioritises loci for separately registered tests.
H10 does not alter H1–H9.
