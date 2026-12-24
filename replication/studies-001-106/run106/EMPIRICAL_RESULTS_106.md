# Empirical Results 106: Organ Bridges (Spotlight, Memory, Brake), EOIR Gate Status, and Payment Gate Summary

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Registered before analysis: `PREREGISTRATION_106.md` in
`empirical-design/run106/`, SHA-256
`7faffd0d8c838e3ba0bdd49f90bc4f97af8ad533b76368fa097fc28b0a972052`,
hashed before any Study 106 outcome was computed. Analysis
code `run106.py` (SHA-256
`3d9f250c9e38786bc3e81e29a8089b553bfe9d0e5c4d738537961c59114e3c05`),
run once as registered; full numeric output `results106.json`
(SHA-256
`6d07b0c1d2ad012412592d0c9a6bf97b9dbdf5cc8f94ed9168f0ca60e295f4b7`).
Bridge quantities already published in Study 103 and in the
better-data organ-assay report were known at registration, as
the preregistration states; no Study 106 estimand had been
computed in any split before hashing.

Summary. Two of the three organ bridges were run and pass at
family alpha 0.01 under Holm correction over the tests run.
Spotlight allocation is directly measurable as protein mass
fractions and is strongly protein-specific: median pairwise
reallocation distance between held-out conditions is L1 =
0.456 (22.8 percent of proteome mass changes protein between
a typical pair of conditions), against 1.804 under shuffled
protein labels, permutation p = 0.001, Holm-adjusted
p = 0.001. Brake feedback is directly estimable from
deposited single-cell Hog1 time series: median peak gain
under an osmotic step is 1.61 times baseline against 1.07
under the rich-to-rich no-step control (median difference
0.545, bootstrap 95 percent interval [0.521, 0.573],
permutation p = 0.0001, Holm-adjusted p = 0.0002), with delay
to half-peak about 6.3 min and near-complete adaptation by
90-120 min (late level 1.03 times baseline); gain rises
monotonically with NaCl dose in the stress-level file. The
Memory leg was not run: the exact 200-molecule per-cell lag
is not derivable from the pinned Julou tar and assays table
without inventing a fluorescence-to-molecules calibration,
so the registered blocker clause applies. That is reported
as a blocker, not a pass, and nothing in this study rescues
the withdrawn memory-benefit claim or the falsified
dwell-by-memory prediction; both stand as recorded. The EOIR
contestability gate is blocked: the archived original archive
is 11.1 percent downloaded and is not a valid zip, a
timeboxed resume added 18.8 MB in 180 s, and no Family 1
outcome was run. The payment-contingency holdout, already run
once and not re-run here, failed at the registered standard
(Holm-adjusted p = 0.466); it is summarised only.

These are measurement bridges. Passing establishes that the
quantities exist in stated units, separate their controls,
and have estimable magnitudes and timescales. It establishes
nothing about whether allocation, feedback, or priming is
optimal, adaptive, or fitness-improving, and no prediction
claim is made from any leg.

## 1. Spotlight: allocation reallocation against shuffled protein labels

Data: Mori et al. 2021 absolute *E. coli* proteome, protein
mass fractions, Datasets EV8 (30 sample columns) and EV9
(36 sample columns), 4,342 protein rows each, pinned and
hashed in Study 103 and re-verified here. Every one of the
66 sample columns sums to 1.000 (range 0.99999997 to
1.00000003); no column failed the registered sum-to-one
check. Sample-description datasets EV2 and EV3 are not in
hand, so no biological condition name is attached to any
sample code; condition classes are distinct sample columns,
grouped by source file only. That limitation was registered
before outcomes and bounds what this leg can say: it measures
reallocation between conditions, not between named condition
types.

Holdout: 33 of 66 columns held out (15 EV8, 18 EV9),
stratified by source file by fixed hash of sample code, seed
20261215, as registered. Primary estimand on held-out
columns only: median pairwise L1 distance
sum |p_i - q_i| over 528 held-out pairs.

Result: median L1 = 0.456, interquartile range
[0.361, 0.575], range [0.027, 0.806], mean 0.456. Half of L1
is the fraction of proteome mass that changes protein, so a
typical pair of conditions reallocates about 22.8 percent of
proteome mass. Under the registered negative control,
shuffled protein labels (999 permutations), median L1 =
1.804, interquartile range [1.795, 1.813], range
[1.762, 1.837]: no shuffled replicate came near the observed
value. One-sided permutation p = 0.001, the floor at 999
permutations; Holm-adjusted p = 0.001 at family alpha 0.01.
The bridge passes as registered: allocation is
protein-specific, the same proteins carry the mass across
conditions, and reallocation between conditions is a targeted
movement of a structured weight vector, roughly one quarter
of the distance to a random reshuffling of the budget.

Descriptive quantities beside the primary, no family
p-values: median L1 within EV8 holdout columns 0.497
(105 pairs), within EV9 0.376 (153 pairs), between EV8 and
EV9 0.496 (270 pairs). File is a batch-confounded proxy for
condition class and the between-file distance is not larger
than the within-EV8 distance, so no condition-class claim is
made from it; named classes require EV2/EV3. Allocation is
concentrated: top 10 proteins hold a median 0.202 of
proteome mass per held-out column (range 0.166-0.235), top
100 hold 0.544 (range 0.510-0.566). Median non-zero proteins
per column 1,956 of 4,342 rows (range 1,869-2,105), so about
2,000 proteins carry measurable mass in a typical condition
and the rest are recorded as zero, treated as not detected
rather than proven zero allocation.

Label: **Spotlight allocation weights are directly
measurable** in dimensionless mass-fraction units, with a
large, controlled reallocation magnitude between conditions.
What remains open is named condition-class structure
(EV2/EV3 labels) and replicate reliability, neither of which
this leg claims.

## 2. Memory: registered design, derivation blocker, not run

Design as registered: per-cell induction lag, defined by the
article rule as delay after the glucose-to-lactose switch
until the cell increases its LacZ-GFP by 200 molecules,
against glucose dwell gap in primed experiments (gaps 6, 8,
12, 16, 20, 24 h; experiments 20151204, 20151218, 20180206,
20160526, 20180207, 20180216, 20160912, 20161014, 20161007,
20180313 in the assays table) against never-primed 26 h
glucose-only controls (20161021, 20170108, 20180516,
20180615), experiments as the unit of inference, shuffled
dwell labels as negative control.

Blocker, exactly: the pinned tar (1,095 members; 38
non-frame members, which are experiment directories and one
file list) contains per-lane frame tables with fluorescence
background and amplitude in arbitrary units
(`fluo_ampl_ch_2` for the lac GFP reporter) and genealogy
headers, and the assays table contains schedules and media.
Neither contains a fluorescence-to-molecules calibration
(counts per molecule) for the deposited amplitude variable,
and neither contains a deposited per-cell lineage time series
following a cell present at the switch through division,
which the lag definition requires because a single tracked
segment typically ends at division before induction
completes. The article's calibration is by reference to
earlier work and is not a constant in the pinned files.
Deriving the 200-molecule lag from these files alone would
require inventing the calibration constant or substituting an
arbitrary amplitude or fold-change threshold and calling it
the article lag. The preregistration forbids that
substitution, so the Memory primary was not run, no proxy
lag was computed, and no Memory p-value exists in this
study. The leg is excluded from the Holm family under the
registered blocker clause and is not a pass.

What would close it: the counts-per-molecule calibration
applicable to `fluo_ampl_ch_2` under the stated imaging
settings, from the article's analysis code or calibration
reference, verified against the deposited amplitude scale;
plus a lineage reconstruction from the genealogy headers
(parent identifiers per segment) validated against the
article's lag distribution at first exposure (short lags
under 50 min, long lags 1-3 h, 1,633 cells in 9 replicates
as published). Until both are in hand and registered, Memory
priming dwell remains directly assayed in design, as the
better-data report established with hourly medians, but the
per-cell 200-molecule lag quantity is not yet derived here.

Framing, as registered: this blocker neither confirms nor
rescues anything about memory benefit. The withdrawn
memory-benefit and reflexive-feedback-benefit claims and the
falsified dwell-by-memory prediction stand exactly as
recorded. A future derived lag, in either direction, would
be a measurement bridge result only.

Label: **Memory bridge blocked at derivation**, not failed
on evidence and not passed. No number is reported for it.

## 3. Brake: Hog1 gain, delay, and adaptation against rich-to-rich control

Data: Granados et al. 2018 single-cell yeast transcription
factor nuclear localisation, Edinburgh DataShare.
`fig2_stress_type_expts.json` (27,014,075 bytes, publisher
size, SHA-256
`5d9f9fa10395b6e90729ecfdfcf75d9dbf86172a71871c59c6263c37d2badcd5`)
and `figS7_rich_to_rich_expts.json` (7,280,122 bytes,
publisher size, SHA-256
`386683f43d0f93b6deb4f2765ef98ad3b230e9ad96a450703da6187824e362a3`).
The stress-level file `fig3_stress_level_expts.json`
completed to exactly the publisher size of 51,227,456 bytes
before the analysis ran, parses as JSON, SHA-256
`0d4b43fc5c78a8dce277872a6ae8f102cff47e9d9e39e62dd118082e598a6e68`,
and contributes the registered secondary dose description.
Variable note: these files contain `nucLoc` (max5/median),
not `nucLocNorm`; all quantities below are on `nucLoc` and
on the registered derived per-cell baseline normalisation
(median `nucLoc` over t in [-60, 0) min), named
baseline-normalised nucLoc. Nothing is reported as
`nucLocNorm`. Time is minutes relative to the media switch,
sampling about every 2.5 min from about -120 to +120 min.
No cell was excluded in any arm under the registered
baseline and peak-window rules.

Primary (gain): Hog1, rich medium to 0.4 M NaCl osmotic step
(210 cells) against rich-to-rich no-step control (133
cells). Median per-cell peak baseline-normalised nucLoc over
t in [0, 60] min: osmotic 1.612, interquartile range
[1.510, 1.709], range [1.173, 1.947]; rich-to-rich 1.068,
interquartile range [1.051, 1.088], range [1.015, 1.155].
Median difference 0.545, ratio of medians 1.51, cell-bootstrap
95 percent interval for the median difference [0.521, 0.573].
Label-permutation p = 0.0001 (9,999 permutations, floor),
Holm-adjusted p = 0.0002 at family alpha 0.01. The control
is flat as required: rich-to-rich median peak gain 1.068 is
well below the registered 1.5 failure bound, and its median
curve peak is 1.009. Caveat, registered and repeated here:
each condition is a single experiment, so cells are not
independent biological replicates; the p-value measures
cell-level separation within these two experiments, and the
effect size is the primary report.

Delay and adaptation (secondary, descriptive): on the median
baseline-normalised curve, osmotic peak 1.558 at t = 7.5 min;
delay to half of peak above baseline about 6.3 min. Late
level over t in [90, 120] min is 1.026 times baseline
(per-cell median 1.026, interquartile range [1.009, 1.043]),
late-over-peak ratio 0.658, time from peak to half-decay
toward the late level about 20.1 min. Read plainly: Hog1
localisation rises within minutes of the osmotic step,
peaks near 7.5 min at about 1.6 times baseline, and adapts
back to essentially baseline by 90-120 min. Gain, delay, and
adaptation are all estimable from the deposited series, as
the task required. The rich-to-rich arm shows no comparable
excursion at any window (late level 1.002).

Specificity description: Hog1 under carbon stress (rich to
0.1 percent glucose, 190 cells) has median peak gain 1.077,
interquartile range [1.055, 1.101], essentially the
rich-to-rich level and far below the osmotic gain, as
expected for the osmotic-stress factor. Its median curve
peak is 1.009, so no delay quantity is meaningful there and
none is claimed.

Dose description (fig3, secondary): median peak gain by NaCl
level rises monotonically: 0.1 M (183 cells) 1.114,
0.2 M (196 cells) 1.410, 0.3 M (184 cells) 1.542, 0.4 M
(210 cells) 1.612, the last identical to the fig2 osmotic
arm. Median-curve delay to half-peak is about 6.2 min at
0.1 M, 8.8 min at 0.2 M, 8.7 min at 0.3 M, 6.3 min at 0.4 M;
late-over-peak adaptation ratio 0.738 at 0.2 M, 0.685 at
0.3 M, 0.658 at 0.4 M. At 0.1 M the 90-120 min late window
is not estimable in the deposited series and is reported as
such, not imputed. Gain is therefore not only present
against control but graded with step size, which is the
behaviour a feedback-gain quantity must show.

Label: **Brake gain, delay, and adaptation are directly
measurable** from deposited single-cell time series with a
flat no-step control, a specificity arm at control level,
and a monotone dose relation. Limits: single experiment per
condition at cell level, derived baseline normalisation in
place of the publisher's `nucLocNorm` (replicates file not
in hand), and no claim that the gain is well-tuned or
beneficial.

## 4. EOIR contestability gate: blocked, no outcome run

Gate assessed against `GATE1_PLAN.md` criteria 1 to 5 exactly
as written. Status: **blocked**. The gate has not passed,
and it has not failed on reconciliation; it cannot be
assessed because the archive is incomplete.

Evidence. Expected archived original: 4,596,977,100 bytes,
SHA-256
`a1d0394d31a6b810b81ae91a676adef5d6839ead7ca33c8e3ee38653687a7d2f`
(publisher record in `mirror_sources-2026-11-16.json`).
File in hand,
`contestability/gate1/data/source-archive-2026-10-01.zip.part`:
508,271,056 bytes after the resume attempt below, 11.1
percent of expected, not a valid zip (`zipfile.is_zipfile`
false, no member list extractable), SHA-256 of the partial
bytes in hand
`e571e0ab67c6af9ee975f68b56293f5f489341a3b22a1d8d97626f2eefcb8048`,
which by construction cannot match the full-archive hash.
`cases_representation.parquet` in the same directory is
0 bytes. Criteria 2 to 4 of the gate plan (complete archived
original with matching hash and size; member and row-count
reconciliation; representation, charges, and applications
extractable and joinable with representation timed at or
before completion) are therefore not met, and under the plan
no Family 1 outcome may run. None was run in Study 106.

Resume attempt, as registered and timeboxed: ranged resume
(`curl -C -`) from the documented mirror route, the archived
original in the mirror release
(`https://huggingface.co/datasets/Nason/eoir-database/resolve/main/source-archive-2026-10-01.zip`,
as named in `mirror_README.md`), 180 s limit. Bytes before
489,426,944, bytes after 508,271,056, added 18,844,112 bytes
in 180 s, about 105 KB/s; curl exited on timeout (exit 28)
with 4,107,550,156 bytes still to receive at the start of
the attempt. At the observed rate the remaining roughly
4.09 GB would take on the order of eleven hours. This is a
mirror download, not a direct primary download, and is
reported with that provenance qualification. The direct
primary route remains blocked from this machine as logged in
`primary_attempts_head.txt` (EOIR FOIA Library page HTTP
401, case-data zip routes HTTP 403, ranged GET blocked),
which is criterion 1 as it stands.

What closes the gate: completion of the archived original
download (resume is straightforward but slow at the observed
rate; a faster host or a longer unattended window is a
scheduling decision, not an analysis decision), then
`gate1_reconcile_extract.py` against the complete zip:
archive and member hashes, row counts, bridge filter counts,
and representation timing, exactly as `GATE1_PLAN.md`
specifies. Until reconciliation passes, the contestability
reading in this domain is untested, neither supported nor
falsified, and no extremity or correction quantity should be
computed from the partial file.

## 5. Payment contingency: summary only, not re-run

Already run once under its own registration; no duplicate
holdout was computed in Study 106 and nothing here
re-analyses it. Summary from
`payment-contingency/GATE2_FAMILY2_REPORT.md`: the data gate
passed cleanly (cultivation input module merged to 100
percent of SAT leased-in units; village known or recoverable
for 99.6 percent of leased-in units; both contract types in
12 villages). The preregistered holdout then failed at the
registered standard: held-out share-by-common-shock
interaction -0.372 log points per unit shock, in the
registered direction, wild cluster bootstrap p = 0.233,
Holm-adjusted p = 0.466 at family alpha 0.01; training
villages opposite-signed at +0.109; companion
residual-variance leg likewise Holm p = 0.466; owned-plot
specificity arm interaction -0.308, similar in size, so the
pattern is not specific to share payment in that sample.
Under its falsification rule the common-shock
payment-contingency claim is not supported in the VDSA SAT
domain and is closed there as a prediction result. The
bridge fact stands separately: share payments covary with
realised output far more than fixed rents (within-village-year
log correlation about 0.64 against 0.33), which is a
measurement fact about the contract, not evidence of retained
income insulation. Study 106 changes none of this.

## 6. Family verdict and what remains open

Holm family at alpha 0.01 over the primary tests run:
Spotlight raw p = 0.001, Holm-adjusted 0.001, pass; Brake
gain raw p = 0.0001, Holm-adjusted 0.0002, pass; Memory not
run under its blocker clause, excluded from the family, not
a pass. No secondary quantity rescues or is needed to rescue
any primary. Deviations from registration: none in estimands,
windows, thresholds, or splits. The fig3 stress-level file
completed before analysis and was used under the registered
completion rule; the EOIR resume attempt was made under the
registered timebox and reported with bytes and rate.

Open items, in order of mechanical closeness: (1) Memory
calibration and lineage reconstruction, then the registered
lag-versus-dwell analysis as a new run under this
registration's design; (2) EOIR archive completion at a
workable rate, then gate reconciliation before any Family 1
outcome; (3) Mori EV2/EV3 condition labels for named
Spotlight condition classes, and the Granados replicates
file for publisher `nucLocNorm` and replicate-level Brake
inference. None of these is a reason to re-analyse the legs
already run. Nothing was pushed and the formula repository
was not edited by this study.

## Files

- `PREREGISTRATION_106.md` and `PREREGISTRATION_106.sha256`:
  registration, hashed before outcomes.
- `run106.py`: analysis exactly as run, once.
- `results106.json`: every number above, machine-readable,
  including holdout sample codes, exclusion counts, dose
  table, and input hashes.
- Inputs: `run103/data/` Mori EV8/EV9 and Julou assays/tar;
  `real-measurement/better-data/organ-assays/gate3/data/`
  Granados fig2, fig3, figS7; EOIR gate files under
  `real-measurement/better-data/contestability/gate1/`;
  payment summary source under
  `real-measurement/better-data/payment-contingency/`.
