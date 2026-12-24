# Preregistration 101: SEC Cross-Quarter Amendment Linkage and Filing Lag

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: written and hashed before any outcome in this study
(amendment linkage, amendment rate, correction latency, or
numeric revision size for the cohort below) is examined.
Prior bridge facts already known and not re-used as outcomes:
in SEC Financial Statement Data Sets 2025Q2 `sub.txt`, the
supplied `prevrpt` flag equals 1 for 1 of 7,009 submissions,
median filing lag (`filed` minus `period`) is 42 days
overall, 38 days for 10-Q and 100.5 days for 10-K. This study
is the cross-quarter linkage registered as B-P1 in
`PREREGISTRATION_REAL_MEASUREMENT.md`, narrowed to the exact
cohort, window, models, and failure terms below. Deviations,
if any, are logged in the results document, not absorbed.

## Claims kept separate

1. **Theorem.** Nothing here changes any theorem label.
2. **Bridge.** Filing lag in days is a measurable reporting /
   audit-delay quantity only when conditioned on form, because
   lag partly encodes the reporting regime and statutory
   deadlines. An amended form (10-K/A, 10-Q/A) linked by
   registrant and period is a measurable *amendment* event.
   It is not, without further classification, proof of an
   accounting error, a restatement, or a correction of face
   financials: amendments also add exhibits, Part III
   information, certifications, and other material. The
   numeric-revision analysis below is the check on whether
   linked amendments actually change face-financial values.
3. **Prediction (B-P1, first clause).** Form-conditioned
   filing lag predicts subsequent amendment of the same
   registrant-period within 24 months, beyond a simpler
   model, on held-out registrants. The second clause of
   B-P1 (correction latency predicts numeric revision size
   better than lag alone) is tested secondarily on linked
   pairs if `num.txt` extraction is feasible as specified;
   if it is not, the blocker is stated precisely and no
   gap-size claim is made.

## Data source and extraction

- Source: U.S. Securities and Exchange Commission,
  Financial Statement Data Sets, quarterly archives at
  `https://www.sec.gov/files/dera/data/financial-statement-data-sets/{YYYY}q{Q}.zip`
  for 2023q1, 2023q2, 2023q3, 2023q4, 2024q1, 2024q2, 2024q3,
  2024q4, 2025q1, 2025q2. The 2025q2 archive is already held
  locally from the bridge round; the other nine are obtained
  in this study.
- Extraction method, fixed in advance: HTTP range requests
  against each archive to read the zip central directory and
  then only the compressed byte range of the `sub.txt`
  member (and, for the secondary analysis, the `num.txt`
  member), decompressing that member alone. Whole archives
  are not retained. For every quarter the URL, archive size
  if returned by the server, bytes actually transferred,
  extracted member byte size, row count, and SHA-256 of the
  extracted member are recorded in the results.
- Scripted access stays far below the SEC limit of 10
  requests per second, with a descriptive User-Agent.
- Only `sub.txt` columns `adsh`, `cik`, `afs`, `form`,
  `period`, `filed`, `prevrpt`, `nciks` are used for the
  primary analysis. `num.txt` columns `adsh`, `tag`,
  `version`, `ddate`, `qtrs`, `uom`, `coreg`, `value` are
  used for the secondary analysis.

## Cohort (exact)

- **Cohort quarters:** original submissions appearing in the
  2023Q1 and 2023Q2 `sub.txt` files.
- **Forms:** `form` exactly `10-K` or `10-Q`. No other form
  enters the cohort; 20-F and all amended forms are excluded
  from the cohort (amended forms are outcomes, not originals).
- **Unit:** one row per (`cik`, `period`, `form`). If the
  same unit appears more than once in the cohort quarters,
  the earliest `filed` submission is the original and later
  duplicates are dropped and counted.
- **Exclusions, applied before outcomes are examined and
  counted:** missing or unparseable `period` or `filed`;
  filing lag (`filed` minus `period`, in days) below 0 or
  above 365 days. No exclusion based on `afs`, registrant
  size, industry, or outcome.
- **Follow-up quarters:** amendment submissions appearing in
  `sub.txt` for 2023Q1 through 2025Q2 inclusive (ten
  quarters). Cohort originals are filed no later than
  30 June 2023 by construction of the quarterly files, so a
  730-day window from any original filing date closes no
  later than 29 June 2025, inside 2025Q2: follow-up is
  complete for every cohort unit, with no censoring
  adjustment needed. This completeness claim is checked
  against the maximum cohort `filed` date and reported.

## Outcome and linkage (exact)

- **Amendment linkage:** a submission in the follow-up
  quarters with `form` exactly `10-K/A` (for a 10-K original)
  or `10-Q/A` (for a 10-Q original), the same `cik`, the
  same `period`, and `filed` strictly after the original's
  `filed` date. Linkage is by `cik` + `period` + amended
  form, as registered; `adsh` is not shared between original
  and amendment and cannot be the link key.
- **Primary outcome:** binary indicator that at least one
  linked amendment is filed within 730 days after the
  original's `filed` date (24 months). Amendments after
  730 days do not count toward the primary outcome and are
  reported separately if any exist in the window.
- **Correction latency:** for units with a linked amendment
  within 730 days, days from original `filed` to the first
  linked amendment's `filed`. Reported as a distribution
  (median, quartiles, 90th percentile, mean), pooled and by
  form. Number of linked amendments per amended unit is
  also reported.
- **Linkage rate:** share of cohort units with the primary
  outcome, pooled and by form and cohort quarter. This is a
  bridge quantity (does cross-quarter linkage recover a
  non-degenerate correction record where `prevrpt` failed?),
  reported before any prediction result.

## Predictor and simpler competitor

- **Predictor:** filing lag in days, standardised within
  form using training-set mean and standard deviation of lag
  for that form (form-conditioned lag, one feature). The
  registered direction is positive: longer lag signals a
  harder close / audit and predicts higher amendment
  probability. A negative estimated direction counts against
  the prediction even if discrimination improves.
- **Simpler competitor, registered first:** logistic
  regression on `afs` filer-status category (one-hot, missing
  as its own category, categories with fewer than 50 training
  rows collapsed into "other"), form (10-K vs 10-Q), and
  submission volume, defined as log(1 + number of submissions
  by the same `cik` across all forms in the 2023Q1 and 2023Q2
  `sub.txt` files). No lag term.
- **Full model:** the simpler competitor plus form-conditioned
  lag (one added feature). No interactions, no splines, no
  variable selection in the primary analysis. Any richer lag
  functional form (log lag, lag quartiles, form-specific lag
  slopes) is secondary and labelled exploratory.
- **Estimation:** unpenalised logistic regression by maximum
  likelihood. Registrant clustering is handled in inference
  (below), not by dropping repeat registrants: a registrant
  may contribute several cohort units (for example a 10-K and
  a 10-Q, or two 10-Q periods).

## Holdout (exact)

- **Primary holdout, by registrant:** cohort registrants are
  split deterministically by SHA-256 of the decimal `cik`
  string: first byte even = training, odd = holdout. All
  units of a registrant fall on the same side; no registrant
  appears in both. Models are fitted on training registrants
  only and evaluated once on holdout registrants.
- **Secondary holdout, by time:** fit on 2023Q1 cohort units,
  evaluate on 2023Q2 cohort units. Registrant overlap between
  quarters is expected and is stated; this split checks
  temporal transport, not registrant independence, and cannot
  promote a failed primary.
- No random-row split is used anywhere.

## Primary test, inference, multiplicity

- **Primary statistic:** difference in held-out AUC between
  the full model and the simpler competitor on the primary
  (registrant) holdout, pooled across forms.
- **Failure term (registered in B-P1, binding):** if lag adds
  less than 0.02 to held-out AUC over the simpler model, the
  prediction fails at registered size, whatever the p-value.
  A statistically detectable improvement below 0.02 is
  reported as detectable but below the registered size, not
  as support.
- **Inference:** cluster bootstrap by `cik` on the holdout
  set (2,000 resamples of registrants with replacement, all
  their units included; seed 101) for the AUC difference,
  pooled and by form; percentile 95% and 99% intervals and a
  two-sided bootstrap p-value. The lag coefficient's
  cluster-robust (registrant-clustered sandwich) standard
  error and two-sided p-value are computed on the training
  fit, with the sign checked against the registered positive
  direction.
- **Multiplicity:** one primary family of four tests —
  (1) pooled held-out AUC difference, (2) 10-K held-out AUC
  difference, (3) 10-Q held-out AUC difference, (4) lag
  coefficient (cluster-robust) — Holm-corrected at family
  alpha 0.01. Secondary and exploratory analyses (time
  holdout, alternative lag forms, latency and gap analyses)
  are outside the family, labelled as such, and cannot
  promote a failed primary.
- **Form strata:** amendment rate, lag distribution, simpler
  and full AUC, and AUC difference reported separately for
  10-K and 10-Q on the holdout, because lag means different
  things under the two regimes.

## Controls

- **Shuffled linkage control:** `cik` labels of amendment
  submissions in the follow-up quarters are permuted (999
  permutations, seed 101), preserving each amendment's form,
  period, and filed date, and the linkage and primary outcome
  are recomputed against the unshuffled cohort. True linkage
  rate must sit far above the shuffled distribution; if
  shuffled linkage recovers a comparable rate, the linkage
  is an artefact of period/form density, not registrant
  identity, and the bridge fails.
- **Shuffled lag control:** within-form permutation of lag on
  the holdout set (999 permutations) gives the null
  distribution of the AUC difference when lag carries no
  unit-level information; reported alongside the bootstrap.
- The registered form-matched no-amendment-route negative
  control from B-P1 is not constructible inside this dataset
  for 10-K/10-Q (both forms have an amendment route, and
  forms without one are outside the Financial Statement Data
  Sets' face-financial coverage). It is recorded as not run,
  with that reason, rather than replaced by a looser control.

## Secondary analysis: numeric revision size (num.txt)

Attempted only by the same range-extraction route, member by
member, streaming each quarter's `num.txt` and retaining only
rows whose `adsh` belongs to a linked original or its first
linked amendment. Feasibility is judged on transfer size and
parse time actually encountered; if extraction of the needed
quarters is not feasible in this study, the exact blocker
(member sizes, bytes, failure) is stated and no gap-size
number is reported.

If run, definitions are fixed now:

- For each linked pair (original, first amendment), numeric
  rows are matched on (`tag`, `version`, `ddate`, `qtrs`,
  `uom`, `coreg`) with non-missing `value` on both sides.
- Pair gap size: median over matched rows with
  |original value| >= 1 of |amended - original| /
  max(|original|, 1), plus the share of matched rows whose
  value changed at all, and the count of matched rows.
  Pairs with fewer than 10 matched rows are reported as
  unmeasurable, not as zero gap.
- Test (secondary, outside the Holm family): Spearman
  correlation of correction latency with pair gap size, and
  held-out (registrant split as above, restricted to linked
  pairs) R-squared for log(1 + gap size) from latency alone
  versus lag alone versus both. Registered direction from
  B-P1: latency predicts revision size better than lag alone.
  Failure term: latency does not beat lag alone on held-out
  R-squared, or the latency-gap association is zero or
  negative. The fraction of linked amendments with no matched
  numeric change is itself a calibration result about what
  "amendment" measures and is reported prominently.

## Calibration defects and limitations, stated in advance

- Amendment is not synonymous with error correction (see
  Bridge above). The primary outcome therefore measures
  amendment propensity; only the secondary numeric analysis
  speaks to revision of reported values.
- The Financial Statement Data Sets contain submissions with
  XBRL face financials. An amendment filed without XBRL face
  financials, or an original outside the sets, is invisible
  here. Linkage rates are therefore lower bounds on EDGAR
  amendment rates, and any differential invisibility by lag
  would bias the prediction in an unknown direction.
- Lag is confounded by fiscal calendar, filer-status
  deadlines (partly conditioned via `afs` and form), industry,
  and registrant complexity, none fully observed in `sub.txt`.
  The simpler competitor conditions on what the file offers;
  residual confounding is a stated limitation, not assumed
  away. Audit and reporting cost proxies are absent from
  `sub.txt`.
- Period matching assumes the amendment carries the original
  period end date. Amendments restating a period under a
  changed period date will not link; the shuffled control and
  the count of unlinked amendments in follow-up quarters
  bound how much amendment activity the linkage misses.
- Ceiling/floor: amendment is a low-base-rate binary outcome;
  AUC differences are compressed at low prevalence, which is
  part of why the 0.02 failure term is binding rather than
  decorative.

## Reporting

Results are written to `EMPIRICAL_RESULTS_101.md` whether they
confirm or falsify, with: extraction log (URLs, bytes, hashes),
cohort flow (rows in, exclusions, duplicates, final units,
registrants), linkage rate and latency distribution, control
results, simpler versus full held-out AUC pooled and by form
with cluster-bootstrap intervals, Holm-adjusted family
results, the failure-term verdict stated plainly, the
secondary gap analysis or its precise blocker, and every
deviation from this registration. Analysis code and machine-
readable results are kept with this registration.
