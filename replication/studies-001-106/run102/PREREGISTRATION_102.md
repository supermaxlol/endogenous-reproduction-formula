# Preregistration 102: Nested Reporting Geometry on Real HMDA Records (B-P2)

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: written and hashed before any HMDA outcome data were
downloaded for this study. Documentation and column-name
verification only had been done at registration: the HMDA Data
Browser API documentation
(https://ffiec.cfpb.gov/documentation/api/data-browser/) and the
2018-and-onward data dictionary pages. No HMDA rows, counts, or
outcome distributions for the states and years below had been
seen. Analysis code `analyze_102.py` was written before download;
its SHA-256 is
`df936784aa4d935229d2a8b90ac406e1ec38332737546c967910776f5e8342b8`.
This file's SHA-256 is recorded in `PREREGISTRATION_102.sha256`
alongside it, computed before the download request was issued.
Deviations, if any, are logged in the results report, not
silently absorbed.

## Claim under test, and its scope

This is the concrete registration of prediction B-P2 from the
real-measurement preregistration: aggregation through an upper
layer (institution, county, MSA/MD) predicts denial better than
flat unit reporting only where the signal is global, sparse at
unit level, or divided across units; where the signal is local,
flat matches or beats nested. The crossover is the prediction.
Shuffled layer assignment with the same reports must do worse
than true grouping, or locality is not established.

Scope, stated plainly: this tests reporting geometry for
predicting mortgage denial in two small states. It is not a
test of consciousness, of the five-organ architecture, or of
economies in general. A pass supports the nested-reporting
claim in this substrate only; a fail withdraws it in this
substrate and counts against the general claim at the strength
this design can bear.

## Data route, verified from documentation before download

- Source: FFIEC/CFPB HMDA Data Browser API, public, no login
  stated in the documentation.
- Endpoint (documented): `GET
  https://ffiec.cfpb.gov/v2/data-browser-api/view/csv`. The
  documentation states the year parameter and at least one HMDA
  data parameter are required, plus one geographic parameter
  (`states` as two-letter abbreviations) for non-nationwide
  requests; its CSV example is
  `curl -L "https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=CA,MD,DC&years=2018&actions_taken=5"`,
  which also documents the `actions_taken` filter. Documented
  year options run 2018-2025.
- Exact request registered for this study (two small states,
  two years, originated and denied only):

  `https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=VT,WY&years=2022,2023&actions_taken=1,3`

- Expected columns (from the 2018-and-onward dictionary and
  public LAR layout; verified against the downloaded header
  after download and recorded): `activity_year`, `lei`,
  `state_code`, `county_code`, `action_taken`, `loan_type`,
  `loan_purpose`, `lien_status`, `occupancy_type`,
  `loan_amount`, `combined_loan_to_value_ratio`,
  `property_value`, `income`, `debt_to_income_ratio`,
  `applicant_age`, `loan_term`, among the full public field
  set. If a required column is absent under that name, the
  mapping actually used is logged before analysis; no column is
  substituted on the basis of outcome association.
- The downloaded file is hashed (SHA-256), and its row and
  column counts recorded, before analysis.
- Fallback, registered now so it cannot be chosen after seeing
  outcomes: if the two-year request fails (HTTP error, empty
  file, or missing required columns), one alternative is tried:
  the same endpoint with `states=VT,WY&years=2023&actions_taken=1,3`
  and the stratified split below. If that also fails, the exact
  blocker is reported and no rows are invented.

## Outcome and exclusions

- Outcome: denial. `y = 1` if `action_taken = 3` (denied),
  `y = 0` if `action_taken = 1` (originated). All other action
  codes are excluded at the request stage, by design: approved
  but not accepted, withdrawn, incomplete, purchased, and
  preapproval records are not a denial-versus-origination
  contrast.
- Rows with missing, `NA`, or `Exempt` `county_code` or `lei`
  are excluded from the primary analysis and counted.
- No deduplication: the public file carries no loan identifier
  usable for that purpose.
- Post-decision and outcome-derived fields are never predictors:
  interest rate, rate spread, loan costs, points and fees,
  origination charges, discount points, lender credits,
  purchaser type, denial reasons, and automated-underwriting
  fields are all excluded. Demographic fields (race, ethnicity,
  sex) are also excluded from predictors.

## Holdout

- Primary split is temporal: train on 2022, test on 2023. The
  upper layer is therefore last year's county and institution
  reporting, applied to this year's applications — the
  reporting-geometry question in its operational form. Groups
  must be observable in the training period for a layer to
  exist at all, which is why the holdout is by time and unit,
  not by institution or county.
- Fallback split (only under the fallback download above):
  stratified 70/30 by outcome and state, seed 20261215.
- The test set is evaluated once for the primary family.

## Variables and equal-budget models

Both models are L2-penalised logistic regressions with the same
penalty (lambda = 10 on standardised features, intercept
unpenalised), the same core features, and exactly 16 features
each. The budget trade is the experiment: the flat model spends
its extra budget on unit-level detail; the nested model spends
the same budget on the county and institution layers.

Core features, identical in both models (8): log income
(thousands of dollars, positive values only), log loan amount,
log property value, combined loan-to-value ratio,
debt-to-income ratio (band midpoints: `<20%` 15, `20%-<30%` 25,
`30%-<36%` 33, exact reported values 36-49 as reported,
`50%-60%` 55, `>60%` 65), applicant age band midpoint
(`<25` 22, `25-34` 29.5, `35-44` 39.5, `45-54` 49.5, `55-64`
59.5, `65-74` 69.5, `>74` 80), log loan term in months, and a
Wyoming indicator. Core numerics are winsorised at the training
0.5th/99.5th percentiles and median-imputed from training data;
no missingness indicators are used, in either model.

- Flat extra features (8, all unit-level): loan type indicators
  (types 2, 3, 4 against type 1), loan purpose indicators
  (home improvement; refinancing or cash-out refinancing; other
  or not applicable — against home purchase), subordinate lien
  indicator, non-primary-occupancy indicator.
- Nested extra features (8, all layer aggregates): county means
  and institution (LEI) means of debt-to-income ratio,
  loan-to-value ratio, log income, and log loan amount.
  Aggregates are computed from training data only. For training
  rows they are leave-one-out means, so a unit's own covariates
  never enter its own layer feature during fitting; for test
  rows they are full training-period group means. Group means
  are shrunk toward the state training mean (county) or overall
  training mean (institution) with weight n/(n+20), where n is
  the non-missing training count for that variable in that
  group. A test institution unseen in training receives the
  overall training mean (full shrinkage); the unseen share is
  reported. No group denial rate, from any period, is used as a
  predictor: the layer carries covariate aggregates only, so
  the test cannot pass by memorising last year's group outcomes.

## Local versus global signal, defined without outcomes

Strata are defined from covariates and training-period group
means only. No outcome, in either year, enters the definition.
For the four aggregate variables (debt-to-income,
loan-to-value, log income, log loan amount), standardised by
training standard deviations:

- Global score G: half the sum of (mean absolute distance of
  the row's county means from its state training means) and
  (mean absolute distance of the row's institution means from
  the overall training means). High G: the layers around this
  application are themselves extreme relative to the state —
  signal, if any, is carried at the layer.
- Local score L: half the sum of (mean absolute deviation of
  the row's own values from its county means) and (mean
  absolute deviation from its institution means). High L: this
  application is atypical within its own layers — signal, if
  any, is visible only at unit level.

Medians of G and L are computed on training rows and applied to
test rows. Primary strata: **global** (G above training median,
L at or below training median) and **local** (G at or below,
L above). The both-high and both-low quadrants, the overall
test set, and a sparse-unit stratum (two or more core fields
missing) are secondary and exploratory; they cannot promote a
failed primary.

## Primary family, multiplicity, and failure terms

One primary family of four one-sided contrasts, Holm-corrected
at family alpha 0.01. AUC differences are bootstrapped over
test rows within stratum (2,000 resamples, seed 20261215);
one-sided p-values use the bootstrap standard error under a
normal approximation, with percentile intervals reported
alongside.

1. **Crossover:** (AUC nested − AUC flat) in the global
   stratum minus (AUC nested − AUC flat) in the local stratum
   is positive.
2. **Global advantage:** AUC nested − AUC flat in the global
   stratum is positive.
3. **Local flat advantage:** AUC flat − AUC nested in the local
   stratum is positive.
4. **Shuffled grouping control:** true-grouping nested AUC in
   the global stratum exceeds the distribution under 50
   permutations of training county labels and institution
   labels (permuted independently, group sizes preserved,
   aggregates and shrinkage recomputed, model refitted, strata
   held at true grouping). Empirical p = (1 + number of
   shuffled AUCs at or above the true AUC) / 51.

Support terms, registered now:

- **Supported in this substrate:** all four contrasts pass Holm
  at 0.01, the crossover is at least 0.02 AUC, and the global
  nested advantage is at least 0.01 AUC.
- **Partial / relative only:** the crossover passes but the
  global advantage does not (nested loses less where signal is
  global, without beating flat), or effects pass significance
  below the magnitude floors. Reported as partial, not as
  support for the strong claim.
- **Not supported:** the crossover is zero or negative, or
  fails Holm, or shuffled grouping matches true grouping
  (contrast 4 fails). Any of these withdraws the
  nested-reporting benefit claim for this substrate.
- **Uninformative:** if either primary stratum has fewer than
  100 denied applications in the test set, AUC differences of
  the registered size cannot be resolved and a null is reported
  as uninformative rather than as falsification. Counts are
  reported either way.

Secondary, exploratory only: overall and remaining-quadrant
AUCs, log-loss in every stratum (no recalibration; training
intercept applied as fitted), mean predicted versus observed
denial rates, and the sparse-unit stratum. Log-loss is reported
because a layer that ranks better but calibrates worse across
a year boundary is a weaker reporting claim than AUC alone
suggests.

## Known limitations, registered before results

- Two small states, one test year: institution composition is
  dominated by local and regional lenders; nothing here
  estimates the effect for national lenders or large states.
- No credit score exists in public HMDA. Both models lack the
  single strongest underwriting variable; the comparison is
  between reporting geometries at equal budget, not a claim
  about achievable denial prediction.
- Debt-to-income and age are banded in the public file;
  midpoints are used as registered above.
- Temporal drift between 2022 and 2023 (rates, volume, mix)
  affects both models; it is part of the operational test, and
  calibration is reported so drift cannot hide behind ranking.
- County and institution layers are correlated (institutions
  lend in places); the design tests the combined upper layer,
  not county against institution separately.
