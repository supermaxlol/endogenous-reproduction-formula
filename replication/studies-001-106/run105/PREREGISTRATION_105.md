# Preregistration 105: SEC Share-Changed Fresh-Cohort Test — Filing Lag Predicts Numeric-Change Amendment, and Correction Latency Predicts Share of Values Changed

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: written and SHA-256 hashed before any outcome in the
fresh cohort below (amendment linkage, amendment rate,
numeric-change rate, correction latency, or share of values
changed for 2022Q1–2022Q2 originals) is examined, and before
any 2021Q3–2024Q2 Financial Statement Data Sets member for
this study is extracted. Extraction and analysis code reuse
from Study 101 is permitted and is not outcome examination.
Prior facts already known from Study 101 (2023Q1–2023Q2
originals, amendments through 2025Q2) and used only to design
this registration: held-out AUC increment for form-conditioned
filing lag was +0.0221 against a submission-volume competitor
later found to leak the outcome, and +0.0414 against a cleaned
competitor (exploratory); 46.3% of linked amendments changed
no matched face-financial value; correction latency predicted
the share of matched values changed with Spearman rho = 0.456
(exploratory measure, because the registered median-gap
measure was degenerate); the lag coefficient per within-form
standard deviation did not survive family alpha 0.01
(cluster-robust p = 0.030), with the long right tail of lag
inflating the standard deviation. This study is the corrected
registration on a fresh cohort that Study 101 called for:
volume defined from pre-period filings only, share-changed
named in advance as the revision-size measure, and the
numeric-change outcome promoted from exploratory to primary.
Deviations, if any, are logged in the results document, not
absorbed.

## Claims kept separate

1. **Theorem.** Nothing here changes any theorem label.
2. **Bridge.** Filing lag in days is a measurable reporting /
   audit-delay quantity only when conditioned on form and
   filer status, because lag partly encodes the reporting
   regime and statutory deadlines. An amended form (10-K/A,
   10-Q/A) linked by registrant and period is a measurable
   *amendment* event. It is not, without the numeric check,
   proof of a correction of face financials: in Study 101
   46.3% of linked amendments changed no matched value. The
   primary outcome below therefore requires a numeric change,
   and the share of matched values changed is the registered
   revision-size measure.
3. **Prediction.** (a) Form- and filer-status-conditioned
   filing lag predicts subsequent amendment-with-numeric-
   change of the same registrant-period within 730 days,
   beyond a cleaned simpler model, on held-out registrants.
   (b) Among linked amendments, correction latency predicts
   the share of matched face-financial values changed, in the
   positive direction. These are prediction claims, not causal
   estimates of audit delay.

## Fresh cohort choice and completeness justification

- **Cohort quarters: original submissions in 2022Q1 and
  2022Q2.** This cohort does not overlap Study 101's outcomes:
  no cohort unit (registrant, period, form) from 2023Q1–2023Q2
  originals can appear here, because cohort units are defined
  by originals filed in 2022Q1–2022Q2. Registrants will of
  course recur across years — that is expected and is handled
  by registrant-disjoint holdout within this study; what is
  fresh is every unit and every outcome. The alternative
  2021Q1–2021Q2 cohort was not chosen because 2022 is the most
  recent complete cohort preceding Study 101's, is closest in
  reporting regime to it (so this is the sharpest transport
  test of the cleaned design), and its follow-up closes
  entirely before Study 101's follow-up ends. A 2021 cohort
  would add pandemic-period filing disruption as an avoidable
  regime difference.
- **Completeness:** cohort originals are filed no later than
  30 June 2022 by construction of the quarterly files, so a
  730-day window from any original filing date closes no later
  than 29 June 2024, inside 2024Q2. Follow-up quarters
  2022Q1 through 2024Q2 inclusive therefore give complete
  730-day follow-up for every cohort unit, with no censoring
  adjustment. This is checked against the maximum cohort
  `filed` date and reported.
- **Pre-period quarters 2021Q3 and 2021Q4** are extracted for
  the cleaned competitor's volume variable only (below). They
  precede every cohort filing date, so nothing in them can
  contain a cohort outcome.

## Data source and extraction

- Source: U.S. Securities and Exchange Commission, Financial
  Statement Data Sets, quarterly archives at
  `https://www.sec.gov/files/dera/data/financial-statement-data-sets/{YYYY}q{Q}.zip`
  for 2021q3, 2021q4, 2022q1, 2022q2, 2022q3, 2022q4, 2023q1,
  2023q2, 2023q3, 2023q4, 2024q1, 2024q2 (`sub.txt`), and for
  the `num.txt` members of whichever quarters in 2022q1–2024q2
  contain a linked original or first linked amendment.
- Extraction method, fixed in advance: HTTP range requests
  against each archive to read the zip central directory and
  then only the compressed byte range of the named member,
  decompressing that member alone; `num.txt` members are
  range-streamed in chunks and filtered during processing to
  rows whose `adsh` belongs to a linked original or its first
  linked amendment. Whole archives are not retained, and full
  `num.txt` members are not stored. For every quarter the URL,
  archive size, bytes transferred, extracted member size, row
  count, and SHA-256 (of the extracted `sub.txt`; of the full
  decompressed `num.txt` stream) are recorded.
- Scripted access stays far below the SEC limit of 10 requests
  per second in sustained terms, with a descriptive
  User-Agent; parallel chunk fetching of a single member is
  capped at 8 concurrent range requests, as in Study 101.
- `sub.txt` columns used: `adsh`, `cik`, `afs`, `form`,
  `period`, `filed`, `prevrpt`, `nciks`. `num.txt` columns
  retained: `adsh`, `tag`, `version`, `ddate`, `qtrs`, `uom`,
  `segments`, `coreg`, `value`.

## Cohort (exact)

- **Forms:** `form` exactly `10-K` or `10-Q`. Amended forms
  are outcomes, not originals; 20-F is excluded.
- **Unit:** one row per (`cik`, `period`, `form`). If the same
  unit appears more than once in the cohort quarters, the
  earliest `filed` submission is the original and later
  duplicates are dropped and counted.
- **Exclusions, applied before outcomes are examined and
  counted:** missing or unparseable `period` or `filed`;
  filing lag (`filed` minus `period`, days) below 0 or above
  365 days, as in Study 101, so the lag range is comparable
  and the cost (excluding plausibly amendment-prone very late
  filers) is stated again in the results. No exclusion based
  on `afs`, size, industry, or outcome.
- **Follow-up:** amendment submissions in `sub.txt` for
  2022Q1 through 2024Q2 inclusive (ten quarters).

## Linkage, primary outcome, and share-changed (exact)

- **Amendment linkage:** a submission in the follow-up
  quarters with `form` exactly `10-K/A` (for a 10-K original)
  or `10-Q/A` (for a 10-Q original), the same `cik`, the same
  `period`, and `filed` strictly after the original's `filed`
  date. Linkage is by `cik` + `period` + amended form.
- **Linked amendment:** at least one linked amendment filed
  within 730 days after the original's `filed` date.
  Correction latency is days from original `filed` to the
  first such amendment's `filed`.
- **Numeric matching (corrected key from Study 101, registered
  here in advance):** for each linked pair (original, first
  linked amendment), `num.txt` rows are matched on (`tag`,
  `ddate`, `qtrs`, `uom`, `segments`, `coreg`) — taxonomy
  `version` excluded because it rolls annually and equals the
  filing identifier for custom tags; `segments` included
  because omitting it conflates segment breakdowns with
  consolidated values. Duplicate key rows within a submission
  are dropped keeping the first, and counted. Matched rows
  require non-missing `value` on both sides and
  |original value| >= 1.
- **Share-changed:** share of matched rows whose value differs
  between original and first amendment. A pair with fewer than
  10 matched rows is *unmeasurable*, not zero.
- **Primary outcome (binary):** amendment-with-numeric-change
  — a linked amendment within 730 days whose first amendment
  is measurable and has share-changed > 0. Units with no linked
  amendment are 0. Units with a linked but unmeasurable first
  amendment are excluded from the primary analysis set and
  counted (coding them 0 would misclassify; a sensitivity
  coding them 0 is exploratory). In Study 101 every linked
  pair was measurable under this key, so this exclusion is
  expected to be empty or near-empty, but it is registered
  before the fact.
- **Secondary reported quantities:** plain amendment rate
  (Study 101's primary outcome, for comparability), the share
  of measurable linked amendments with share-changed = 0
  (numerically inert), share-changed distribution, correction
  latency distribution, each pooled and by form; numeric-change
  rate by within-form lag quartile (descriptive).

## Predictor and cleaned simpler competitor (exact)

- **Predictor:** filing lag in days, standardised within
  form-by-`afs` cell using training-set mean and standard
  deviation of lag for that cell (cells with fewer than 50
  training rows, or zero/undefined training SD, fall back to
  the training within-form mean and SD), then capped at
  [-3, +3]. One feature. The cap is registered in advance
  because Study 101 showed the uncapped standard deviation is
  inflated by the long right tail (a 365-day 10-Q lag is about
  15 within-form SDs), which shrinks the per-SD coefficient
  and inflates its standard error; winsorising at ±3 was the
  exploratory variant there and is the registered form here.
  Registered direction: positive. A negative estimated
  direction counts against the prediction even if
  discrimination improves.
- **Cleaned simpler competitor, registered first:** logistic
  regression on (i) `afs` filer-status category (one-hot,
  missing as its own category, categories with fewer than 50
  training rows collapsed into "other", most frequent training
  category as reference), (ii) form (10-K vs 10-Q),
  (iii) pre-period volume = log(1 + number of non-amended
  submissions — `form` not containing "/A" — by the same `cik`
  in the 2021Q3 and 2021Q4 `sub.txt` files), and
  (iv) log(`nciks`) of the original submission (registrant
  count on the filing, a size/complexity proxy known at
  filing; missing or non-positive `nciks` coded 0 after the
  log, i.e. as 1 registrant, and counted).
  Every competitor variable is knowable at or before the
  original filing date: `afs` and `nciks` are properties of
  the original submission, form is the original's form, and
  pre-period volume counts only submissions filed in quarters
  ending before the cohort begins, excluding amended forms.
  No cohort-quarter submission count enters anywhere, so the
  Study 101 leakage (152 of 350 first amendments filed inside
  the cohort quarters and counted in the competitor) is
  impossible by construction.
- **Full model:** the cleaned simpler competitor plus the
  predictor (one added feature). No interactions, no splines,
  no variable selection in the primary analysis. Alternative
  lag forms (uncapped, within-form-only standardisation, log
  lag) and competitor variants (dropping volume) are
  exploratory sensitivities, labelled as such.
- **Estimation:** unpenalised logistic regression by maximum
  likelihood. Registrant clustering is handled in inference,
  not by dropping repeat registrants.

## Holdout (exact, seed fixed)

- **Primary holdout, by registrant:** cohort registrants are
  split deterministically by SHA-256 of the string
  `"105:"` concatenated with the decimal `cik` string: first
  byte even = training, odd = holdout. The "105:" prefix is
  the fixed seed for this study and makes the split
  independent of Study 101's split, so the same registrants
  are not systematically the holdout in both studies. All
  units of a registrant fall on the same side; zero overlap is
  checked and reported. Models are fitted on training
  registrants only and evaluated once on holdout registrants.
  The primary analysis set (unmeasurable-linked exclusions
  applied) is what is split for fitting and evaluation;
  exclusions are counted by side.
- No random-row split is used anywhere. A time split
  (fit 2022Q1, evaluate 2022Q2) may be reported as exploratory
  temporal transport only and cannot promote a failed primary.

## Primary family, inference, multiplicity, failure term

- **Family of exactly three tests, Holm-corrected at family
  alpha 0.01:**
  1. **AUC increment:** difference in held-out AUC between
     full model and cleaned simpler competitor for the primary
     outcome, pooled across forms, on the registrant holdout.
     Inference: cluster bootstrap by `cik` on the holdout set
     (2,000 resamples of registrants with replacement, all
     their units included; seed 105), percentile 95% and 99%
     intervals, two-sided bootstrap p-value
     (2 × min(share of resamples <= 0, share >= 0), reported
     at bootstrap resolution).
  2. **Lag coefficient:** the predictor's coefficient in the
     training fit, registrant-cluster-robust sandwich standard
     error, two-sided normal p-value, sign checked against the
     registered positive direction.
  3. **Latency–share association:** Spearman correlation
     between correction latency and share-changed over all
     measurable linked pairs in the cohort. Inference:
     registrant-cluster bootstrap (2,000 resamples of
     registrants among measurable pairs; seed 105), percentile
     95% and 99% intervals, two-sided bootstrap p-value as in
     test 1. Registered direction: positive.
- **Failure term (binding):** the prediction is **not
  supported** if the held-out AUC increment is below 0.02
  (deltaAUC < 0.02), whatever the p-values, **or** if any of
  the three family tests fails Holm at family alpha 0.01
  (Holm-adjusted p > 0.01), **or** if the lag coefficient or
  the latency–share correlation is estimated in the wrong
  (non-positive) direction. Component verdicts are reported
  separately so a partial pattern is visible, but the overall
  claim is conjunctive as registered here: all three tests
  and the 0.02 size term must pass for "supported". A
  statistically detectable increment below 0.02 is reported as
  detectable but below registered size, not as support.
- **Form strata:** numeric-change rate, amendment rate, lag
  distribution, simpler and full AUC, and AUC difference
  reported separately for 10-K and 10-Q on the holdout,
  descriptively (outside the Holm family), because lag means
  different things under the two regimes.
- **Held-out R-squared for share-changed** (latency alone vs
  lag alone vs both, ordinary least squares on the registrant
  split restricted to measurable linked pairs) is reported as
  a descriptive secondary quantity outside the family, as in
  Study 101, and cannot promote a failed family test.

## Controls

- **Shuffled linkage control:** `cik` labels of amendment
  submissions in the follow-up quarters are permuted (999
  permutations, seed 105), preserving each amendment's form,
  period, and filed date, and linkage is recomputed against
  the unshuffled cohort. The true amendment linkage rate must
  sit far above the shuffled distribution; if shuffled linkage
  recovers a comparable rate, the bridge fails and that is
  reported before any prediction result.
- **Shuffled lag control:** within-form permutation of lag on
  the holdout set (999 permutations, seed 105), with the
  predictor recomputed from permuted lag using the training
  cell statistics and cap, coefficients fixed, gives the null
  distribution of the AUC increment when lag carries no
  unit-level information; reported alongside the bootstrap.
- The no-amendment-route negative control remains not
  constructible inside this dataset for 10-K/10-Q (both forms
  have an amendment route; forms without one are outside
  face-financial coverage) and is recorded as not run, with
  that reason, rather than replaced by a looser control.

## Calibration defects and limitations, stated in advance

- Amendment-with-numeric-change is still not synonymous with
  error correction: a numeric change may be a reclassification,
  a subsequently-available-information update, or a Part III /
  exhibit amendment that also touches a value. The primary
  outcome is narrower than Study 101's amendment outcome, not
  a proof of restatement.
- Only the *first* linked amendment's numeric change defines
  the primary outcome and share-changed. A numerically inert
  first amendment followed by a numeric second amendment is
  coded 0; Study 101 found a mean of 1.12 amendments per
  amended unit, so this is a stated, bounded misclassification,
  and the count of units with two or more linked amendments
  is reported.
- The Financial Statement Data Sets contain submissions with
  XBRL face financials. Amendments without XBRL face financials
  are invisible; rates are lower bounds on EDGAR rates, and
  differential invisibility by lag would bias the prediction
  in an unknown direction.
- Lag is confounded by fiscal calendar, filer-status deadlines
  (conditioned via `afs` and form, in both the competitor and
  the predictor's standardisation), industry, and registrant
  complexity, none fully observed in `sub.txt`. Pre-period
  volume and `nciks` are the size proxies the file offers;
  audit and reporting cost proxies are absent. This is a
  prediction test, not a causal estimate.
- Period matching assumes the amendment carries the original
  period end date. Amendments restating a period under a
  changed period date will not link; the shuffled control and
  the count of unlinked amendments bound what linkage misses.
- Expected scale, from Study 101 rates applied to a similar
  cohort size (a planning expectation, not an outcome):
  roughly 12,000 units, roughly 1.5% numeric-change prevalence,
  roughly 90 holdout events. At that prevalence AUC differences
  are compressed, which is part of why the 0.02 failure term
  is binding. The cleaned increment in Study 101 was +0.0414
  for plain amendment and +0.0428 for numeric-change amendment
  (both exploratory); the registered expectation is an
  increment of that order, and anything below 0.02 fails.
- One fresh cohort, two quarters, one year earlier than Study
  101. Registrants recur across the two studies, so this is a
  fresh-unit, fresh-outcome replication, not a fresh-population
  one. Transport to other years and to 20-F filers is untested.

## Reporting

Results are written to `EMPIRICAL_RESULTS_105.md` in this
directory whether they confirm or falsify, with: this
registration's SHA-256; extraction log (URLs, bytes, hashes);
cohort flow (rows in, exclusions, duplicates, final units,
registrants, unmeasurable-linked exclusions); linkage,
amendment, numeric-change, and inert rates; latency and
share-changed distributions; control results; simpler versus
full held-out AUC pooled and by form with cluster-bootstrap
intervals; the three Holm family results; the failure-term
verdict stated plainly; descriptive secondaries and labelled
exploratory sensitivities; and every deviation from this
registration. Analysis code and machine-readable results
(JSON) are kept with this registration. The analysis is run
once as registered; code defects found before the run are
fixed before it, and any defect found after it is reported as
a deviation with both versions if recomputed.
