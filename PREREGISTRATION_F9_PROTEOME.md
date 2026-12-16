# Preregistration — F9 proteome source-switch replication (Study 103 A-P1 estimand)

Date: 2026-12-15 (frozen before the run). Addresses failure F9
(`DIAGNOSTIC_ALL_FAILURES.md` §F9; batch-12 design S-F9): Study 103's
source-switch improvement was +0.034 [0.027, 0.042], real but below
its registered 0.05 floor. This replication runs the same estimand
on an **independent substrate** with the floor set at the observed
Study-103 effect as the minimum interesting size. No re-registration
on Study-103 data.

Script: `eoir-data/scripts/proteome_f9.py` SHA-256
`8fb3d1bb4ddf00bba699c480c16f9282f00116431490b6c2976f8712cd95d20f`
(commit `b65bcb8`); workflow `eoir-proteome-f9.yml` downloads the
EuropePMC supplementary archive in-run, extracts the tables xlsx,
asserts its SHA-256 pin, records the script hash, and gates on a
synthetic self-test (parser + dedupe/complete-positive filters +
planted class-signal recovery; passed locally before freezing).

## Substrate and bridge (validated outcome-blind, 2026-12-15)

Schmidt et al., *Nature Biotechnology* 34:104–110 (2016), PMC4888949,
raw deposit PRIDE PXD000498 (BW25113, 22 conditions). File:
`NIHMS65833-supplement-Supplementary_tables.xlsx`, 17,128,596 bytes,
SHA-256 `3280a13ff67a73f25440cff6ee73fb99b5ce3ef57854213dbbf6272be241912f`
(from the EuropePMC supplementaryFiles zip, 24,061,832 bytes; zip
hash recorded in-run, xlsx hash asserted — zip container bytes are
regeneration-dependent). Table S6 ('Final table'): 2,359 protein
rows (matches the paper) × 22 conditions copies/cell. Bridge counts
only — no correlation or estimand quantity was computed: dataset
origin 2,058 (dataset 2) / 301 (dataset 1); one duplicate UniProt
(P63284/clpB, both complete); non-positive entries are exactly 0
(not-quantified encoding; dataset-1 rows are 0 throughout
Glycerol+AA/Xylose/Mannose/Fructose); complete-positive across all
22 conditions: 2,058 pre-dedupe (expected analysis n = 2,057, all
dataset 2 by construction). Licence: manuscript terms, no open
licence verified (as recorded in Study 103); the file is downloaded
in-run and not redistributed in either repository.

## Estimand mapping (Study 103 A-P1 → proteome), frozen

| Study 103 element | F9 analogue |
|---|---|
| Gene (3,789) | Protein (UniProt row) |
| Fitness across conditions | log₁₀(copies/cell) |
| Source unit (carbon 27 + nitrogen 16) | Carbon-source condition (11, below) |
| Competitor: gene median over training columns | Protein median log₁₀ copies over 21 training conditions |
| Selective model: competitor + mean same-class selective impairment | Protein mean log₁₀ copies over the 10 other carbon conditions (algebraically identical: median + mean(x − median) = class mean) |
| delta per unit: Pearson r improvement across genes | Same, across 2,057 proteins |
| Family: equal-weighted mean over units; bootstrap by unit | Same (11 units; 10,000 resamples, seed 20261229) |
| Control: shuffled condition labels, class sizes preserved | 2,000 permutations (seed 20261230): pseudo-selective pool = random 10 of 21 training conditions per held-out unit |

Primary carbon class (by condition design/labels only): Glucose,
Acetate, Fumarate, Glucosamine, Glycerol, Pyruvate, Xylose,
Mannose, Galactose, Succinate, Fructose. The other 11 conditions
(LB rich medium, Glycerol+AA supplemented, 4 glucose-chemostat
growth rates, 2 stationary-phase, 3 glucose stress conditions)
enter only the competitor training pool and permutation draws —
they are not primary units and get no verdict. No nitrogen-source
class exists in this substrate; the replication covers the
carbon-source half of A-P1 (Study 103 carbon-only delta was
+0.037 descriptively, close to the pooled +0.034 used as floor).

Declared reconstructions: log₁₀ scale (copies/cell are positive
ratio-scale spanning orders of magnitude; Pearson on the raw scale
would be dominated by ultra-abundant proteins); complete-positive
analysis set (mirrors Study 103's "all genes contributed to every
unit" property); per-unit random-pool permutation control in place
of Study 103's pooled label shuffle (same pool size, same null
logic, stated here rather than inherited silently).

## Registered terms

Single primary contrast, one-sided α = 0.01. **Support** requires
family delta ≥ **0.034** (the observed Study-103 effect, per the
batch-12 S-F9 design) **and** permutation p ≤ 0.01. Otherwise the
replication is recorded as FAIL at the registered size, with the
estimate, unit-bootstrap 95% CI, per-unit deltas, and permutation
distribution reported regardless. No secondary quantity promotes
the verdict.

Scope unchanged from Study 103: allocation-geometry bridge
(selective impairment generalising across carbon sources). No
claim about Spotlight benefit, organ architecture, or
consciousness beyond this geometry.

Deliverable: `EMPIRICAL_RESULTS_F9.md` + evidence
(`eoir-data/evidence/proteome_f9_results.json`, xlsx/script hashes,
self-test) from the one-shot run.
