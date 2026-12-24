# Preregistration 104: Nested Reporting Geometry on Real HMDA Records — Fresh Holdout Retest

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: written and hashed before any HMDA outcome data were
downloaded for this study. Before registration, only the following
had been seen: the Study 102 preregistration, analysis code, and
results report, and HMDA Data Browser API documentation. The
documentation lists year options 2018–2025 for the Data Browser
API, and the static-dataset documentation lists a One Year
National Loan-Level Dataset for 2024, so a train-2023 / test-2024
temporal holdout is available. No HMDA rows, counts, or outcome
distributions for the states and years below had been seen, and no
request for them had been issued. Analysis code `analyze_104.py`
was written and tested before download, on synthetic data only
(see Computation); its SHA-256 is
`cfd8812f6f0be64281cb61d128e49f4c94aec7249da6ddef52c53ef4fa5a787d`.
This
file's SHA-256 is recorded in `PREREGISTRATION_104.sha256`
alongside it, computed before the download requests were issued.
Deviations, if any, are logged in the results report, not silently
absorbed.

## Why a fresh holdout, and why these states and years

Study 102 (Vermont and Wyoming, train 2022, test 2023) found the
registered crossover (+0.0326 AUC, Holm p = 0.0023) and the local
flat advantage, but the global nested advantage on its own did not
pass Holm (p = 0.039), the shuffled-grouping contrast could not
pass because 50 permutations give an empirical p-value floor of
1/51 = 0.0196 in a Holm family at alpha 0.01, and nested
calibration in the global stratum was worse than flat (log-loss
0.4144 against 0.4094). The Study 102 report therefore labelled
the result partial and called for a fresh-data registration with a
permutation count that can clear the family threshold and a
registered calibration term. This study is that registration. It
is a retest, not a repair: no Study 102 number is re-used as data,
and the verdict terms below are fixed before the new outcomes are
seen.

Freshness, on two axes at once:

- **Different states.** Maine and Montana, neither of them in
  Study 102, so no application in this study appeared in Study
  102 in either year. The pairing mirrors Study 102's structure —
  one small New England state and one small Mountain West state —
  and two states preserve the single state indicator in the core
  feature set, so the equal 16-feature budget is an exact mirror
  rather than a rebalanced variant. Size justification, from
  population only and fixed before any HMDA count was seen: Maine
  (roughly 1.4 million people) and Montana (roughly 1.1 million)
  together are about twice the combined population of Vermont and
  Wyoming (roughly 1.2 million together), so the primary strata
  are expected to be larger and the global-stratum contrast —
  the borderline term in Study 102 — better resolved, while both
  states remain small-state, local-and-regional-lender substrates
  of the same kind. Maine has 16 counties and Montana 56; the
  larger county count means smaller average county groups and
  more shrinkage, which is part of the substrate, not a tuning
  choice.
- **Fresh years.** Train on 2023, test on 2024, one year later
  than Study 102 on both sides of the split. The test year has
  not been used in any earlier study in this programme.

## Claim under test, and its scope

The claim is prediction B-P2 from the real-measurement
preregistration, as registered in Study 102: aggregation through
an upper layer (institution, county) predicts denial better than
flat unit reporting only where the signal is global, sparse at
unit level, or divided across units; where the signal is local,
flat matches or beats nested. The crossover is the prediction.
Shuffled layer assignment with the same reports must do worse than
true grouping, or locality is not established. Added in this
registration, because Study 102 failed it as a postscript: where
the nested model ranks better in the global stratum, it must also
calibrate no worse there — a reporting layer that ranks better
but misstates level across a year boundary is a weaker claim, and
that weakness is now part of the prediction.

Scope, stated plainly: this tests reporting geometry for
predicting mortgage denial in two small states. It is not a test
of consciousness, of the five-organ architecture, or of economies
in general. A pass supports the nested-reporting claim in this
substrate only; a fail withdraws it in this substrate and counts
against the general claim at the strength this design can bear.
Agreement or disagreement with Study 102 is reported as
replication evidence across substrates, not pooled into a single
significance claim.

## Data route, verified from documentation before download

- Source: FFIEC/CFPB HMDA Data Browser API, public, no login
  stated in the documentation.
- Endpoint (documented): `GET
  https://ffiec.cfpb.gov/v2/data-browser-api/view/csv`, with the
  year parameter, at least one HMDA data parameter, and a
  geographic parameter (`states` as two-letter abbreviations)
  required. Documented year options run 2018–2025.
- Exact requests registered for this study. Two single-year
  requests, one per year, because in Study 102 a multi-year
  request (`years=2022,2023`) returned only the first year:

  `https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=ME,MT&years=2023&actions_taken=1,3`

  `https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=ME,MT&years=2024&actions_taken=1,3`

  Each request is issued once. A request may be re-issued only if
  it fails at the transport level (HTTP error or truncated file
  with no usable rows); any re-issue is logged with its reason.
  No request is re-issued, and no parameter changed, on the basis
  of row counts, outcome distributions, or results.
- Expected columns (from the 2018-and-onward dictionary and the
  Study 102 downloaded header): `activity_year`, `lei`,
  `state_code`, `county_code`, `action_taken`, `loan_type`,
  `loan_purpose`, `lien_status`, `occupancy_type`, `loan_amount`,
  `loan_to_value_ratio` (static-layout name
  `combined_loan_to_value_ratio` also accepted by the frozen code,
  as in Study 102), `property_value`, `income`,
  `debt_to_income_ratio`, `applicant_age`, `loan_term`, among the
  full public field set. If a required column is absent under
  both names, that is a blocker, logged as such; no column is
  substituted on the basis of outcome association.
- Each downloaded file is hashed (SHA-256), and its row and
  column counts recorded, before analysis.
- Fallback, registered now so it cannot be chosen after seeing
  outcomes: if the 2024 request fails (HTTP error, empty file, or
  missing required columns) despite the documentation, the
  fallback is train 2022 / test 2023 in the same two states, by
  the same single-year request form (`years=2022` and
  `years=2023`). Those states remain fresh, so the fallback is
  still a holdout retest, one year earlier. If the fallback also
  fails, the exact blocker is reported and no rows are invented.
  The analysis code accepts exactly these two year pairs and
  refuses any other.

## Outcome and exclusions

- Outcome: denial. `y = 1` if `action_taken = 3` (denied),
  `y = 0` if `action_taken = 1` (originated). All other action
  codes are excluded at the request stage, by design: approved
  but not accepted, withdrawn, incomplete, purchased, and
  preapproval records are not a denial-versus-origination
  contrast.
- Rows with missing, `NA`, or `Exempt` `county_code` or `lei`
  are excluded from the primary analysis and counted, separately
  for train and test.
- No deduplication: the public file carries no loan identifier
  usable for that purpose.
- Post-decision and outcome-derived fields are never predictors:
  interest rate, rate spread, loan costs, points and fees,
  origination charges, discount points, lender credits, purchaser
  type, denial reasons, and automated-underwriting fields are all
  excluded. Demographic fields (race, ethnicity, sex) are also
  excluded from predictors.

## Holdout

- Primary split is temporal: train on 2023, test on 2024 (or the
  registered fallback pair above). The upper layer is therefore
  last year's county and institution reporting, applied to this
  year's applications — the reporting-geometry question in its
  operational form. Groups must be observable in the training
  period for a layer to exist at all, which is why the holdout is
  by time and unit, not by institution or county.
- The test set is evaluated once for the primary family.

## Variables and equal-budget models

Both models are L2-penalised logistic regressions with the same
penalty (lambda = 10 on standardised features, intercept
unpenalised), the same core features, and exactly 16 features
each. The budget trade is the experiment: the flat model spends
its extra budget on unit-level detail; the nested model spends
the same budget on the county and institution layers. Every
choice in this section mirrors Study 102 exactly, with the state
indicator renamed for the new states.

Core features, identical in both models (8): log income
(thousands of dollars, positive values only), log loan amount,
log property value, loan-to-value ratio, debt-to-income ratio
(band midpoints: `<20%` 15, `20%-<30%` 25, `30%-<36%` 33, exact
reported values 36–49 as reported, `50%-60%` 55, `>60%` 65),
applicant age band midpoint (`<25` 22, `25-34` 29.5, `35-44`
39.5, `45-54` 49.5, `55-64` 59.5, `65-74` 69.5, `>74` 80), log
loan term in months, and a Montana indicator. Core numerics are
winsorised at the training 0.5th/99.5th percentiles and
median-imputed from training data; no missingness indicators are
used, in either model.

- Flat extra features (8, all unit-level): loan type indicators
  (types 2, 3, 4 against type 1), loan purpose indicators (home
  improvement; refinancing or cash-out refinancing; other or not
  applicable — against home purchase), subordinate lien
  indicator, non-primary-occupancy indicator.
- Nested extra features (8, all layer aggregates): county means
  and institution (LEI) means of debt-to-income ratio,
  loan-to-value ratio, log income, and log loan amount.
  Aggregates are computed from training data only, after the
  winsorisation and median imputation above. For training rows
  they are leave-one-out means, so a unit's own covariates never
  enter its own layer feature during fitting; for test rows they
  are full training-period group means. Group means are shrunk
  toward the state training mean (county) or overall training
  mean (institution) with weight n/(n+20), where n is the
  training count for that group. A test institution or county
  unseen in training receives the shrink target exactly (full
  shrinkage); unseen shares are reported. No group denial rate,
  from any period, is used as a predictor: the layer carries
  covariate aggregates only, so the test cannot pass by
  memorising last year's group outcomes.

## Local versus global signal, defined without outcomes

Strata are defined from covariates and training-period group
means only, exactly as in Study 102. No outcome, in either year,
enters the definition. For the four aggregate variables
(debt-to-income, loan-to-value, log income, log loan amount),
standardised by training standard deviations:

- Global score G: half the sum of (mean absolute distance of the
  row's county means from its state training means) and (mean
  absolute distance of the row's institution means from the
  overall training means). High G: the layers around this
  application are themselves extreme relative to the state —
  signal, if any, is carried at the layer.
- Local score L: half the sum of (mean absolute deviation of the
  row's own values from its county means) and (mean absolute
  deviation from its institution means). High L: this
  application is atypical within its own layers — signal, if any,
  is visible only at unit level.

The reference means are the shrunk aggregates defined above
(leave-one-out for training rows, full training-period for test
rows). Medians of G and L are computed on training rows and
applied to test rows. Primary strata: **global** (G above
training median, L at or below training median) and **local**
(G at or below, L above). The both-high and both-low quadrants,
the overall test set, and a sparse-unit stratum (two or more
core fields missing) are secondary and exploratory; they cannot
promote a failed primary.

## Primary family, multiplicity, and failure terms

One primary family of five one-sided contrasts, Holm-corrected
at family alpha 0.01. AUC and log-loss differences are
bootstrapped over test rows within stratum (2,000 resamples, seed
20261220; the global log-loss contrast uses the same global
resamples as the global AUC contrast); one-sided p-values use
the bootstrap standard error under a normal approximation, with
percentile intervals reported alongside, as in Study 102.

1. **Crossover:** (AUC nested − AUC flat) in the global stratum
   minus (AUC nested − AUC flat) in the local stratum is
   positive.
2. **Global advantage:** AUC nested − AUC flat in the global
   stratum is positive.
3. **Local flat advantage:** AUC flat − AUC nested in the local
   stratum is positive.
4. **Shuffled grouping control:** true-grouping nested AUC in the
   global stratum exceeds the distribution under 1,000
   permutations of training county labels and institution labels
   (seed 20261221; permuted independently, group sizes preserved,
   aggregates and shrinkage recomputed, model refitted, strata
   held at true grouping). Empirical p = (1 + number of shuffled
   AUCs at or above the true AUC) / 1001. The p-value floor is
   therefore 1/1001 ≈ 0.000999, and even under the largest Holm
   multiplier in this family (5) the smallest attainable
   Holm-adjusted p is ≈ 0.004995, below 0.01: the floor clears
   the family threshold by construction. This repairs the Study
   102 registration error in advance, on fresh data; the
   permutation count will not be changed after seeing results,
   in either direction.
5. **Global calibration:** log-loss flat − log-loss nested in
   the global stratum is positive, i.e. the nested model's
   log-loss there is lower than the flat model's (equivalently,
   nested-minus-flat log-loss is negative). No recalibration;
   the training intercept is applied as fitted. This term exists
   because Study 102's nested model ranked better in the global
   stratum while calibrating worse there; in this registration
   that combination cannot count as strong support.

Support and failure terms, registered now:

- **Supported in this substrate (strong form):** all five
  contrasts pass Holm at 0.01, the crossover is at least 0.02
  AUC, and the global nested advantage is at least 0.01 AUC.
- **Partial / relative only:** the crossover passes Holm and
  meets its magnitude floor, the shuffled contrast passes, but
  at least one of the global advantage, the local flat
  advantage, or the global calibration term fails Holm, or the
  global advantage misses its 0.01 floor. Reported as partial,
  with the failed term named — in particular, a crossover with
  failed calibration is ranking crossover without calibrated
  level, and a crossover with a failed global advantage is
  nested losing less where signal is global without beating
  flat. Neither is support for the strong claim.
- **Not supported:** any of the following withdraws the
  nested-reporting benefit claim for this substrate, and this
  verdict takes precedence over partial: the crossover estimate
  is zero or negative; the crossover fails Holm; or the shuffled
  grouping contrast fails Holm (true grouping does not beat
  shuffled grouping at the registered standard, so locality is
  not established whatever the crossover does). A calibration
  failure on its own does not withdraw the crossover claim, but
  it blocks the strong form, as above.
- **Uninformative:** if either primary stratum has fewer than
  100 denied applications in the test set, AUC differences of
  the registered size cannot be resolved and a null is reported
  as uninformative rather than as falsification. Counts are
  reported either way.

Secondary, exploratory only: overall and remaining-quadrant
AUCs, log-loss in every stratum, mean predicted versus observed
denial rates, the sparse-unit stratum, and shuffled-grouping AUC
overall. Secondary results cannot promote a failed primary.

## Computation, registered

The estimator is the Study 102 objective (lambda = 10 on
standardised features, intercept unpenalised), fitted by Newton
iterations to a largest absolute gradient component below 1e-9
(maximum 100 iterations), in place of Study 102's L-BFGS-B, so
that 1,000 shuffled refits are computationally feasible without
reducing the permutation count. Shuffled refits are warm-started
at the true-grouping nested coefficients; this is an optimisation
only — the objective, standardisation (recomputed for each
permuted feature matrix), and convergence rule are unchanged, so
each refit estimates the same optimum a cold start would.
Convergence counts and iteration counts are reported; a
non-converged refit would be reported, not discarded. Group
aggregates are computed by vectorised counting (`bincount` over
integer group codes) implementing the registered leave-one-out
and shrinkage formulas exactly.

Before download, the frozen code was validated on synthetic data
only: the vectorised aggregates against a naive leave-one-out
implementation (exact agreement, including an unseen-group case),
the Newton fit against L-BFGS-B on the same objective (largest
coefficient difference below 1e-9 on synthetic data), and a full
end-to-end synthetic run at larger-than-expected scale (50,000
training / 40,000 test rows, all 1,000 permutations and 2,000
bootstrap resamples; 184 seconds total, of which 171 seconds the
1,000 shuffled refits and 9 seconds the bootstrap, all 1,000
refits converged) to measure runtime. No HMDA outcome informed
any of these checks. Runtime of the real run (bootstrap,
permutations, total) is reported in the results file.

## Known limitations, registered before results

- Two small states, one test year: institution composition is
  dominated by local and regional lenders; nothing here estimates
  the effect for national lenders or large states. Montana's 56
  counties against Maine's 16 make the county layer finer on one
  side of the substrate than the other.
- No credit score exists in public HMDA. Both models lack the
  single strongest underwriting variable; the comparison is
  between reporting geometries at equal budget, not a claim about
  achievable denial prediction.
- Debt-to-income and age are banded in the public file; midpoints
  are used as registered above.
- Temporal drift between 2023 and 2024 (rates, volume, mix)
  affects both models; it is part of the operational test, and
  calibration is now a primary term so drift cannot hide behind
  ranking.
- County and institution layers are correlated (institutions
  lend in places); the design tests the combined upper layer, not
  county against institution separately.
- The global/local strata are a covariate-only operational
  definition of signal locality, carried over unchanged from
  Study 102 so this is a retest of the same prediction. A
  different locality measure would be a different registration,
  not a repair of this one.
