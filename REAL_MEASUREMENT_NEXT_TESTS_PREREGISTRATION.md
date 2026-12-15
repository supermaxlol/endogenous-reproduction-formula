# Next Discriminating Real-Data Tests: Preregistration and Gates

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: **preregistration only. No outcome in this document has
been run.** This document registers, before outcomes, the next
discriminating test for each of five mechanisms whose real-data
state is currently blocked, partial, or bridge-only:
contestability in EOIR proceedings, Brake, Memory, Skin, and
Watcher. It does not amend any earlier registration. Where an
earlier registration already fixes a test (EOIR Family 1), this
document records the gate decision procedure and the
interpretation rules, and leaves the test itself unchanged.
Where a bridge has passed but no prediction was registered
(Brake), this document registers the prediction. Where
measurement itself is blocked or partial (Memory, Skin,
Watcher), this document registers bridge tests with explicit
gates, and no benefit claim is smuggled in through a bridge.

## Why these five, and what they discriminate

The programme's retained simulation signature includes audit,
boundary control, spotlight allocation, switchable upkeep,
sparse organisation, upstream redesign, contestability, and
nested reporting for global signals. Real-data results so far
support nested reporting geometry on a fresh substrate
(Study 104), filing-lag prediction of numeric-change amendment
on a fresh cohort (Study 105), and direct Spotlight and Brake
bridges (Study 106, Gate 3). Payment contingency failed its
registered holdout and is closed in the tested domain.
Memory-benefit and reflexive-positive-feedback-benefit claims
are withdrawn in the integrated context, and the dwell-by-memory
market prediction stands falsified. Nothing registered here
rescues a withdrawn or falsified claim; each test below can
only support, bound, or falsify the narrow claim stated for it.

The five gaps are of three different kinds, and conflating
them has been a recurring source of overclaim:

1. **Prediction preserved behind a data gate (EOIR).**
   Contestability was retained in every integrated simulation
   variation, yet has no real-data prediction result. The
   single holdout evaluation must not be spent under an
   ambiguous gate.
2. **Bridge passed, prediction missing (Brake).** Gain, delay
   and adaptation are directly measured. Measurability is not
   benefit, and simulation says benefit is conditional on
   mismatch cost, so an unconditional test would discriminate
   neither the conditional claim nor its negation.
3. **Measurement blocked or partial (Memory, Skin, Watcher).**
   Memory lag is not derivable from pinned data without an
   invented calibration. Skin separation passes with an
   imperfect negative control. Watcher persistence is measured
   in aggregated slices, not unit-level latency. Each needs a
   bridge test that can fail, before any prediction language.

## Common rules for all five families

These rules are fixed now and apply to every family below.

- **Gate before outcome.** Each family states a data gate.
  The gate decision is recorded, with hashes of the data as
  obtained, before any outcome quantity is computed. A failed
  or ambiguous gate preserves the holdout unevaluated; it is
  never resolved by looking at the result.
- **One holdout evaluation.** Each primary test is run once on
  its registered holdout. No tuning, re-specification, or
  re-running after the first outcome run. Defects discovered
  afterwards are documented as defects, with registered
  numbers unchanged, following the Study 105 precedent.
- **Multiplicity.** Holm correction within each family at
  family alpha 0.01, over the tests actually run in that
  family. A test blocked at its gate is excluded from the
  family and reported as not run, following the Study 106
  Memory precedent. Families are not pooled to manufacture
  significance, and no programme-level claim is made from a
  single family.
- **Simpler competitor beside every estimate.** Every primary
  quantity is reported next to the registered simpler model
  that does not use the mechanism. Beating a straw man is not
  evidence; the competitor must be the strongest simple
  alternative named in advance.
- **Negative and shuffled controls with the primary.** Each
  family names at least one control that must behave as
  registered for the primary reading to stand. A control
  failure voids or bounds the reading under the stated rule,
  even if the primary p-value passes.
- **Unit of inference stated in advance.** Cells are not
  biological replicates; proceedings cluster within judges;
  experiments, not cells, are the unit where cells divide and
  exit. Standard errors respect the stated unit.
- **Effect floors, not only p-values.** Each primary states a
  minimum effect size. A statistically significant effect
  below the floor is reported as below floor, not as support.
- **Code validated before data.** Analysis code is tested on
  synthetic data with known ground truth before the real
  outcome data are touched, and the code as run is hashed.
- **Falsification stated in advance.** Each family states
  what result falsifies or bounds its claim. Failure is
  published with the same prominence as success.
- **Labels.** Bridge, prediction, and programme claims are
  kept separate. A passed bridge licenses registering a
  prediction; it is not itself a prediction result.

## Family A: EOIR contestability — spend the preserved holdout only through the gate

### Current state

Unit-level immigration proceedings provide appealable cases
and a by-rule no-appeal control. Archived-original
reconciliation passes materially: bridge proceedings and
appeals reproduced exactly, member byte counts and hashes
match, field mismatches zero after normalisation.
Representation, charges and applications are extracted and
joinable. The registered gate nevertheless requires re-pulling
the primary EOIR archive, whose routes returned access errors
(401/403) from the working machine, and the registration does
not name archived substitution. The Family 1 holdout therefore
remains unevaluated, and `gate1_holdout.py` refuses to run
while the gate decision stands at `gate_pass: false`.

### Gate (decision recorded before any outcome)

Exactly one of the following must be recorded, with hashes,
before the holdout is run:

- **(a) Primary route.** The primary archive edition matching
  the September archive dated 2026-10-01 is obtained by a
  route the primary host accepts, hashed whole, and reconciled
  against the mirror extract: member counts, bridge-filter row
  counts and IDs, and field-level agreement at least as exact
  as the archived-original reconciliation already in hand.
- **(b) Explicit archived acceptance.** A written decision,
  recorded where the preregistration is kept, accepting the
  archived-original reconciliation as satisfying the gate,
  stating the reason and that the decision was made without
  knowledge of any outcome.

Inferring acceptance from a result, or running first and
rationalising the gate afterwards, is prohibited. Licence at
the primary source remains unverified; extracts are not
redistributed on the strength of this registration.

### Test (unchanged from the existing registration)

RMV proceedings completed 2015–2019, adverse versus favourable
outcomes as registered; correction is BIA remand or sustain
among decided respondent Case Appeals filed 0–90 days after
completion, undecided share reported by year. Judge extremity
is the training-split mean residual adverse rate after a
penalised logistic model on court, year, custody, presence,
nationality, language, and representation at completion,
shrunk by training count plus 50, standardised, leave-one-out
for training rows. Fifty-fifty proceeding split by fixed hash,
seed 20261215. Simpler competitor: custody, presence, and
representation alone. Primary quantity: held-out mean log-loss
improvement of simpler-plus-extremity over the simpler
competitor, judge-clustered standard error, one-sided in the
registered direction. Government-appeal arm is the specificity
control. Holm across the respondent primary and the
government-appeal arm at family alpha 0.01. Two hundred
shuffled judge-label permutations within court and year form
the empirical null. No-appeal fear-review classes are not used
in this estimand.

### Interpretation and falsification

- **Support** requires all of: Holm-adjusted primary passes
  at 0.01; held-out log-loss improvement is positive and
  exceeds the 95th percentile of the shuffled-label null; and
  the government-appeal specificity arm does not show an
  equal or larger improvement in the same direction. Support
  is domain-specific: remand is correction of process, not
  final relief, and judge extremity is a labelled proxy.
  No result will be stated as measuring capture directly.
- **Falsification in domain:** if the primary fails Holm, or
  the improvement does not beat the shuffled null, or the
  specificity arm matches the respondent arm, then
  contestability-as-registered does not predict correction in
  this domain beyond case-mix competitors. The claim is then
  bounded to simulation, and the next step is a new
  registration on new data, not re-analysis of this holdout.
- A failed primary cannot be rescued by any secondary,
  subgroup, or alternative outcome definition.

### What this discriminates

Whether appeal-and-remand correction carries signal about
decision-maker extremity beyond custody, presence and
representation — the contestability door as a measurable
correction channel — or whether correction is explained by
case mix alone. It does not observe capture, gatekeeper
identity, or final relief.

## Family B: Brake — mismatch-conditioned benefit prediction

### Current state

The Brake bridge passes on the pinned Granados Hog1 dataset:
peak gain 0.776 nucLoc units under 0.4 M NaCl, adaptation
half-time 12.9 min after peak, late excess 4.3% of gain,
rich-to-rich and non-cognate controls flat at about 1% of
cognate gain, dose response monotone across 0.1–0.4 M.
Study 106 independently passes the bridge on derived
per-cell baseline normalisation. Simulation makes Brake
benefit conditional: it paid in 3 of 6 integrated variations,
at higher mismatch cost. No Brake prediction has been
registered or run. This family registers one.

### Gate

Before outcomes: identify and pin a dataset (deposited or
newly collected under this registration) containing, in the
same experiments, (i) a Brake response time series from which
gain, delay to half-peak, and adaptation half-time are
estimable per experiment, and (ii) a downstream recovery
outcome (growth-rate recovery, viability, or equivalent
pre-registered outcome) under repeated or sustained osmotic
challenge. Minimum three biological replicates per condition;
cells within an experiment are not replicates. If no dataset
meeting (i) and (ii) with replicates is obtained, this family
waits at the gate and no prediction is claimed from bridge
data alone.

### Registered prediction

Mismatch is defined before outcomes as challenge load:
pulse amplitude multiplied by pulse frequency (or, for
sustained challenge, amplitude multiplied by duration),
split into high-mismatch and low-mismatch strata by a
threshold fixed from the design, not from outcomes.

- **Primary:** the interaction. Faster adaptation (shorter
  half-time) predicts better recovery in the high-mismatch
  stratum, and this association is stronger than in the
  low-mismatch stratum. Estimand: difference between strata
  in the standardised adaptation-speed coefficient in a
  recovery regression, experiment as unit, replicate-clustered
  standard error, one-sided in the registered direction.
  Effect floor: standardised interaction coefficient at
  least 0.20.
- **Simpler competitors:** peak gain alone, and challenge
  dose alone, each without adaptation speed. The primary
  must improve held-out recovery prediction (log-loss or
  squared error, as registered for the outcome type) over
  both competitors in the high-mismatch stratum.
- **Controls:** rich-to-rich / no-step condition must show
  no adaptation-recovery association; non-cognate stress
  response must not predict osmotic recovery. A control
  association as large as the primary voids the Brake
  reading.
- Holm across the primary interaction and the two competitor
  improvement tests at family alpha 0.01.

### Falsification

- No benefit at high mismatch falsifies even conditional
  Brake benefit in this substrate; Brake then remains a
  measured response with no demonstrated payoff, matching
  the simulation variations where it did not pay.
- Equal benefit at low mismatch falsifies the simulation
  conditionality; the conditional claim is withdrawn and any
  unconditional claim needs its own fresh registration.
- Benefit predicted by peak gain alone as well as by
  adaptation speed bounds the claim to response magnitude,
  not regulation dynamics.

### What this discriminates

Whether regulation dynamics — gain, delay, adaptation — pay
for themselves exactly where mismatch is costly, as the
conditional simulation signature requires, or whether the
bridge quantities are measurable but functionally inert.

## Family C: Memory — calibration gate, then dwell bridge only

### Current state

Gap-decay passes: re-induction T50 rises with glucose gap,
Spearman rho 0.89, slope +0.040 h of lag per gap-hour, Holm
passing; by 20–24 h dwell is largely exhausted. The
short-gap versus never-primed contrast fails Holm 0.01
(adjusted p = 0.019) on small control n. Separately, the
exact per-cell molecule-threshold lag in the Study 106 design
is not derivable from pinned Julou data: fluorescence is in
arbitrary units with no counts-per-molecule calibration, and
no deposited lineage series through division exists. No proxy
was substituted. Integrated memory benefit is withdrawn
(0 of 6 variations) and the dwell-by-memory market prediction
is falsified. This family is a bridge test only.

### Gate

Before any lag outcome: obtain either (i) a verified
fluorescence-to-molecule calibration for the pinned assay, or
(ii) deposited exact lag data with lineage through division.
Genealogy reconstruction, if used, must first be validated
against the published first-exposure lag distribution:
registered tolerance is median within 10% and a two-sample
KS statistic below 0.15 on first exposure, where ground truth
is published. If calibration and validation cannot both be
met, the family waits; no threshold proxy in arbitrary units
will be renamed as molecules.

### Registered bridge test

Fresh experiments, experiment-phase as unit (cells divide and
exit lanes). Sample size fixed by a power calculation from
Gate 3 T50 variance, recorded before outcomes, with a minimum
of eight short-gap and eight never-primed experiment-phases
so the failed contrast is retested at adequate n rather than
re-argued at n = 4.

- **Primary 1:** slope of re-induction T50 against glucose
  gap is positive; effect floor +0.02 h per gap-hour (half
  the Gate 3 slope), permutation test over experiment-phases.
- **Primary 2:** short-gap (≤12 h) median T50 is below
  never-primed median T50; effect floor 0.25 h.
- **Controls:** first-induction T50 reported beside
  never-primed; threshold sensitivity at the registered
  alternative thresholds must preserve ordering.
- Holm across the two primaries at family alpha 0.01.

### Falsification and label discipline

Failure of Primary 1 bounds dwell-decay to the Gate 3 dataset.
Failure of Primary 2 at adequate n closes the short-gap
priming-advantage reading in this system. Success on both
establishes dwell measurement only. It does not rescue
integrated memory benefit, does not revive the falsified
dwell-by-memory prediction, and licenses no benefit language
without a separate fresh benefit registration.

## Family D: Skin — replicated negative-control equivalence

### Current state

Porin/channel deletions reduce influx slope ratios to 0.51
(ompF), 0.42 (ompC) and 0.33 (kch), all Holm passing, with
the simpler late-level competitor agreeing in ordering and
size. The tolC efflux negative control departs from unity:
slope ratio 0.84, CI [0.76, 0.97], in a single replicate
pairing, while its late-level ratio is 0.97. Under the
registered rule the influx reading is not voided, because
porin departures (49–58%) are three to four times the control
departure, but control exactness is PARTIAL and replicate
heterogeneity is large. Absolute flux in molecules per cell
per second still needs calibration the source does not supply.

### Gate

Before outcomes: at least three biological replicates for WT,
each porin/channel deletion, and the tolC control, analysed
replicate-stratified; no strain compared against WT from a
different replicate. If only single-replicate control data
exist, the family waits rather than re-testing equivalence on
the same pairing that produced 0.84.

### Registered bridge test

- **Primary 1 (separation):** each porin/channel slope ratio
  below 0.65 with Holm-adjusted Mann–Whitney p passing at
  family alpha 0.01 across the strain comparisons.
- **Primary 2 (control equivalence):** tolC slope ratio
  equivalent to 1 within the band [0.80, 1.25] by two
  one-sided tests at the family alpha, replicate-stratified
  bootstrap CI inside the band.
- **Simpler competitor:** late-level ratio reported beside
  every slope ratio; ordering disagreement between slope and
  late-level readings bounds the influx interpretation.
- **Falsification rule, unchanged:** a control departure at
  the size of the porin effects voids the influx reading.
  A control ratio outside [0.80, 1.25] but far smaller than
  porin departures keeps the PARTIAL label; it does not
  upgrade to direct measurement by assertion.

### What this discriminates

Whether boundary separation is a direct influx measurement
with an exact negative control, or a separation whose control
leaks at the 16% level. Success upgrades Skin from partial
control exactness to direct boundary measurement. Absolute
flux remains a separate calibration gate and is not claimed.

## Family E: Watcher — unit-level onset latency and persistence

### Current state

Aggregated 10-min slices show persistence separation:
AUC ratios ΔrecFO 2.84, ΔrecO 1.73, ΔrecB 0.51, all Holm
passing; ΔrecF 0.93 and ΔrecJ 1.02 null, and those nulls
stand. Pre-UV pooled rate 0.011 foci/cell: the monitor sits
near zero before damage. Onset is bounded by 10-min sampling;
no per-cell latency is claimed. Securities audit-lag results
(Studies 101, 105) support a related institutional
measurement and do not complete the biological latency assay.

### Gate

Before outcomes: obtain the pinned per-cell archive (or
equivalent deposited data) with per-cell foci time series,
genotype, experiment/replicate identity, and pre-damage
frames. If only aggregated slices are available, the family
waits; slice onset will not be renamed as latency.

### Registered bridge test

Unit: cell, nested in experiment; inference clustered by
experiment, with experiment-level summaries reported beside
cell-level estimates.

- **Primary 1 (latency):** median per-cell onset latency
  (first frame at or above the registered foci threshold,
  sustained two frames) is shorter in ΔrecO and ΔrecFO than
  WT, and not shorter in ΔrecB; effect floor 5 min median
  difference, i.e. below the previous 10-min slice bound.
- **Primary 2 (persistence):** per-cell persistence AUC
  ratios replicate the slice ordering: ΔrecFO and ΔrecO
  above 1.3, ΔrecB below 0.75.
- **Nulls as registered predictions:** ΔrecF and ΔrecJ
  latency and AUC equivalent to WT within ±20% bands.
  A large ΔrecF or ΔrecJ effect falsifies mutant specificity
  as currently understood and bounds the claim accordingly.
- **Controls:** pre-damage foci rate near zero in every
  genotype (registered bound: pooled rate below 0.05
  foci/cell); shuffled genotype labels within experiment as
  empirical null.
- Holm across the five genotype-versus-WT tests within each
  primary at family alpha 0.01.

### What this discriminates

Whether Watcher is a unit-level detection-and-persistence
assay with mutant specificity, or only an aggregate
persistence separation. Replicated nulls for ΔrecF/ΔrecJ are
a successful registered prediction, not a failure to be
explained away.

## Priority order and stop rules

1. **EOIR gate decision first.** It is the only preserved
   prediction holdout and the highest-value gap: a retained
   simulation mechanism with no real-data prediction result.
   Record gate (a) or (b), then run the unchanged holdout
   once. Do not spend it under ambiguity.
2. **Brake dataset gate, then prediction.** Registering is
   done here; the work is obtaining replicated data with both
   dynamics and recovery outcome. No outcome, no claim.
3. **Skin control replication and Watcher per-cell archive**
   in parallel: both are bridge upgrades with clear pass,
   partial, and void outcomes.
4. **Memory calibration gate.** Slowest, because it depends
   on calibration or new deposited data. Dwell language stays
   at bridge level until then, and benefit language stays
   withdrawn regardless.

Stop rules: a family that fails its primary at the registered
alpha and floor is closed or bounded as stated, not
re-specified. A family blocked at its gate for two successive
data-acquisition attempts is reported as blocked with the
attempts logged, and effort moves to the next family.
Programme-level term unchanged: if forced-mapping predictions
fail at the hand-mapped rate across domains, the architecture
claim is withdrawn to "sufficient design pattern".

## What the five results together would mean

- EOIR support plus Brake conditional benefit would give the
  programme its first real-data prediction results for
  contestability and regulation, the two mechanisms simulation
  retains most strongly, each bounded to its substrate.
- EOIR failure plus Brake failure would bound both mechanisms
  to simulation and force the architecture claim down toward
  design pattern, whatever the bridges show.
- Skin equivalence and Watcher latency success would complete
  direct measurement of boundary and monitoring quantities;
  failure keeps them partial and aggregate respectively.
- Memory success remains measurement of dwell only. The
  withdrawn benefit claim needs a new mechanism and a new
  registration, not a better bridge.

No combination of these five results establishes exactly five
separate organs, a joint economic model, consciousness, or a
general ownership-versus-debt ranking. Those claims stand or
fall on other tests, and this registration does not move them.
