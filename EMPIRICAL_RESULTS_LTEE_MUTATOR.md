# Empirical Results — Study 107 H4: LTEE mutator dynamics

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` H4 amendment (frozen;
script SHA-256 `5a4848f5…3bb` @ `eoir-data aaf6080` after a
label-only fix, Amendment in registration; genomes pinned
`2307710381…`). Runs: 49664273711 (rates complete; concordance
flag misread due to a name-space bug) and rerun 49664468376
(success; rates verified identical, concordance corrected).
Descriptive study as registered — no significance claim beyond
the counts/ratios below.

## Concordance (validation of the frozen gene set)

Mutator gene set {mutS, mutL, mutH, mutY, mutM, uvrD, dnaQ}:
**6/6** populations flagged Mutator.Ever=Yes in the pinned 2013
fitness file (Ara+3, Ara+6, Ara−1, Ara−2, Ara−3, Ara−4) have
clones with mutator-gene hits; **1/6** flagged No does
(Ara+1: a late dnaQ hit at generation 40,000 with no rate
increase, ratio 0.73 — likely passenger/non-causative allele
in the sampled clones, reported as-is).

## Accumulation rates (mutations per clone-generation)

Pooled over the six mutator populations, clones before first
detected hit vs at/after: **0.00476 → 0.02728, ratio 5.73**
(127 pre clones, 66 post clones). Per population (first detected
hit generation; post/pre ratio):

| Population | First hit | Genes hit (union) | Ratio |
|---|---:|---|---:|
| Ara+3 | 5,000 | dnaQ, mutH, mutM, mutS, uvrD | 6.32 |
| Ara+6 | 20,000 | dnaQ, mutL, mutM, mutS, mutY, uvrD | 1.15* |
| Ara−1 | 30,000 | mutH, mutM, mutY | 7.55 |
| Ara−2 | 5,000 | mutL, uvrD | 7.29 |
| Ara−3 | 36,000 | mutL, mutS, mutY | 3.50 |
| Ara−4 | 10,000 | mutL, mutM, uvrD | 8.35 |

*Ara+6’s pre-hit rate is already mutator-level (0.0486), so its
detected first hit at 20,000 lags the true onset — sparse clone
sampling (2 clones/timepoint) and unsampled lineages delay
detection; its ratio is diluted by construction, not evidence
against onset. Non-mutator controls (median-split ratios):
0.40–0.73 — accumulation decelerates late in non-mutators.
Latest-window (≥40,000) rates remain mutator-elevated
(0.012–0.051 across mutator pops vs ~0.0026 in Ara+1):
no strong compensation decline is visible by 50,000 generations
at this sampling resolution.

## Interpretation (bounded)

Mutator onset, dated by repair-gene hits in sampled clones,
coincides with a 3.5–8.4× jump in mutation accumulation rate in
five of six mutator populations (Ara+6 detection-lagged) — the
hitchhiking pattern the formula’s Watcher-failure mode predicts:
a defective watcher spreads while linked to beneficial mutations,
raising supply thereafter. Clone sampling is too sparse to date
onsets precisely or to track reversion/compensation lineages;
those remain H4-future work requiring population-sequencing
trajectories (Good et al. allele-frequency data), not clone diffs.

Files: `eoir-data/evidence/ltee_mutator_results.json` (+ hashes);
script `scripts/ltee_mutator_dynamics.py`; registration above.
