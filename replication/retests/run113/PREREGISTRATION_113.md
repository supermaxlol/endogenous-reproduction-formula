# Pre-registration 113: filing lag and numeric-change amendment, on twenty-four unused quarters

Author: Shehzad Ahmed, Dhaka, 25 December 2026.

Status: confirmatory retest of Study 105 under `RETEST_PLAN_2026-12-25.md`,
section A1. Written and hashed before any member for this study was extracted
and before any outcome in this cohort was examined. The quarters named below
have never been used as a cohort in this programme. Study 101 used 2023Q1 and
2023Q2 originals. Study 105 used 2022Q1 and 2022Q2 originals. This study uses
2015Q1 to 2020Q4 originals. The 2022 quarters appear here only as
amendment-follow quarters, which contain different filings, not as cohort
quarters.

## 1. Why this retest exists

Study 105 was supported as registered: the gain in AUC for
amendment-with-numeric-change was +0.0492 with a registrant-cluster bootstrap
95% interval of +0.0157 to +0.0869. That interval is consistent with a gain that
barely clears the registered failure term of 0.02 and with one four times larger.
The binding quantity was the number of held-out amendments that changed a
number, which was 75.

To separate those two readings, the standard error must fall to about the
registered size divided by 3.86 (2.576 + 1.282), that is to about 0.0052, which
is roughly twelve times the information. Twelve times the two-quarter cohort is
twenty-four quarters. That is the only reason for the window below. It was
chosen by arithmetic before any new file was fetched.

## 2. Data

- Source: US Securities and Exchange Commission, Financial Statement Data Sets,
  `https://www.sec.gov/files/dera/data/financial-statement-data-sets/{quarter}.zip`.
- Members: `sub.txt` for every quarter from 2014Q3 to 2022Q4, and `num.txt` for
  every quarter from 2015Q1 to 2022Q4, both taken by HTTP Range request from the
  published archives. `num.txt` is streamed and filtered to the rows of the
  filings in this study; it is never stored whole.
- Archive sizes were recorded by HEAD request before extraction and are saved in
  the study folder. The thirty-two archives for 2015Q1 to 2022Q4 total about
  2.84 GB; the smallest is about 63 MB and the largest about 111 MB.
- Every extracted member is recorded with its URL, byte counts and SHA-256.

## 3. Cohort

- **Unit:** one original filing, keyed by registrant, period and form. Forms
  `10-K` and `10-Q` only. Where the same registrant, period and form appear more
  than once, the earliest filing is kept and the rest are dropped.
- **Cohort quarters:** 2015Q1 to 2020Q4, twenty-four quarters.
- **Exclusions, fixed here:** a filing with a missing period or filing date, and
  a filing whose lag falls outside 0 to 365 days.
- **Amendments:** forms `10-K/A` and `10-Q/A` filed after the original and
  within 730 days of it, linked on registrant, period and base form, tracked
  through 2022Q4. The earliest qualifying amendment is the one used.

## 4. Predictor and competitor

- **Predictor:** filing lag, the days from period end to filing date,
  standardised within form by filer-status cells that have at least 50 training
  rows, and capped at plus or minus 3. Cells with fewer training rows fall back
  to the form-level mean and standard deviation. This is Study 105's registered
  predictor, unchanged.
- **Cleaned competitor:** form, filer status, and the logarithm of the
  registrant's pre-period volume, counted as non-amended filings by that
  registrant in the two quarters before the filing's own quarter. A competitor
  column with no variation in training is dropped, as in Study 105.
- **`log_nciks` is excluded.** Study 105 found after its registered run that the
  log registrant count on the filing separates the training outcome. A variable
  that can be read off the filing being predicted does not belong in a clean
  competitor, so it is dropped here in advance rather than sensitivity-tested
  afterwards.

## 5. Outcome

- **Primary outcome:** amendment with a numeric change within 730 days. An
  amendment counts as a numeric change when at least one matched face value
  differs from the original.
- **Matching:** original and amendment values are matched on tag, date,
  quarters, unit of measure, segments and co-registrant. Values below 1 in
  absolute size in the original are dropped. At least 10 matched values are
  required before the share changed is computed.
- **Secondary outcome:** the share of matched values changed, used for the
  latency relationship in section 7.

## 6. Grouping, split and estimate

- **Cluster:** the registrant. Every standard error and every interval is drawn
  by registrant.
- **Holdout:** registrants are split in two by `sha256("113:" + cik)`, so the
  split is fixed by the registrant's identifier and not by any outcome. The
  model is fitted on one side and judged on the other. The salt differs from
  Study 105's, so the two splits are independent.
- **Primary statistic:** the gain in held-out AUC for the primary outcome from
  adding the lag feature to the cleaned competitor.
- **Intervals:** registrant-cluster bootstrap, 2,000 resamples, seed 113, 95%
  and 99% percentile intervals reported.
- **Coefficient test:** the lag coefficient in the full model, with
  cluster-robust standard errors by registrant.

## 7. Family and decision rule

The family has three tests, at family alpha 0.01 with Holm correction:

1. the held-out AUC gain for amendment-with-numeric-change;
2. the lag coefficient, one direction, positive as registered;
3. Spearman rho between correction latency and the share of matched values
   changed, over measurable linked pairs, with a registrant-cluster bootstrap.

**Counts as support only if all of the following hold:**

1. the point estimate of the AUC gain exceeds the registered failure term of
   0.02;
2. the lower end of the 99% registrant-cluster bootstrap interval for the gain
   also exceeds 0.02;
3. the lag coefficient is positive with cluster-robust p below 0.01;
4. the secondary rho is positive and passes Holm at family alpha 0.01;
5. the realised number of held-out numeric-change amendments is at least 900,
   the figure the power arithmetic in section 1 requires.

**Anything else is reported as not supported.** If condition 5 fails but the
rest hold, the result is reported as supported at reduced power, with the
realised count and the implied standard error stated in the first paragraph. If
the realised count falls below 700 the result is reported as inconclusive
whatever the estimate, because the test could not then detect a gain of 0.02
with 90% probability.

A gain that is positive but does not clear 0.02 is a failure of this claim as
registered. It will not be relabelled as partial support.

## 8. Rule for unclear cases, fixed now

1. An amendment with fewer than 10 matched face values is **unmeasurable**. The
   unit still counts as amended, but its share changed is missing.
2. In the primary outcome an unmeasurable amendment counts as **not** a numeric
   change. This is Study 105's rule, kept.
3. Two sensitivity runs are reported beside the registered one: all unmeasurable
   amendments counted as numeric changes, and all unmeasurable units dropped. If
   either changes the verdict in section 7, the result is reported as
   inconclusive.
4. A unit whose original filing has no numeric rows at all is reported
   separately and treated as unmeasurable by rule 2.
5. Ties in the AUC comparison, to the fourth decimal, count as no gain.

## 9. Controls

- **Shuffled predictor:** the lag feature is permuted **within form by
  filer-status cells**, which is the level at which it is standardised. Study
  105 permuted at the wrong level, and that defect is corrected here. At least
  200 shuffles are run, so the smallest attainable p-value is below 0.01.
- **Shuffled linkage:** amendments are reassigned at random among cohort units
  within quarter, as a check that the linkage itself carries the signal.
- **Placebo window:** the same test with the amendment window moved to days 731
  to 1460 after the original filing, where the registered claim predicts no
  gain, is reported for the quarters where that window is observable.

## 10. Stop rule

This runs once. A failure is reported as a failure, in the same words as a
success would be. No re-specification, no second window, no change of outcome,
no dropping of quarters after the estimate is seen. If the extraction fails
part-way, the quarters already taken are reported and the study is marked
incomplete rather than analysed on a shortened window.

## 11. What this cannot show

The claim under test is about prediction, not about cause. A gain in AUC says
that filing lag carries information about later numeric correction, not that
late filing causes correction. The cohort is twenty-four quarters of one
country's filings under one disclosure regime. Nothing here speaks to the
theorems in this repository, and nothing here revives a claim that the
programme has already withdrawn.

## 12. Hash

The SHA-256 of this file at the moment it was committed, before any member for
this study was extracted, is recorded in the commit that adds it. The commit
message carries the hash of the text above this section.
