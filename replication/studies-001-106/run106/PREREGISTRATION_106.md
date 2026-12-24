# Preregistration 106: Organ Bridges (Spotlight, Memory, Brake), EOIR Gate Status, Payment Gate Summary

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Written and hashed before any Study 106 outcome was computed.
Bridge quantities already published in Study 103
(`EMPIRICAL_RESULTS_103.md`) and in the better-data organ-assay
report (`real-measurement/better-data/organ-assays/REPORT.md`)
were known when this registration was written, as were the
payment-contingency holdout result (summarised only, section 5)
and the EOIR gate plan (`contestability/gate1/GATE1_PLAN.md`).
No Study 106 estimand below had been computed in any split.
Structural inspection only was done before registration: file
sizes and hashes, sheet and column names, JSON key structure,
sample counts, time grids, and experiment schedules. No
reallocation distance, no lag, and no gain, delay, or
adaptation quantity for Study 106 was computed before hashing.

This is a measurement-bridge study. It tests whether three
organ quantities are directly measurable, with controls, in
downloaded public data. It is not a test of any prediction
about fitness, growth, or economic outcomes, and no result
here rescues any withdrawn claim. In particular, the Memory
leg (section 3) must not be framed, whatever it shows, as
rescuing the withdrawn memory-benefit claim or the falsified
dwell-by-memory prediction; those stand as recorded. A bridge
that measures priming dwell cleanly is a measurement result
only.

## 1. Data pinned at registration

Spotlight (Mori et al. 2021, absolute *E. coli* proteome,
protein mass fractions; CC BY 4.0 as recorded in Study 103):

- `run103/data/mori2021_EV8_massfractions.xlsx`, 1,094,736
  bytes, SHA-256
  `15795fc3405735fdfb607d2344d14ca84ac0c3320c89fea0336731874b94b854`:
  4,342 protein rows by 30 sample columns (`Lib-01` to
  `Lib-30`).
- `run103/data/mori2021_EV9_massfractions.xlsx`, 1,284,400
  bytes, SHA-256
  `50efbf4a3c7f9c1bb4cb6525053d5f599bd13f1b25b296819315ca5d7d244e74`:
  4,342 protein rows by 36 sample columns (codes `A1-1` to
  `H5`).
- Sample-description datasets EV2 and EV3 are not in hand, so
  biological condition labels for individual sample codes are
  not available to this study. Condition classes below are
  therefore defined only at the level the pinned files
  support: distinct sample columns, grouped by source file
  (EV8, EV9). No condition name will be attached to a sample
  code by guesswork. This is a stated limitation of the
  Spotlight leg, recorded before outcomes.

Memory (Julou et al. 2020, single-cell lac induction):

- `run103/data/julou2020_assays.xlsx`, 51,686 bytes, SHA-256
  `e8d0172e9b7f8d3be695f73b6d27bfdb5b41357416cca6fbdd0c08b6fc72ab14`:
  36 experiments with media step schedules. Glucose-gap
  (primed) experiments at gaps of 6, 8, 12, 16, 20, and 24 h
  and 26 h glucose-only never-primed controls are identified
  from the `summary` and `steps` fields.
- `run103/data/julou2020_GL_Preproc.tar.gz`, 111,442,020
  bytes, SHA-256
  `4b63dfee10ad9839060186671f888178e10d3962a80481c752175fa37d23ccd6`:
  per-lane frame tables; per cell and frame, fluorescence
  background and amplitude in two channels (channel 2 is the
  lac GFP reporter), cell length, genealogy headers. Frame
  interval 3 min where stated.

Brake (Granados et al. 2018, yeast transcription-factor
nuclear localisation, Edinburgh DataShare item
82d65e34-a1a2-4a8d-9bc7-b72d14b80111):

- `organ-assays/gate3/data/fig2_stress_type_expts.json`,
  27,014,075 bytes, matching the publisher-stated size in
  `bundle_bitstreams.json`, SHA-256
  `5d9f9fa10395b6e90729ecfdfcf75d9dbf86172a71871c59c6263c37d2badcd5`.
  Structure:
  strain by stress type (`oxid`, `gluc`, `nacl`) by channel;
  Hog1 under osmotic stress (`hog1`/`nacl`, rich medium to
  0.4 M NaCl) is the Brake step condition.
- `organ-assays/gate3/data/figS7_rich_to_rich_expts.json`,
  7,280,122 bytes, matching the publisher-stated size,
  SHA-256
  `386683f43d0f93b6deb4f2765ef98ad3b230e9ad96a450703da6187824e362a3`:
  the
  rich-to-rich no-step control, Hog1 arm used here.
- `organ-assays/gate3/data/fig3_stress_level_expts.json`:
  publisher-stated size 51,227,456 bytes; the file in hand at
  registration is incomplete (still downloading / truncated,
  does not parse as JSON). It is used only if, before the
  analysis script runs, it reaches exactly the publisher
  size and parses; then it contributes a secondary
  stress-level (dose) description for Hog1 under NaCl. If it
  does not complete, it is excluded and the exclusion is
  reported. No partial-file quantity is computed.
- Variable note, recorded before outcomes: the downloaded
  fig2 and figS7 files contain `nucLoc` (max5/median), not
  `nucLocNorm`. The normalised variable exists only in the
  replicates file, which is not in hand. The Brake estimands
  below are therefore defined on `nucLoc` and on a derived
  per-cell baseline normalisation of `nucLoc`, named as
  derived. Nothing will be reported as `nucLocNorm` that is
  not `nucLocNorm`.

EOIR contestability gate and payment contingency: sections 4
and 5. No new outcome is registered for either in Study 106.

## 2. Spotlight: allocation reallocation against shuffled protein labels

Quantity: protein mass-fraction vector per sample column,
dimensionless, summing to one per column (verified in Study
103; re-verified in the analysis script, columns failing a
sum of 1 within 0.01 are excluded and counted).

Holdout split, fixed before outcomes: the 66 sample columns
are split 50/50 into training and held-out sets, stratified
by source file (15 of 30 EV8 columns, 18 of 36 EV9 columns
held out), by a fixed hash of the sample code with seed
20261215. The primary test uses held-out columns only.
Training columns are used only for the descriptive
between-file and within-file distances reported beside the
primary, never to select the estimand.

Primary estimand: median pairwise L1 reallocation distance
between held-out sample columns,
L1(p, q) = sum over proteins of |p_i - q_i|, range 0 to 2;
half of L1 is the fraction of proteome mass that changes
protein between the two conditions. Registered direction:
observed median L1 is *smaller* than under shuffled protein
labels, because allocation is protein-specific: the same
proteins carry the mass across conditions, and reallocation
between conditions is a targeted movement of a structured
weight vector, not a random reshuffling of the budget across
proteins. A median L1 near the shuffled value would mean the
mass-fraction vectors carry no protein identity across
conditions and the Spotlight bridge fails as registered.

Null / negative control: for each held-out pair, protein
labels of the second vector are permuted uniformly at random
(999 permutations of the pair set, same seed sequence), the
median pairwise L1 recomputed each time. One-sided
permutation p-value in the registered direction: proportion
of shuffled medians less than or equal to the observed
median, with the usual +1 correction. The shuffled median
and its interval are reported beside the observed value.

Secondary, descriptive only (no claim, no p-value in the
family): median L1 within EV8, within EV9, and between EV8
and EV9 held-out columns (file is a batch-confounded proxy
for condition class, since EV2/EV3 labels are not in hand,
and is reported as such); concentration of allocation (mass
share of the top 10 and top 100 proteins per held-out
column); number of proteins with non-zero mass per column.

Failure terms: the Spotlight bridge fails if the Holm-adjusted
permutation p-value exceeds family alpha 0.01, or if the
observed median L1 is not below the shuffled median, or if
more than 10 percent of held-out columns fail the sum-to-one
check. Passing establishes only that allocation weights are
directly measurable, protein-specific, and move by the
reported amount between conditions. It establishes nothing
about whether reallocation is optimal, adaptive, or
fitness-improving.

## 3. Memory: per-cell induction lag against glucose dwell gap

Registered design. Primed arm: second (or later) lactose
episode in glucose-gap experiments (gaps 6, 8, 12, 16, 20,
24 h), lag measured from the glucose-to-lactose switch.
Never-primed arm: the single lactose episode in 26 h
glucose-only control experiments, and, as a within-design
reference, the first lactose episode of the gap experiments.
Registered direction, if the quantity is derivable: median
lag decreases with shorter glucose dwell gap (priming decays
with time since last exposure), and primed lags at short gaps
are shorter than never-primed lags. Primary estimand, if
derivable: Spearman correlation between dwell gap (hours,
never-primed coded as the 26 h control) and per-experiment
median lag, one-sided in the registered direction, with
experiments as the unit of inference (cells within an
experiment are not independent replicates). Negative control:
dwell-gap labels permuted across experiments (999
permutations); an equal correlation under shuffled labels
falsifies the reading.

Derivation rule, fixed before outcomes: lag per cell follows
the article definition, delay after the switch until the
cell increases its LacZ-GFP by 200 molecules. This requires
(a) a fluorescence-to-molecules calibration for
`fluo_ampl_ch_2` (counts per molecule) applicable to the
deposited amplitude variable, and (b) a per-cell time series
that follows a cell present at the switch through division,
since a single tracked segment typically ends at division
before induction completes.

Blocker clause, registered in advance: if either (a) or (b)
cannot be obtained from the pinned tar and assays table
without inventing a calibration constant or an arbitrary
fluorescence threshold, the Memory primary is *not run*. No
proxy threshold (fold-change, arbitrary amplitude units, or
hourly-median crossing) will be substituted and reported as
the 200-molecule lag. In that case the study reports the
blocker exactly: what is missing, what would close it, and
the design above as the registered analysis for when it
closes. A not-run Memory leg is not a pass, is not counted
in the Holm family (section 6), and rescues nothing.

Framing clause: even if derivable and in the registered
direction, a priming-dwell lag result is a measurement
bridge for Memory. It does not rescue the withdrawn
memory-benefit claim, does not revive the falsified
dwell-by-memory prediction, and will not be described as
doing so.

## 4. Brake: Hog1 gain, delay, and adaptation, osmotic step against rich-to-rich control

Conditions: Hog1 nuclear localisation, rich medium to
0.4 M NaCl step (`fig2` `hog1`/`nacl`) against rich-to-rich
no-step control (`figS7` `hog1`). Time is minutes relative
to the media switch (`origin` frame; `times` per cell),
sampling about every 2.5 min from about -120 to +120 min.
Cells are rows; a cell contributes to a window only where
its `nucLoc` is non-null in that window.

Derived normalisation, fixed before outcomes: per cell,
baseline is the median `nucLoc` over t in [-60, 0) min;
normalised localisation is `nucLoc` divided by that cell's
baseline. Cells with fewer than 5 non-null baseline points
or a non-positive baseline are excluded and counted. This
derived quantity is not the publisher's `nucLocNorm` and is
named "baseline-normalised nucLoc" everywhere.

Primary estimand (gain): per-cell peak baseline-normalised
nucLoc over t in [0, 60] min; primary quantity is the
difference in medians, osmotic step minus rich-to-rich
control. Registered direction: gain is larger under the
osmotic step. Inference: two-sided label permutation over
cells (9,999 permutations, seed 20261215), reported with the
explicit caveat that cells within one experiment are not
independent biological replicates: each condition here is a
single experiment, so the permutation p-value measures
cell-level separation within these two experiments, not
replicate-level generalisation. Effect size (median
difference, and ratio of medians) is the primary report; the
p-value is secondary to it.

Secondary estimands, descriptive with cell-bootstrap 95
percent intervals (2,000 resamples, same seed), no family
p-values: delay, as time from switch to half of peak on the
median normalised curve (linear interpolation between
samples), per condition; adaptation, as median normalised
localisation over t in [90, 120] min divided by the median
peak (values near the baseline ratio of 1 indicate full
adaptation; the rich-to-rich control is expected near 1
throughout), and time from peak to half-decay toward the
late level where estimable. If fig3 completes under the
rule in section 1, Hog1 peak gain by NaCl level is reported
descriptively as a dose description; if not, its absence is
reported and no dose claim is made.

Negative controls: the rich-to-rich arm is itself the
no-step control and must show peak gain near 1 (no step, no
response); a large rich-to-rich peak would indicate drift or
artefact and fails the bridge as registered. Shuffled-label
permutation is the null for the primary. As a specificity
description, Hog1 gain under carbon stress (`fig2`
`hog1`/`gluc`, rich to 0.1 percent glucose) is reported
beside the osmotic gain; Hog1 is the osmotic-stress factor,
so a comparable carbon-stress gain would weaken the
specificity reading and will be stated if seen.

Failure terms: the Brake bridge fails if the Holm-adjusted
primary p-value exceeds family alpha 0.01, if the osmotic
median peak gain does not exceed the rich-to-rich median
peak gain, or if the rich-to-rich median peak gain exceeds
1.5 (control not flat). Passing establishes that feedback
gain, delay, and adaptation are directly estimable from
deposited single-cell time series with a no-step control. It
does not establish that the gain is well-tuned or beneficial.

## 5. EOIR gate status and payment gate summary (no new outcomes)

EOIR contestability (Gate 1): status is assessed against
`GATE1_PLAN.md` criteria 1 to 5 exactly as written there.
The archived original archive must be complete: expected
4,596,977,100 bytes, SHA-256
`a1d0394d31a6b810b81ae91a676adef5d6839ead7ca33c8e3ee38653687a7d2f`
(publisher record in `mirror_sources-2026-11-16.json`), and
a valid zip whose members reconcile as specified, with
representation, charges, and applications extractable and
joinable, before any Family 1 outcome may run. Study 106
checks the partial file in hand
(`gate1/data/source-archive-2026-10-01.zip.part`): byte
count, hash of the partial bytes, zip validity, and member
list if valid. A timeboxed resume attempt from the
documented mirror route (the archived original in the mirror
release, as named in `mirror_README.md`) is permitted; it is
reported with bytes before and after and elapsed time, and
is not described as a direct primary download. If the gate
criteria are not fully met, no EOIR outcome is run in Study
106, and the gate is reported as blocked or failed with the
evidence, distinguishing "download incomplete" from
"reconciliation failed". The direct-primary attempt log
already in `primary_attempts_head.txt` is reported as it
stands.

Payment contingency (Gate 2 / Family 2): already run once;
not re-run, not re-analysed, and no duplicate holdout is
computed in Study 106. The result is summarised from
`payment-contingency/GATE2_FAMILY2_REPORT.md` only: gate
passed, holdout primary failed at family alpha 0.01
(Holm-adjusted p = 0.466), claim not supported in that
domain. Nothing in Study 106 rescues it.

## 6. Family, alpha, and reporting rules

Holm family at alpha 0.01: the primary tests actually run
under this registration — Spotlight (section 2) and Brake
gain (section 4), plus Memory (section 3) only if its
derivation rule is met and it is run. A leg that is not run
under its blocker clause is excluded from the family and
reported as not run, never as passed. Secondary and
descriptive quantities carry no family p-values and cannot
rescue a failed primary.

Each leg is run once, as registered. No secondary outcome,
subgroup, threshold, window, or specification is substituted
after seeing outcomes. Deviations forced by the data (for
example a file that does not complete) are reported as
deviations with their evidence. All numbers are reported
with sample sizes and exclusion counts. Analysis code and
machine-readable results are saved beside this registration
in `run106/` and hashed in the results report. Nothing is
pushed and the formula repository is not edited by this
study.
