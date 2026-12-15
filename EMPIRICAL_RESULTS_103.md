# Empirical Results 103: Organ-Quantity Dataset Search and Keio Selective-Impairment Holdout

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Registered before analysis. Parent registration:
`PREREGISTRATION_REAL_MEASUREMENT.md` (SHA-256
`b568a97522e1b860f35d89a667b253ae3e4974482d184f6a9716a2c7a29edee7`),
predictions A-P1 and A-P2. Study specifics:
`PREREGISTRATION_103.md` in `empirical-design/run103/`
(SHA-256
`78fb12fe6c374c6320624f8be359316514fadb317d1ae8deddd3a585525ce393`),
hashed before any Study 103 outcome was computed.
Analysis code `run103.py` (SHA-256
`ced74703334e51632a865c6162ead1a1b474da2905832edce8bb67d340c206cd`),
full numeric output `results103.json` (SHA-256
`b6c85127c2c080ec9ca29c230e2c5fd1b6e7cbc7b41b0827880360ae8fee23b5`).

Summary. Two of the five organ quantities absent from the
Keio fitness tables are measurable in downloadable public
data at unit level, and those datasets are now pinned and
hashed: Spotlight allocation as absolute protein mass
fractions (Mori et al. 2021), and Memory priming as
single-cell lac induction lag under glucose/lactose
switching with varied dwell (Julou et al. 2020). Skin
influx, Brake gain/delay, and Watcher latency have no
downloadable unit-level dataset meeting the registered
standard; the closest sources and the exact blockers are
documented below. No fitness variable was renamed as an
organ at any point.

On the registered holdout, A-P2 (stress specificity)
passes at well above the registered size: held-out
improvement in correlation over median fitness is +0.303,
bootstrap 95% interval [+0.275, +0.332], Holm-adjusted
permutation p = 0.004 at family alpha 0.01. A-P1 (carbon
and nitrogen source switch) fails the registered failure
term: improvement is +0.034, 95% interval [+0.027,
+0.042], below the required 0.05, with Holm-adjusted
permutation p = 0.026, also outside family alpha 0.01.
The A-P1 improvement is real but smaller than registered;
it is reported as a failure, not re-registered at a
smaller size on the same data.

## Part 1: organ-quantity dataset search

Standard applied, from the registration: a dataset counts
only if the variable is the organ quantity itself, in
stated units, at a stated unit of observation, under a
stated procedure. Net compound accumulation is
Skin-adjacent, not Skin influx. Induction lag is Memory
priming, not Brake gain/delay. Finding a measurable
quantity is a bridge result only; no prediction on the
newly pinned datasets is registered or tested here.

### Spotlight allocation: found, downloaded, hashed

Mori et al., "From coarse to fine: the absolute
*Escherichia coli* proteome under diverse growth
conditions", *Molecular Systems Biology* 17:e9536 (2021),
https://pmc.ncbi.nlm.nih.gov/articles/PMC8144880/ .
Published under CC BY 4.0, verified on the article page.
Absolute protein abundances for more than 2,000 proteins
over more than 60 growth conditions (66 samples:
nutrient limitations, non-metabolic stresses,
non-planktonic states), reported as protein mass
fractions in Datasets EV8 and EV9; sample descriptions in
Datasets EV2 and EV3. Raw mass spectrometry files are in
PRIDE project PXD014948, stated in the article's data
availability statement.

Downloaded and verified by inspection:

- `mori2021_EV8_massfractions.xlsx` (1,094,736 bytes,
  SHA-256
  `15795fc3405735fdfb607d2344d14ca84ac0c3320c89fea0336731874b94b854`):
  sheet `EV8-AbsoluteMassFractions-1`, 4,342 protein rows
  (gene name, gene locus, protein ID) by 30 sample
  columns. Mass fractions sum to 1.000 in each sample
  column checked. Description sheet states the fractions
  are computed from xTop protein intensities corrected
  with ribosome-profiling synthesis rates.
- `mori2021_EV9_massfractions.xlsx` (1,284,400 bytes,
  SHA-256
  `50efbf4a3c7f9c1bb4cb6525053d5f599bd13f1b25b296819315ca5d7d244e74`):
  sheet `EV9-AbsoluteMassFractions-2`, 4,342 protein rows
  by 36 sample columns, mass fractions likewise summing
  to 1.000 per sample.

Unit of observation is protein-by-sample; the allocation
variable is dimensionless mass fraction of total protein.
This is a genuine Spotlight quantity: how a fixed
proteome budget is divided across functions under stated
conditions, measurable without reference to fitness.

Cross-check source, not downloaded: Schmidt et al., "The
quantitative and condition-dependent *Escherichia coli*
proteome", *Nature Biotechnology* 34:104-110 (2016),
https://pmc.ncbi.nlm.nih.gov/articles/PMC4888949/ .
Absolute quantities for 2,359 proteins in copies per cell
and per cell volume across 22 conditions in BW25113
(Supplementary Tables 4-6), raw data in PRIDE PXD000498
(https://dx.doi.org/10.6019/PXD000498). The manuscript
terms permit viewing, printing, copying, and data-mining
for academic research; no open licence for the tables was
verified. The supplementary-table download returned an
interstitial page rather than the file in this round, so
no Schmidt file is pinned; Mori et al. supplies the same
quantity under a verified CC BY 4.0 licence and at more
conditions, and is the pinned Spotlight substrate.

### Memory priming: found, downloaded, hashed

Julou et al., "Subpopulations of sensorless bacteria
drive fitness in fluctuating environments", *PLoS
Biology* 18:e3000952 (2020),
https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3000952 ,
article under CC BY. *E. coli* cells in a Dual-Input
Mother Machine are switched between glucose and lactose;
growth and lac operon expression (LacZ-GFP fusion at the
native locus) are monitored at single-cell resolution.
Single-cell induction lag is defined in the article as
the delay after the switch until a cell increases its
LacZ-GFP by 200 molecules; lags are bimodal (short under
50 minutes, long 1-3 hours at first exposure), and the
design varies the glucose dwell between lactose episodes
(memory conditions at 4, 6, 8, 12, 16, 20, and 24 hours,
plus lactose-priming and pre-induction controls), which
is exactly the priming-versus-dwell structure the Memory
bridge requires.

Dataset: "Single-cell data on lac operon induction by
lactose in E. coli", Zenodo record 3894719,
https://zenodo.org/records/3894719 , published
15 June 2020, 36 independent experiments. The record page
marks the dataset open; no licence statement was present
on the record page as fetched, so the dataset licence is
recorded as not verified, distinct from the article's
CC BY licence. Downloaded files match the MD5 checksums
stated on the record page:

- `julou2020_assays.xlsx` (51,686 bytes; MD5
  `c5f6a8e32510454752f0e329c9fbc70e`, matching the record;
  SHA-256
  `e8d0172e9b7f8d3be695f73b6d27bfdb5b41357416cca6fbdd0c08b6fc72ab14`):
  experiment metadata, 36 experiments with date, tag,
  summary (for example "glu/lac switch 6h"), strain, and
  temperature.
- `julou2020_GL_Preproc.tar.gz` (111,442,020 bytes; MD5
  `02c8ce66d2603b8dbd6211794696aedd`, matching the record;
  SHA-256
  `4b63dfee10ad9839060186671f888178e10d3962a80481c752175fa37d23ccd6`):
  1,095 entries of per-lane frame tables. Each table
  carries cell and lane identifiers, parent identifiers,
  first and last frame, division outcome, and per-frame
  cell length and fluorescence background and amplitude
  in two channels.

Lag in minutes is therefore derivable per cell from
deposited variables under the article's stated
200-molecule rule, but it is not a deposited column; the
derivation, the dwell variable, and any priming
prediction must be fixed in a separate registration
before outcomes are examined. Nothing of that kind is
computed here.

### Skin influx: not found at the registered standard

Closest source: Richter et al., "Predictive rules for
compound accumulation yield a broad-spectrum antibiotic",
*Nature* 545:299-304 (2017),
https://pmc.ncbi.nlm.nih.gov/articles/PMC5737020/ .
Accumulation of more than 180 compounds in *E. coli*
MG1655, quantified by LC-MS/MS in biological triplicate
and reported in nmol per 10^12 colony-forming units, with
per-compound values and standard errors in Supplementary
Tables 1-4. This is net accumulation at an endpoint: it
conflates porin influx, efflux, and membrane binding,
and the article itself frames it that way (compounds must
traverse porins faster than they are pumped out). It is
not an influx rate, carries no time course, and its unit
is the compound, not the cell or condition. Under the
registered standard it is Skin-adjacent and was not
downloaded as a Skin dataset.

Measured porin permeability coefficients exist in article
tables for small compound sets (for example beta-lactam
permeability coefficients in nm/s through OmpF and OmpC
expressed in porinless *E. coli*,
https://pmc.ncbi.nlm.nih.gov/articles/PMC5105900/ , five
compounds by four porins), and NPN-uptake fluorescence
assays measure outer-membrane permeabilisation in
individual studies at figure level. No downloadable
unit-level table of influx or permeability across
conditions, strains, or compounds at a scale that could
carry a registered prediction was found. Blocker:
quantity definition and granularity, not search effort.
Skin still requires the controlled protocol, or a
registered design on net accumulation labelled as net
accumulation.

### Brake gain/delay: not found at the registered standard

Chemotaxis adaptation is the canonical bacterial
negative-feedback system, and its kinetics are measured:
in vivo FRET time courses of signalling response and
adaptation to attractant steps, with adaptation timescale
shown invariant over a roughly 10,000-fold background
range (https://pmc.ncbi.nlm.nih.gov:443/articles/PMC3158140/).
But the search found these quantities in article text and
figures, not as a deposited unit-level table of response
time courses, gains, or delays across cells, doses, or
enzyme-expression levels that could be downloaded and
hashed. Lac operon dynamics are deposited at unit level
(Julou et al. above), but lac induction is positive
feedback; its lag is registered here as Memory priming,
and relabelling it as Brake gain/delay would be exactly
the hand-mapping this programme has already paid for.
Blocker: no deposited gain/delay dataset found. Brake
remains conditional and untested on real data, as
registered in the parent document.

### Watcher latency: not found at the registered standard

SOS-response activation timing is measured at single-cell
level in the literature: Friedman et al., *PLoS Biology*
3:e238 (2005),
https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0030238 ,
report discrete promoter-activity peaks after UV damage,
first peak at 29 +/- 3 minutes at 20 J/m2, as aggregate
means over cells, under CC BY. A deposited dataset
exists for growth-dependent SOS heterogeneity (Edinburgh
DataShare; snapshot and mother-machine timelapse raw
images, stated at roughly 30.5 GB and 56.1 GB, access
open, licence unspecified,
https://find.data.gov.scot/datasets/67a45bb6-6b1f-577e-aaef-bcc1a6df62a6?id=35201 ).
Raw images are not a latency table: per-cell detection
or repair latency would have to be derived by an image
analysis pipeline whose choices would themselves need
registration and validation, and no derived per-cell
latency table was found deposited. Blocker: derived
quantity absent; raw substrate too indirect to pin as a
Watcher measurement in this round.

## Part 2: A-P1 and A-P2 selective-impairment holdout

### Design as registered

Pinned Keio tables, 3,789 genes, sucrose and D-mannitol
columns `set1IT007`, `set1IT008`, `set1IT043`, `set1IT044`
excluded under the source's 2021 stock warning, leaving
158 experiment columns. Holdout by condition unit, never
by gene rows: carbon units are substrates (medium tags
merged, 27 units, 62 columns), nitrogen units are source
conditions (16 units, 32 columns), stress units are
agents with all doses held out together (35 units,
55 columns). For each held-out unit, the competitor is
the gene's median fitness across training columns; the
selective model adds the gene's mean selective impairment
across same-class training units, which equals its mean
fitness in that class. Effect per unit is the difference
in Pearson correlation with held-out mean fitness across
genes; family effect is the equal-weighted mean over
units. Uncertainty is bootstrap by condition unit
(10,000 resamples). The control is shuffled condition
labels within the pooled carbon/nitrogen/stress units
(500 permutations, class sizes preserved), plus the
Time0 quality-table check. A-P1 and A-P2 are one family,
Holm-corrected at alpha 0.01; support requires
improvement at or above 0.05, Holm significance, and
controls behaving as registered. All 3,789 genes
contributed to every unit correlation; there were no
missing fitness values in the kept columns.

### A-P1, source switch: fails the registered term

43 held-out units (27 carbon, 16 nitrogen). Median
fitness already predicts held-out source-condition
fitness at mean r = 0.854. The selective model reaches
mean r = 0.888. Mean improvement delta = +0.034, median
+0.032, interquartile range [+0.017, +0.046], positive in
42 of 43 units, bootstrap 95% interval [+0.027, +0.042].
The selective component alone correlates with held-out
selective impairment at mean r = 0.567. Carbon-only delta
is +0.037 (27 units) and nitrogen-only +0.029 (16 units),
reported descriptively; neither can promote the primary.

Shuffled condition labels give median delta +0.013 and
95th percentile +0.030; permutation p = 0.026,
Holm-adjusted p = 0.026, outside family alpha 0.01. The
effect is therefore distinguishable from label noise at
ordinary thresholds but does not meet either registered
term: delta +0.034 is below 0.05, and the Holm p-value
exceeds 0.01. A-P1 is recorded as failed at the
registered size. The honest reading is that class-level
selective impairment carries real, consistent signal for
source conditions (42 of 43 units positive), but median
fitness is already a strong predictor there (r = 0.854,
limited headroom), and the increment is about two-thirds
of the registered minimum. No smaller threshold is
adopted on these data; a future registration on fresh
data (for example the Nichols et al. landscape or a yeast
holdout, neither pinned here) may register a different
size in advance.

Equal-budget check: starting density is constant
(StartOD 0.02) across A-P1 units, so it cannot confound
the comparison. Delta correlates with mean total
generations at r = -0.41 across the 43 units: units grown
for more generations show smaller selective increments.
This is reported as a limitation on interpretation, as
registered, not adjusted away.

### A-P2, stress specificity: passes

35 held-out stress-agent units. Median fitness predicts
held-out stress fitness weakly, mean r = 0.168. The
selective model reaches mean r = 0.471. Mean improvement
delta = +0.303, median +0.307, interquartile range
[+0.251, +0.362], positive in all 35 units (smallest
+0.083, phosphomycin; largest +0.475, carbenicillin),
bootstrap 95% interval [+0.275, +0.332]. The selective
component alone correlates with held-out selective
impairment at mean r = 0.771. Shuffled labels give median
delta +0.020 and 95th percentile +0.035; no permutation
reached the observed effect, permutation p = 0.002,
Holm-adjusted p = 0.004, inside family alpha 0.01.
A-P2 is supported at roughly six times the registered
minimum improvement.

Interpretation, bounded as registered: genes selectively
impaired across other stress agents are selectively
impaired under a held-out stress agent, far beyond what
their typical fitness says. This is specificity of the
selective-impairment bridge under stress. It is not a
measurement of Skin influx and carries no organ benefit
claim. Equal-budget conditioning could not be checked
for A-P2 because `Total.Generations` and `StartOD` are
absent from the metadata for all 55 stress columns; that
absence is a stated limitation. It does not plausibly
manufacture a +0.303 correlation improvement that
vanishes under label shuffling, but the check the parent
registration asked for cannot be run on these tables.

### Controls and secondary replicate holdout

Time0: the pinned fitness table contains no Time0
columns, so a gene-level Time0 selective predictor cannot
be constructed; that absence is reported rather than
worked around. The registered quality-table check
behaves as required: Time0 `cor12` (n = 13) mean -0.006,
median 0.001, standard deviation 0.023, sitting at zero,
while the 158 successful kept experiments have median
`cor12` 0.312, interquartile range [0.236, 0.355].

Replicate holdout (registered secondary, reliability
only): holding out one column of a replicated unit and
predicting it from the unit's remaining columns improves
correlation over median fitness by +0.087 for carbon
(62 held columns, r 0.815 to 0.901), +0.084 for nitrogen
(32 columns, r 0.840 to 0.925), and +0.490 for stress
(37 columns, r 0.167 to 0.658). Selective impairment is
repeatable within a condition in every class. The A-P1
failure is therefore not a reliability failure: the
quantity repeats within condition and generalises across
stress agents, but generalises across carbon and nitrogen
sources only at +0.034, below the registered size.

One deviation from the parent control list, logged in
the Study 103 registration before analysis: shuffled
gene identity was not run, because permuting gene labels
in the outcome destroys both correlations by construction
and tests nothing beyond the condition-label shuffle,
which is the informative control for a condition-level
claim.

## What this changes and what it does not

- Spotlight and Memory now have pinned, hashed, unit-level
  public substrates (proteome mass fractions under CC BY
  4.0; single-cell lac lag under varied dwell, dataset
  licence not verified). Their bridges can be registered
  and tested next, in that order, before any outcome is
  examined. No Spotlight or Memory prediction is claimed
  here, and the withdrawn integrated memory-benefit claim
  is not revived by the existence of a lag dataset.
- Skin, Brake, and Watcher remain without a downloadable
  unit-level measurement at the registered standard. The
  blockers are specific: net accumulation conflates
  influx with efflux and binding; chemotaxis gain/delay
  is published as figures, not deposited tables; SOS
  latency is deposited as raw images, not derived
  per-cell quantities. The controlled protocol remains
  the route for these three, or a new registration that
  honestly names the adjacent quantity being measured.
- A-P2 passes and A-P1 fails, at the sizes registered in
  advance, under the same procedure. Selective impairment
  is a specific, generalising quantity under stress and a
  weaker one across nutrient sources. That asymmetry is
  the result. It supports the bridge, not any organ, and
  it does not rescue the falsified dwell-by-memory
  prediction, which stands.
- Programme-level term from the parent registration: this
  round contains one pass and one failure at registered
  size on a forced-mapping bridge. That is not the
  hand-mapped failure rate, and the architecture claim is
  neither withdrawn nor strengthened by this study alone.
  The next forced-mapping tests are the Spotlight and
  Memory registrations on the datasets pinned here.
