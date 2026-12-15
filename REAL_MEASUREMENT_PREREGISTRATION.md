# Preregistration: Real Measurement Validation, Tracks A and B

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: draft registration, written after data pinning and
bridge validation (DATASETS_PINNED.md,
BRIDGE_VALIDATION_RESULTS.md) and before any outcome
prediction is run on the pinned data. It becomes binding
when its hash is recorded with the analysis code before
outcome data are examined. Deviations are logged, not
silently absorbed.

## Three claims, kept separate

1. **Theorem.** Settled by proof in the formal programme,
   with PROVED, PARTIAL, OPEN, and NEGATIVE labels. No
   result here changes a theorem label.
2. **Bridge.** A measurable quantity is the mechanism, in
   stated units, under a stated procedure. Settled by
   dose-response, manipulation checks independent of the
   outcome, specificity, and invariance. Passed so far:
   selective impairment in Keio fitness data; filing lag in
   SEC records (form-conditioned). Failed so far: the SEC
   in-quarter `prevrpt` flag as a correction measure.
3. **Prediction.** With the bridge frozen, held-out real
   behaviour matches the model better than named simpler
   models. No prediction claim is made for a mechanism
   whose bridge has not passed in the same domain.

The falsified dwell-by-memory prediction on public fund
prices stands. The withdrawn integrated memory-benefit and
reflexive positive-feedback benefit claims are not
re-registered here. Brake is registered as conditional.
Memory gets one retest only in regime-identity-with-
forgetting form under the controlled protocol, if that
protocol is run.

## Track A primary family

Substrate for the observational part: Keio fitness tables
pinned in DATASETS_PINNED.md (158 kept experiment columns
after the mandatory sucrose/D-mannitol exclusion; 3,789
genes). Substrate for Skin, Spotlight, Brake, Watcher, and
Memory: the controlled pulse protocol, which is not yet run
and whose quantities do not exist in public tables. No
Track A organ prediction is registered on fitness data
alone.

Primary predictions (one family, Holm correction within the
family at family alpha 0.01):

- **A-P1, source switch (selective impairment).** For carbon
  and nitrogen source conditions, a gene's selective
  impairment in the source condition (fitness minus gene
  median fitness, log2 units) predicts its impairment in a
  held-out replicate or held-out condition of the same
  source class better than the gene's median fitness alone.
  Simpler competitor registered first: median (total)
  fitness. Negative control: Time0 columns, where selective
  impairment must not predict. Failure term: held-out
  improvement in correlation over the simpler model below
  0.05, or the Time0 control matching the true assignment.
- **A-P2, osmotic/stress specificity.** Under stress-group
  conditions, selective impairment predicts held-out stress
  impairment better than median fitness, with the same
  competitor, control, and failure term as A-P1. This tests
  specificity of the bridge, not Skin influx, and is
  labelled as such.
- **A-P3 to A-P6 (protocol only, not yet runnable).**
  Osmotic step against measured selective permeability;
  delayed-feedback overshoot at the stability boundary
  computed from measured gain and delay, with no Brake
  benefit predicted below the registered mismatch cost;
  planted-drift correction within the registered latency
  bound, removed by monitor removal at equal budget;
  priming lag shortening decaying with dwell at the fitted
  identity-memory timescale. Each requires its manipulation
  check to pass before its outcome is examined. If the
  protocol is not run, these remain untested, not supported.

Holdout: by condition class and replicate, never by random
gene rows. One replicate of each paired condition and all
conditions of one source class are held out, evaluated once
for the family. Yeast data, if pinned before analysis, are
a cross-species holdout only.

Controls: Time0 negative control; shuffled condition labels
within group (must do worse than true labels); shuffled
gene identity (must destroy prediction). Equal budget: total
generations (`Total.Generations`) and starting density
(`StartOD`) are conditioned on, so more growth is not
confounded with more mechanism.

Power: replicate correlation median 0.94 and replicate
difference standard deviation median 0.276 log2 units are
the measured noise floor. At alpha 0.01 and 80% power, a
paired mean shift of 0.3 log2 units needs 37 independent
condition-replicate units per group at standardised effect
0.8, 94 at 0.5, 260 at 0.3; a correlation of 0.2 needs
288 independent units, 0.1 needs 1,164. Gene counts are not
independent units for condition claims and are not used as
design n. An underpowered null is reported as
uninformative.

## Track B primary family

Substrate pinned: SEC Financial Statement Data Sets
(2025Q2 analysed for bridge quantities; the prediction
design pools quarters with cross-quarter linkage by `cik`
and `period` to amended forms, with `num.txt` gap sizes).
HMDA and FFIEC substrates are pinned as sources but not yet
downloaded; nested-reporting predictions register only
after the exact filtered request, file hash, and columns
are recorded. Contestability and payment-contingency
predictions are not registered on aggregate or one-sided
public data; they wait for unit records with the required
contrast.

Primary predictions (one family, Holm correction within the
family at family alpha 0.01):

- **B-P1, audit lag and correction.** Among 10-K and 10-Q
  submissions (form-conditioned, registrant-clustered),
  filing lag in days predicts subsequent amendment of the
  same registrant-period within 24 months, and correction
  latency after the original filing predicts the size of
  the numeric revision (absolute change in the amended
  face-financial values, scaled by the original value)
  better than lag alone. Simpler competitors registered
  first: submission volume and registrant size proxy
  (`afs` filer status and form) without lag. Negative
  control: submissions of a form class with no amendment
  route in the window, matched on form and period, where
  lag must not predict a correction that cannot occur.
  Failure terms: lag adds less than 0.02 to held-out AUC
  over the simpler model, or correction latency does not
  improve held-out revision-size prediction over lag alone,
  or the negative control shows the same association.
- **B-P2, nested reporting geometry (conditional on HMDA or
  FFIEC pinning).** Aggregation through an upper layer
  (institution, county, MSA/MD) predicts denial or distress
  response better than flat unit reporting only where the
  signal is global, sparse at unit level, or divided across
  units; where the signal is local, flat matches or beats
  nested. The crossover is the prediction. Shuffled layer
  assignment with the same reports must do worse than true
  grouping, or locality is not established. Failure term:
  no crossover, or shuffled grouping matching true grouping.
- **Not registered:** contestability under capture and
  payment contingency under common shocks, for the
  granularity and contrast reasons stated in
  DATASETS_PINNED.md. Registering them on aggregate data
  would repeat the hand-mapping failure. Reflexive feedback
  is registered as a sign test only if a strength measure
  from contract or broadcast terms, not outcomes, is pinned;
  no benefit claim is registered.

Holdout: by time and registrant. Quarters after the bridge
quarter and registrants not used for bridge estimation are
held out, evaluated once for the family. No random-row
split.

Controls: shuffled registrant-period linkage (must destroy
the correction association); form-matched no-amendment-route
negative control; volume/size simpler model first. Equal
budget: audit and reporting cost proxies are conditioned
where available; where they are not, that absence is stated
as a limitation rather than assumed away.

Power: 6,081 registrants in one quarter give a correlation
floor of r = 0.044 at alpha 0.01 and 80% power. A
correction-rate contrast of 5% versus 7% needs about 3,289
registrants per group; 5% versus 6% needs about 12,139 per
group. The design therefore pools at least eight quarters
for B-P1 and reports the achieved registrant count and
cluster structure before outcomes are examined. Filing
counts are never used as n.

## Multiplicity, reporting, and falsification

- One primary family per track, Holm-corrected at family
  alpha 0.01. Secondary results are exploratory and cannot
  promote a failed primary.
- Measurement error propagates: bridge estimates enter
  predictions with their standard errors, not as exact
  constants.
- Calibration defects (ceiling, floor, capped outcomes,
  absorbing states) are reported as defects. A corrected
  design is a new registration on fresh data.
- Results publish in the same place at the same prominence
  whether they confirm or falsify.
- Programme-level term: if forced-mapping predictions in
  Track A fail at the rate hand-mapped predictions failed
  before, the architecture claim is withdrawn to
  "sufficient design pattern" and stated that way
  thereafter. Bridge failures are assigned to measurement;
  prediction failures at registered size withdraw the
  corresponding benefit claim in that domain.

## Sequence from here

0. Record this registration's hash with the analysis code.
1. SEC cross-quarter linkage and `num.txt` gap construction,
   bridge checks only, then freeze.
2. HMDA filtered pull or FFIEC bulk file: exact request,
   hash, columns; then register B-P2 concretely.
3. Controlled bacterial protocol for Skin, Spotlight,
   Brake, Watcher, and the single Memory retest, or state
   plainly that Track A organ bridges remain untested.
4. Evaluate each family's holdout once. Publish either way.
