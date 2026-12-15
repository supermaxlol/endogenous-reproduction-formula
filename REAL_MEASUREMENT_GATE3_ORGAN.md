# Gate 3: Brake Bridge and Family 3 Organ Subfamilies

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: Brake bridge run on the pinned Granados Hog1 dataset, now
downloaded and checksum-verified; Skin, Spotlight, Watcher and
Memory subfamilies run as registered in
REAL_MEASUREMENT_BETTER_DATA_PREREGISTRATION.md Family 3, each its
own sub-family, Holm correction inside it at family alpha 0.01,
controls reported with the primary. No Brake prediction is run:
the preregistration states that until the Brake bridge passes no
Brake prediction is registered or run, so a passed bridge enables
registering one; it does not retroactively register it. Code:
`gate3_analysis.py`; full output `results.json`; hashes
`SHA256SUMS.txt`. Nothing here rescues the withdrawn
memory-benefit or reflexive-feedback claims, or the falsified
dwell-by-memory market result.

## Headline verdicts

| Sub-family | Primary | Control | Verdict at Holm 0.01 |
|---|---|---|---|
| Brake (bridge only) | Hog1 peak gain 0.776 under 0.4 M NaCl, adaptation half-time 12.9 min after peak | Rich-to-rich gain 0.011; non-cognate gains 0.005–0.008 | Bridge PASS on all seven checks; prediction not run, not yet registered |
| Skin | Porin/channel slope ratios ompF 0.51, ompC 0.42, kch 0.33 | tolC efflux deletion ratio 0.84, CI [0.76, 0.97] | Porin effects pass; negative control imperfect — departure is real but far smaller than porin effects, so the influx reading is not voided under the registered falsification rule, and is labelled PARTIAL on control exactness |
| Spotlight | Median pairwise allocation L1 distance 0.299 | Shuffled protein-label null median 1.742 | Reallocation passes; translation-block glucose–acetate contrast does NOT pass Holm 0.01 (adjusted p = 0.020) |
| Watcher | Persistence AUC ratios: ΔrecFO 2.84, ΔrecO 1.73, ΔrecB 0.51 | Pre-UV pooled rate 0.011 foci/cell | ΔrecFO, ΔrecO, ΔrecB pass; ΔrecF (0.93) and ΔrecJ (1.02) do not |
| Memory | Re-induction T50 rises with glucose gap: Spearman rho 0.89, slope 0.040 h per gap-hour | Never-primed 26 h controls median T50 1.31 h | Gap-decay passes Holm 0.01; short-gap vs never-primed contrast does not (adjusted p = 0.019) |

## Brake — download route, then bridge

### How the files were obtained

The earlier round recorded Edinburgh DataShare bitstream requests
closing without response. That behaviour reproduced: most requests
to datashare.ed.ac.uk return an empty reply (curl error 52), but
roughly one in five succeeds, so spaced retries with resume
(`curl -C -`) complete the transfer. Routes tried, in order:

- Landing page and legacy bitstream URLs
  (`/items/82d65e34-…`, `/bitstream/10283/2901/11/README.txt`,
  `/bitstream/handle/10283/2901/README.txt?sequence=11`): empty
  reply on first attempts; the README then downloaded on retry 7
  (9,932 bytes, MD5 7df191cac9058db82ccee93c7713ccc7, matching the
  server record).
- DSpace REST API: `/server/api/core/items/{uuid}` (succeeded on
  retry 11), `/bundles`, then
  `/server/api/core/bundles/29a5d553-9aa0-4898-9b2c-d5a010c52628/bitstreams`,
  which lists all eight ORIGINAL-bundle files with sizes, MD5
  checksums and content URLs. `/items/{uuid}/bitstreams` is not a
  route on this DSpace version (404 when it answered).
- OAI-PMH: `/server/oai/request?verb=Identify` and
  `verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:datashare.ed.ac.uk:10283/2901`
  both answered on retry, confirming handle 10283/2901, creators,
  and description. DataCite API for DOI 10.7488/ds/2214 confirms
  the same handle. Wayback CDX has the landing page archived but
  no bitstream files; find.data.gov.scot lists the nine files but
  exposes no direct resource URLs in its page payload;
  data.gov.uk CKAN search returns nothing for this dataset.
- Files downloaded via
  `/server/api/core/bitstreams/{uuid}/content` with resume:
  `figS7_rich_to_rich_expts.json` (7,280,122 bytes),
  `fig2_stress_type_expts.json` (27,014,075 bytes),
  `fig3_stress_level_expts.json` (51,227,456 bytes). All three MD5s
  match the server-published checksums exactly
  (2b7bca07…, a435c108…, 5fdd8df3…). Licence from the item record:
  Creative Commons Attribution 4.0 International.
- Dryad chemotaxis alternate (Moore et al.,
  doi:10.5061/dryad.nvx0k6dzz): metadata and file list read via the
  Dryad API (164 files, version 338395, 250,861,092 bytes, CC0 as
  previously recorded), but every file route refused: API file and
  dataset download return HTTP 401 (bearer token required),
  `/stash/downloads/file_download/{id}` and
  `/downloads/file_stream/{id}` return HTTP 403. Not needed: the
  pinned primary route succeeded, so no substitute dataset is used
  for the bridge.

### Bridge numbers (Hog1, nucLoc, switch at t = 0, 2.5-min frames)

Population median trace, baseline = median over −60 to 0 min,
peak = maximum median over 0–30 min, bootstrap over cells:

| Condition | Cells | Baseline | Peak (time) | Peak gain [95% CI] | Late 90–120 min | Adaptation half-time |
|---|---|---|---|---|---|---|
| 0.4 M NaCl (cognate) | 210 | 1.380 | 2.157 (7.5 min) | 0.776 [0.73, 0.82] | 1.414 | 12.9 min after peak |
| Low glucose (non-cognate) | 190 | 1.447 | 1.452 | 0.005 [−0.001, 0.017] | 1.451 | — |
| 0.5 mM H₂O₂ (non-cognate) | 202 | 1.405 | 1.413 | 0.008 [0.004, 0.021] | 1.407 | — |
| Rich-to-rich control | 133 | 1.355 | 1.366 | 0.011 [0.001, 0.021] | 1.359 | — |

- Gain: cognate peak gain 0.776 nucLoc units, about 70 times the
  rich-to-rich deviation (0.011) and about 100 times the
  non-cognate gains. Per-cell gain (own baseline, 3-point smoothed
  peak): median 0.757, IQR [0.616, 0.897], positive in 210/210
  cells. Rich-to-rich post-switch median-trace slope is
  +0.0010 per 10 min: flat, as the no-step control requires.
- Adaptation: median trace falls halfway from peak to baseline
  12.9 min after the peak (≈20.4 min after the switch); late
  excess over baseline is 0.033, i.e. 4.3% of peak gain —
  near-complete adaptation within the 120-min window.
- Dose response (fig3, Hog1 NaCl levels): peak gains 0.138
  (0.1 M, 183 cells), 0.545 (0.2 M, 196), 0.677 (0.3 M, 184),
  0.776 (0.4 M, 210); Spearman rho = 1.0 across the four levels
  (exact permutation p = 0.083 at n = 4, reported for honesty,
  not as a significance claim; the 0.4 M point is the fig2
  experiment reused, not an independent replicate).
  Adaptation half-time lengthens with dose: 1.6, 3.4, 6.1,
  12.9 min. The 0.1 M series ends at 62.5 min, so no 90–120 min
  late value exists for it.
- Specificity matrix (all 10 transcription factors, peak gains,
  full table in `results.json`): rich-to-rich gains lie between
  −0.015 and +0.034 for every factor, while cognate responses are
  large (Hog1–NaCl 0.776, Yap1–oxidative 1.145, Mig1–glucose
  response appears as exclusion rather than a positive peak).
  The control file is flat across the whole panel, not just Hog1.

Bridge checks (thresholds stated here because the preregistration
named the quantities — peak gain, adaptation half-time,
rich-to-rich flatness — without numeric cut-offs; the margins are
large enough that no plausible cut-off changes the verdict):
cognate CI excludes zero; rich-to-rich and both non-cognate gains
below 20% of cognate (actual: 1.4%, 0.7%, 1.0%); half-time finite
and within 60 min (12.9); late excess below 25% of gain (4.3%);
dose-response rho positive (1.0). **Bridge PASS.**

Label: **Brake gain, delay/adaptation and control flatness are now
directly measured in hand**, in nucLoc units and minutes, with
dose response. The next step is registering a Brake prediction
before running it; none is run or claimed here.

## Skin — influx slope ratios with efflux negative control

Per-cell initial influx slopes (OLS, 0–600 s, normalised
fluorescence per second; cell blocks reconstructed from contiguous
trace rows, 498 cells with ≥20 points in window), median slope
ratio to WT, bootstrap CI resampling cells (replicate-stratified;
tolC exists only in replicate E76_23 and is compared with WT in
that replicate), Mann–Whitney p, Holm across the four comparisons:

| Strain | n | Slope ratio [95% CI] | Holm p | Simpler competitor: late-level ratio |
|---|---|---|---|---|
| ompF | 123 | 0.51 [0.45, 0.56] | 3.1e−23 | 0.48 |
| ompC | 118 | 0.42 [0.32, 0.56] | 8.3e−19 | 0.39 |
| kch | 77 | 0.33 [0.28, 0.36] | 8.0e−20 | 0.34 |
| tolC (efflux, control) | 68 | 0.84 [0.76, 0.97] | 0.0025 | 0.97 |

All four pass Holm 0.01, including the control — which is the
honest complication. The tolC slope ratio is 0.84, not 1.00: a
16% departure, statistically real in this replicate pairing,
while its late-level ratio is 0.97. Under the registered
falsification rule ("control ratio departing from one at the size
of the porin effects voids the influx reading") the reading is
not voided: porin departures are 49% (ompF) and 58% (ompC),
three to four times the control departure, and the simpler
late-level competitor agrees in ordering and size. But the
control does not meet a strict 0.80–1.25 equivalence band on the
slope estimand (CI lower bound 0.76), and replicate heterogeneity
is large (ompC ratio 0.68 in E76_22 vs 0.19 in E76_23; WT
E76_22 has only 21 cells). Label: **Skin influx separation
PROVED at the registered alpha; control exactness PARTIAL.**
Absolute flux in molecules/cell/s still needs fluorescence
calibration the source does not supply.

## Spotlight — reallocation distance and translation block

Condition-mean allocation weights (2,347 proteins, 11 carbon
sources, mg/g; mirror provenance limit from the bridge round
unchanged; no replicate reliability claimed):

- Pairwise L1 reallocation distance: median 0.299, range
  0.113–0.551, maximum Acetate|Glucose. Shuffled protein-label
  control (labels permuted within each condition, 999 draws):
  null median L1 = 1.742, 95% interval [1.736, 1.747]. Observed
  reallocation is far below the label-destroyed null (p = 0.001,
  Holm 0.003, passes) and far above zero: protein identity is
  preserved across conditions while about 15% of proteome mass
  (L1/2) typically changes hands. Sensitivity excluding the three
  conditions with 298 not-detected zeros (Mannose, Xylose,
  Fructose): median L1 0.293, unchanged. Simpler competitor:
  median L1 distance from a condition to the mean allocation
  vector is 0.228, so condition-to-condition reallocation (0.299)
  exceeds deviation from the common mean allocation, as it must
  if conditions move in different directions rather than one
  condition being an outlier.
- Translation/ribosomal block: 165 mg/g on acetate rising to
  259 mg/g on glucose, a 94 mg/g rich-minus-poor difference,
  which is also the full range across conditions. Against
  shuffled COG-group labels the raw p-values are 0.009
  (glucose−acetate) and 0.015 (range); Holm-adjusted both are
  0.020, so **neither passes the registered family alpha 0.01**.
  The effect size is large and in the expected direction; the
  registered test, on condition means from a mirror table with
  no replicates, does not clear the bar, and that failure stands
  as reported. Numeric growth rates are not in the mirror file,
  so glucose-vs-acetate is a rich-vs-poor contrast and no rate
  is invented; a growth-rate regression needs the publisher
  workbook or PRIDE PXD000498.

## Watcher — onset slice and persistence area

Aggregated 10-min slices (slow-growth supplementary table);
AUC 0–170 min by trapezoid, SE from slice SEs assuming
independent slices (approximation, stated); onset = first slice
with mean ≥ max(3× pre-UV, 0.05) and Poisson rate vs pre-UV
p < 0.01. Holm across the five genotype-vs-WT AUC tests:

| Strain | Pre-UV mean | Onset slice | Peak (time) | AUC ratio to WT | Holm p | Peak ratio (simpler) |
|---|---|---|---|---|---|---|
| WT | 0.019 | 20 min | 0.203 (130) | 1.00 | — | 1.00 |
| ΔrecB | 0.000 | 30 min | 0.096 (80) | 0.51 | 2.5e−9 | 0.48 |
| ΔrecJ | 0.009 | 20 min | 0.188 (170) | 1.02 | 0.84 | 0.93 |
| ΔrecF | 0.000 | 10 min | 0.214 (100) | 0.93 | 0.84 | 1.05 |
| ΔrecO | 0.000 | 0 min | 0.362 (120) | 1.73 | 3.4e−11 | 1.78 |
| ΔrecFO | 0.036 | 0 min | 0.504 (70) | 2.84 | 3.2e−55 | 2.48 |

Pre-damage control: pooled 9 foci in 800 cells across strains,
rate 0.011 foci/cell, Poisson 95% CI [0.005, 0.021] — the
monitor sits near zero before damage, as required. Persistence
separates genotypes in both directions (ΔrecB clears faster /
forms fewer foci, AUC half of WT; ΔrecO and especially ΔrecFO
persist), while ΔrecF and ΔrecJ are indistinguishable from WT
on AUC and their null results stand. Onset is bounded by the
10-min sampling: WT onset slice 20 min, repair-defective
ΔrecO/ΔrecFO already elevated at the 0-min slice. No fine
per-cell latency is claimed; that needs the pinned per-cell
archive.

## Memory — re-induction lag against glucose gap

All channels parsed from the 3-min frames (not the bridge round's
12-channel cap); induced fraction = share of cells present with
lac GFP amplitude above threshold (primary 5,000 units; baseline
≈900, plateau 25,000–47,000; sensitivities at 3,000 and 10,000 in
`results.json`). T25/T50/T75 are sustained-crossing times of the
induced-fraction curve — lag-distribution quantiles of the
population present; the unit of inference is the
experiment-phase, not the cell, because cells divide and exit
lanes. Primary set: first re-induction per switch experiment
(9 experiments; the second 24 h experiment, 20180313, is
truncated at 10 h in the archive and its re-induction phase is
absent — excluded with reason, not imputed).

| Glucose gap | n expts | Re-induction T50 (h) | Median |
|---|---|---|---|
| 6 h | 1 | 0.47 | 0.47 |
| 8 h | 2 | 0.48, 0.65 | 0.56 |
| 12 h | 3 | 0.73, 0.75, 0.79 | 0.75 |
| 16 h | 1 | 0.74 | 0.74 |
| 20 h | 1 | 1.20 | 1.20 |
| 24 h | 1 | 1.14 | 1.14 |
| Never-primed 26 h control | 4 | 0.76, 1.26, 1.35, 1.89 | 1.31 |
| First induction (sensitivity) | 10 | 1.18–1.62 | ≈1.30 |

- Priming advantage decays with gap, as registered: Spearman
  rho(T50, gap) = 0.89 (p = 0.0012), linear slope +0.040 h of
  lag per additional gap-hour (permutation p = 0.0008); both
  pass Holm 0.01 (adjusted 0.0023 and 0.0018). By 20–24 h the
  re-induction T50 (1.14–1.20 h) has returned close to the
  never-primed level (median 1.31 h; first-induction sensitivity
  median ≈1.30 h), i.e. dwell is largely exhausted within a day
  in this system.
- Short-gap (≤12 h, median T50 0.69 h) vs never-primed controls:
  Mann–Whitney raw p = 0.019, Holm-adjusted 0.019 — **does not
  pass 0.01**, driven by one fast never-primed control
  (20180615, T50 0.76 h, only 10 channels / 74 cells per frame)
  and the small control n = 4. Reported failed at the
  registered alpha; the gap-decay primary is what passes.
- Threshold sensitivity: T50 ordering by gap is preserved at
  3,000 and 10,000 units (full phase table in `results.json`);
  second re-inductions in the 6 h and 8 h experiments repeat the
  fast lag (0.43 h, 0.51 h), consistent within experiment.
- This is a measurement of dwell in this system only. It does
  not rescue the withdrawn integrated memory-benefit claim or
  the falsified dwell-by-memory market result, whatever it
  shows — per the preregistration, verbatim in effect.

## What Gate 3 changes, and what it does not

- Brake moves from "pinned, download blocked" to measured:
  gain 0.776 nucLoc units at 0.4 M NaCl with monotone dose
  response, adaptation half-time 12.9 min, late excess 4.3% of
  gain, rich-to-rich and non-cognate controls flat at ~1% of
  cognate gain. All five organ quantities now have a downloaded,
  hashed, directly measuring dataset with bridge numbers.
- Family 3 primaries at Holm 0.01: Skin porin separation passes
  (control exactness PARTIAL); Spotlight reallocation passes,
  translation contrast fails; Watcher persistence passes for
  ΔrecB/ΔrecO/ΔrecFO, null for ΔrecF/ΔrecJ; Memory gap-decay
  passes, short-gap-vs-control fails. Failed secondaries are
  reported failed and rescue nothing.
- Still open, unchanged: a registered Brake prediction (now
  registrable); Spotlight replicate reliability and growth-rate
  regression from the publisher workbook / PRIDE PXD000498;
  Watcher sub-10-min per-cell latency from the pinned archive;
  absolute Skin flux calibration; any joint five-organ
  measurement in one system. Programme-level term unchanged: if
  forced-mapping predictions fail at the hand-mapped rate across
  domains, the architecture claim is withdrawn to "sufficient
  design pattern".
