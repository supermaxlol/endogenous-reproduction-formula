# Real Measurement, Better Data: Preregistration for the Prediction Stage

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: registration before outcome analysis. Bridge quantities
in REAL_MEASUREMENT_BETTER_DATA.md were computed first, as the
design requires: a prediction claim begins only where a bridge
has passed in the same domain. The outcome estimands below have
not been run. No result is claimed in this document. If a gate
below fails, the corresponding family does not run and the
failure is assigned to measurement, not reinterpreted.

Rules that do not move, all families: Holm correction within
family at family alpha 0.01; holdout evaluated once; simpler
model named in advance and reported beside every estimate;
negative and shuffled controls reported with the primary, not
after it; net costing where a cost exists; no tuning after the
first outcome run; a failed primary is reported failed and
cannot be rescued by a secondary.

## Family 1: Contestability (EOIR unit records)

Data gate before outcomes: re-pull the primary EOIR archive,
reconcile row counts against the mirror extract used for the
bridge, and extract representation, charges, and applications.
If reconciliation fails materially, the family waits.

Primary estimand: within appealable removal proceedings
completed before 2020 (censoring bound from the bridge),
correction on appeal (remand or sustain of appeal) as a
function of residualised immigration-judge extremity, where
extremity is the judge's adverse-decision rate residualised on
court, year, custody, presence, nationality, language, and
representation, estimated on a training split and applied to a
held-out split. Registered direction: more extreme judges'
adverse decisions are corrected at a higher rate, because
contestability bites where the gatekeeper deviates.

Simpler competitor: correction predicted by custody, presence,
and representation alone, with no judge term. The judge term
must add held-out predictive value beyond it (registered
threshold: held-out log-loss improvement with Holm-adjusted
significance), or the contestability reading fails in this
domain.

Controls: shuffled judge labels within court and year (must
show no extremity effect); favourable decisions appealed by
the government as a specificity arm, reported separately and
not pooled; the no-appeal fear-review classes used only for
the route contrast on downstream outcomes with case-mix
matching, never for appeal rate itself, which is true by rule.

Falsification: no held-out judge-extremity effect beyond the
simpler competitor, or an equal effect under shuffled labels,
closes the capture-proxy reading here. Capture itself is not
observed in this source; extremity is a labelled proxy, and no
result will be stated as measuring capture directly. Remand is
correction of process, not final relief, and will not be
stated as a win rate.

## Family 2: Payment contingency (ICRISAT VDSA tenancy)

Data gate before outcomes: merge the cultivation input module
for cost-sharing and input margins; count same-subplot contract
switching; characterise the 9.7 percent village-merge unmatched
share. East India is excluded in advance: its recorded rent
failed the bridge as post-harvest transfer. SAT India only.

Primary estimand: log retained income per acre on share
contract interacted with the centred leave-one-out
village-year common shock, with fixed-rent plots as comparator,
reweighted within year-season strata to a common mean payment
(matched-mean procedure and effective sample size reported as
part of the estimand). Registered direction from the
simulation signature: retained income under share contracts
falls less in common bad shocks than under fixed rent at the
same mean payment. Companion: residual variance of retained
income by contract type within village-year, the idiosyncratic
insulation leg.

Simpler competitors: contract main effect with no interaction;
village-year mean output alone. The interaction must survive
both. Holdout: villages split once, stratified by state, the
interaction estimated on training villages and evaluated on
held-out villages.

Controls: owned plots as the no-contract arm (payment
covariation must stay at fixed-rent level, as in the bridge);
shuffled contract labels within village-year-season (must show
no interaction); rainfall shock proxy as cross-check beside
the leave-one-out output proxy, disagreement reported.

Falsification: interaction zero or wrong-signed on held-out
villages at the registered alpha closes the common-shock
payment-contingency claim in this domain. Selection into
contract, Marshallian input margins, and unrecorded
cost-sharing are named confounds; no result will be stated as
general superiority of either contract form. Power limit
registered in advance: this design is powered for large
interactions only, roughly 0.15 to 0.30 log points per unit
shock after clustering, not small ones.

## Family 3: Organ quantities (direct assays)

Data gates before outcomes: Brake time series downloaded from
the pinned Edinburgh DataShare deposit (or the pinned Dryad
chemotaxis archive) and its bridge run: peak gain, adaptation
half-time, rich-to-rich control flatness. Until that bridge
passes, no Brake prediction is registered or run. Spotlight
replicate reliability requires the publisher workbook or
PRIDE PXD000498; condition-mean weights alone support no
reliability claim.

Registered bridge-to-prediction steps, each its own sub-family
with Holm correction inside it:

- Skin: influx slope ratio by porin genotype against the
  efflux-deletion negative control, which must remain near
  one. Falsification: control ratio departing from one at the
  size of the porin effects voids the influx reading.
- Spotlight: allocation reallocation distance between
  conditions against a shuffled protein-label control;
  translation-block share against growth condition. No claim
  from condition means about replicate noise.
- Watcher: foci onset slice and persistence area by repair
  genotype against the pre-damage near-zero control; fine
  latency only from the pinned per-cell archive, not from
  aggregated slices.
- Memory: per-cell re-induction lag distribution as a
  function of glucose gap duration, against never-primed
  controls, from the 3-minute frames. Registered direction:
  priming advantage decays with gap. This is a measurement
  of dwell in this system only. It does not rescue the
  withdrawn integrated memory-benefit claim or the falsified
  dwell-by-memory market result, whatever it shows.

Programme-level term, unchanged: if forced-mapping predictions
fail at the hand-mapped rate across domains, the architecture
claim is withdrawn to "sufficient design pattern". Better
measurement raises the standard the claims must meet; it does
not lower it.
