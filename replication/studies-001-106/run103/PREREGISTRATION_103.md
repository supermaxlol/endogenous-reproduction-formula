# Preregistration 103: Organ-Quantity Dataset Search and Keio Selective-Impairment Holdout

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: written and hashed before any Study 103 outcome
analysis. The parent registration already exists:
`PREREGISTRATION_REAL_MEASUREMENT.md` in
`empirical-design/real-measurement/` (SHA-256
`b568a97522e1b860f35d89a667b253ae3e4974482d184f6a9716a2c7a29edee7`
as recorded in that directory's `SHA256SUMS.txt`). This
document fixes the Study 103 specifics under predictions
A-P1 and A-P2 of the parent registration. It does not
replace the parent registration, and no deviation from the
parent failure terms is introduced. Metadata structure
(condition groups, replicate counts, column names) was
inspected to write an executable design; no held-out
outcome correlation was computed before this registration
was hashed.

## Part 1: organ-quantity dataset search

Question: does a downloadable public dataset measure, at
unit level in *Escherichia coli* or other bacteria, any of
the five organ quantities that were absent from the pinned
Keio fitness tables?

- Skin: membrane permeability / influx rate.
- Spotlight: resource allocation / proteome mass fractions
  under stated conditions.
- Brake: feedback gain and delay (for example chemotaxis
  adaptation kinetics, lac operon dynamics).
- Watcher: monitor / repair latency (for example SOS
  response activation latency after DNA damage).
- Memory: priming / lag-phase memory (lag duration as a
  function of prior exposure and dwell between exposures).

Rules, fixed in advance:

1. A dataset counts as measuring an organ quantity only if
   the variable is that quantity in stated units, at a
   stated unit of observation (cell, condition, compound,
   or replicate), under a stated procedure. Fitness,
   growth, or survival renamed as an organ does not count.
   Net compound accumulation, which conflates influx,
   efflux, and binding, is recorded as Skin-adjacent, not
   as Skin influx. Induction lag is recorded as Memory
   priming, not as Brake gain/delay, unless a negative-
   feedback gain and delay are separately estimable from
   the deposited variables.
2. For each candidate, verify from the source page or
   article itself: exact source, variables, units,
   granularity, sample size, and licence or access terms.
   Where a licence cannot be verified from the source, say
   so; do not assume an open licence.
3. Download and hash (SHA-256) only a dataset that passes
   rule 1 at unit level. Otherwise document the search and
   the blocker for that organ. No hand-mapping of fitness
   to organs at any point.
4. Finding a measurable organ quantity is a bridge result
   only. It registers no prediction and tests no outcome
   in this study. Any prediction on a newly pinned organ
   dataset requires its own registration before outcomes
   are examined.

## Part 2: A-P1 and A-P2 selective-impairment holdout

### Data, frozen

Pinned Keio tables in `empirical-design/real-measurement/data/`:

- `keio_fit_logratios_good.tab` (SHA-256
  `b37f038702ef0b792bdc02af9f42adf3a5838bc08513249c89983f6a7647e8fd`):
  3,789 genes by 162 experiment columns, fitness as
  normalised log2 ratio.
- `keio_expsUsed.tab` (SHA-256
  `477a61c97a511bb0bde401b6487bedda47b4105a19a7dc157782132b5c1e60f3`):
  experiment metadata, including `Group`, `short`,
  `StartOD`, and `Total.Generations`.
- `keio_fit_quality.tab` (SHA-256
  `7d4b15733d8e258628a8f71831867c2d72294b82a0afca7ad53a6a9a603336e5`):
  quality table, including Time0 `cor12` values.

Mandatory exclusion, from the source's 2021 stock warning:
sucrose and D-mannitol columns `set1IT007`, `set1IT008`,
`set1IT043`, `set1IT044` are excluded from every
computation, leaving 158 experiment columns. No other
column is excluded. Genes are used pairwise-complete per
held-out condition; a gene contributes to a condition's
correlation only if its held-out fitness and both
predictors are observed.

### Condition units and holdout

Holdout is by condition and replicate, never by random
gene rows. Gene counts are not independent units for
condition claims and are never used as design n.

A condition unit groups replicate columns of the same
condition, and near-duplicate variants that would leak the
held-out condition into training:

- Carbon source: substrate, stripping a trailing medium
  tag (` M9`, ` MOPS`) from `short`, so all glucose
  variants are one held-out unit, and likewise for
  D-galacturonic acid.
- Nitrogen source: `short` as given.
- Stress: agent, stripping the trailing concentration
  (the final numeric token and its unit) from `short`, so
  all doses of one agent are one held-out unit.

Primary endpoint for each prediction is
leave-one-condition-unit-out: every column of the held-out
unit is removed from all predictor construction, the
outcome is the gene-wise mean fitness across the held-out
unit's columns, and the procedure repeats over every unit
in the family. A-P1 pools carbon-source and nitrogen-source
units in one family; carbon-only and nitrogen-only means
are reported as descriptive secondaries and cannot promote
a failed primary. A-P2 is the stress family.

Registered secondary: replicate holdout. For condition
units with at least two columns, one column is held out in
turn, the selective predictor is built from the remaining
column(s) of the same unit, and the same competitor and
effect definition are applied. This measures replicate
reliability of selective impairment, which the bridge
round already estimated; it is reported for completeness
and cannot substitute for the primary
leave-one-condition-unit-out endpoint.

### Predictors, competitor, and effect

For held-out unit c and gene g, using training columns
only (all kept columns outside c):

- Competitor (simpler model, registered first): median
  fitness m_g, the gene's median fitness across all
  training columns.
- Selective impairment: for each same-class training
  condition unit u (same `Group` family as c; for A-P1,
  carbon and nitrogen are separate classes for predictor
  construction, so a held-out carbon unit is predicted
  from other carbon units and a held-out nitrogen unit
  from other nitrogen units), the unit's gene-wise mean
  fitness minus m_g. The selective predictor s_g is the
  mean of that quantity over same-class training units,
  each unit weighted equally regardless of replicate
  count.
- Selective model prediction: m_g + s_g, which equals the
  gene's mean fitness across same-class training units.
  This identity is stated so the comparison is transparent:
  class-mean fitness against global median fitness.
- Outcome: y_g, mean held-out fitness for unit c.

Effect for unit c: delta_c = Pearson r(m + s, y) minus
Pearson r(m, y), correlations across genes. Primary effect
for a family: mean of delta_c over held-out units, each
unit weighted equally. Also reported: mean r(m, y), mean
r(m + s, y), mean r(s, y - m) (selective component against
held-out selective impairment), and the per-unit delta
distribution (median, quartiles, fraction positive).

### Failure terms, controls, and multiplicity

Parent failure terms, unchanged: a prediction fails if
held-out improvement in correlation over the simpler model
is below 0.05, or if a negative control matches the true
assignment. Improvement at or above 0.05 with controls
behaving as registered is required to call A-P1 or A-P2
supported. A statistically significant delta below 0.05 is
a failure of the registered prediction, reported as such.

Controls:

1. Time0 negative control. The pinned fitness table
   contains no Time0 columns, so a gene-level Time0
   selective predictor cannot be constructed from the
   pinned tables; that absence is reported, not worked
   around. The registered Time0 check is therefore the
   quality-table quantity: `cor12` for Time0 rows must sit
   at zero while successful-experiment rows separate from
   it. If Time0 `cor12` does not sit at zero, the family
   result is not interpreted.
2. Shuffled condition labels. Condition-unit class labels
   are permuted within the pooled set of units used by
   A-P1 and A-P2 (carbon, nitrogen, stress), preserving
   class sizes, and both family effects are recomputed
   under the identical leave-one-unit-out procedure.
   500 permutations, fixed seed 20261215. The permutation
   p-value for a family is the fraction of permuted
   effects at or above the observed effect, with the
   standard (count + 1) / (permutations + 1) correction.
   Shuffled labels matching the true assignment (permuted
   effects routinely at or above the observed effect, or
   median permuted delta at or above 0.05) fails the
   prediction under the parent control term.
3. Shuffled gene identity is not separately run: permuting
   gene labels in the outcome destroys both correlations by
   construction and tests nothing beyond the permutation
   control above. This is a stated deviation from the
   parent control list, logged here before analysis, on
   the ground that the condition-label shuffle is the
   informative control for a condition-level claim.

Multiplicity: A-P1 and A-P2 form one primary family of
two, Holm-corrected at family alpha 0.01, applied to the
permutation p-values. Both the 0.05 effect-size term and
Holm significance at 0.01 are required for support;
neither alone suffices.

Uncertainty: bootstrap by condition unit (resample
held-out units within family with replacement, 10,000
resamples, same fixed seed), reporting the percentile
95% interval for the mean delta. Bootstrap over genes is
not used for condition claims.

Equal budget: `Total.Generations` and `StartOD` are
constant within a condition unit, so they cannot be
conditioned on inside a per-unit gene correlation. The
registered check is at unit level: correlation of delta_c
with the unit's mean `Total.Generations` and mean
`StartOD`, reported for each family. A strong association
is reported as a limitation on interpretation, not
adjusted away after the fact.

### Interpretation limits, fixed in advance

- A-P1 and A-P2 test selective-impairment specificity of
  the bridge. They do not test Skin influx, Spotlight
  allocation, Brake gain/delay, Watcher latency, or
  Memory priming, and no organ benefit claim follows from
  either outcome.
- Replicate-holdout success with
  leave-one-condition-unit-out failure means selective
  impairment is repeatable within a condition but does not
  generalise across conditions of a class at the
  registered size. That is the result, stated plainly.
- Results publish at the same prominence whether they
  confirm or falsify, per the parent registration.
