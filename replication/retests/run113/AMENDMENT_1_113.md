# Amendment 1 to Pre-registration 113

Author: Shehzad Ahmed, Dhaka, 25 December 2026.

Written after the cohort stage and **before any `num.txt` member for this study
was fetched**, before any numeric matching, before any model was fitted, and
before any outcome of any kind was computed. The analysis code was written
before the cohort stage was run and is unchanged by this amendment except for
the list of quarters.

## 1. What had been observed when this was written

Only `sub.txt` quantities, that is the cohort and the amendment linkage:

- 144,781 cohort filings over 2015Q1 to 2020Q4, from 9,323 registrants, after
  the registered exclusions;
- 2,368 of them amended within 730 days, an amendment rate of 1.64%;
- 1,197 of those amended filings in the holdout half, which holds 72,844
  filings from 4,686 registrants;
- amendment rates by cohort quarter falling from 2.49% in 2015Q1 to 0.96% in
  2020Q4;
- 27 filings amended in the 731 to 1460 day placebo window, in the quarters
  where that window is observable.

No value was matched between an original and an amendment. No AUC exists. No
coefficient has been estimated.

## 2. Why the registration has to change

Section 7, condition 5 of the registration requires at least 900 held-out
numeric-change events for a full-power verdict, and section 7 says that below
700 the result is **inconclusive whatever the estimate**.

In Study 101, 1.52 of every 2.82 amendments changed a matched value; in Study
105, 1.29 of every 2.47. Both are close to half. With 1,197 held-out amended
filings, the expected number of held-out numeric-change events is about 620 to
650. That is below the registered floor of 700.

So the registered window cannot reach its own bar. Running it would spend the
single permitted run on a result that the registration labels inconclusive
before it is seen. The honest repair is to widen the window now, while nothing
about the outcome is known, and to record exactly what was known when the
decision was made, which is section 1 above.

## 3. The change

**The cohort becomes 2012Q1 to 2020Q4, thirty-six quarters.**

The rule used, stated here rather than chosen afterwards: extend the cohort
backwards through contiguous quarters that this programme has never used as a
cohort, until the expected number of held-out numeric-change events clears 900.
No quarter inside the window is dropped. No quarter is chosen on any outcome.
The amendment window, 730 days, is unchanged, so the follow quarters become
2012Q1 to 2022Q4.

Expected effect, from the per-quarter rates in section 1: earlier quarters
amend more often than later ones, so twelve added quarters should roughly
double the number of amended filings and give about 1,100 to 1,200 held-out
numeric-change events, with an implied standard error near 0.0046, inside the
0.0052 the power arithmetic asks for. This is an expectation, not a result.

## 4. What is not changed

The predictor, the cleaned competitor with `log_nciks` still excluded, the
outcome and its matching rule, the minimum of 10 matched values, the holdout
split and its salt, the registrant as the cluster, the failure term of 0.02,
the 900 and 700 event thresholds, the whole decision rule in section 7, the
rule for unclear cases in section 8, the controls in section 9, the placebo
window, and the stop rule in section 10. One run, no re-specification.

## 5. Extra data this requires

- `sub.txt` for 2011Q3 to 2014Q2, twelve quarters, for the rolling pre-period
  volume of the added cohort quarters.
- `num.txt` for 2012Q1 to 2014Q4, twelve quarters.

Archive sizes for 2011Q3 to 2014Q4 were recorded by HEAD request before
extraction and are in `archive_sizes_early.json`. They total about 1.1 GB for
the twelve `num.txt` quarters added, on top of the 2.84 GB already recorded for
2015Q1 to 2022Q4. As before, no archive is stored whole: each `num.txt` is
streamed and filtered to this study's accession numbers.

## 6. The era difference this introduces

Inline XBRL coverage is thinner in 2012 to 2014 than in later years, because
smaller filers joined the data set later. Two things limit the effect. The
outcome already requires at least 10 matched face values, which drops thin
filings on both sides of a pair. And the result will be reported per year, so a
difference between the early and late parts of the window is visible rather
than hidden in a pooled number. If the early years behave differently, that is
reported, not smoothed.

## 7. Hash

The SHA-256 of sections 1 to 6 of this file, at the moment it was committed and
before any `num.txt` member was fetched, is recorded in the commit that adds
it:

    4736f7da18ad4ec2bc46ae00110ad37cad0b9c28d912fbfb6bc0ece189d6e3d8
