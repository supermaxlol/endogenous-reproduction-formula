# Preregistration Addendum: SEC Cross-Quarter Correction Linkage (B-P1)

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: registered and hashed before any quarter other than the
already-analysed 2025Q2 bridge quarter is downloaded or examined.
This addendum makes prediction B-P1 of
PREREGISTRATION_REAL_MEASUREMENT.md concrete. No prediction claim
beyond B-P1 as specified here will be made from this run, and
nothing here rescues the falsified dwell-by-memory result or the
withdrawn memory and reflexive-benefit claims. Brake remains
conditional; audit is a retained simulation signature being taken
to real records, not a confirmed real-world effect.

## Deviation logged before outcomes

The parent registration says holdout quarters after the bridge
quarter (2025Q2). A 24-month amendment window for originals filed
after 2025Q2 is not yet observable, so that wording cannot be run
as written. The bridge quarter was used only for filing-lag and
`prevrpt` bridge quantities; no amendment outcome was examined in
any quarter. This run therefore uses originals from quarters
before the bridge quarter with a complete 24-month window, and a
holdout disjoint in both time and registrant. This is a deviation
from the parent wording, recorded here before outcomes, not
absorbed silently.

## Data

SEC Financial Statement Data Sets, quarterly zips from
https://www.sec.gov/files/dera/data/financial-statement-data-sets/
(YYYYqN.zip), downloaded 15 December 2026, each hashed (SHA-256)
in the results file. Originals: dataset quarters 2019Q1-2022Q4
(16 quarters, satisfying the registered at-least-eight-quarters
pooling). Amendment search: dataset quarters 2019Q1-2024Q4, so
every original has a full 730-day window. Only `sub.txt` is read
for linkage; `num.txt` is read only for submissions in linked
original-amendment pairs.

Known measurement limit, stated in advance: the Financial
Statement Data Sets contain XBRL face-financial submissions.
An amendment without XBRL face financials, or filed on a form
outside this dataset, will not appear. The outcome is therefore
"amendment visible in this record system", not "any correction".
If linkage rates are implausibly low against amended-form counts,
that is a bridge failure assigned to measurement, reported as
such, and no prediction claim is made.

## Cohort and linkage rules (frozen)

- Original: `form` in {10-K, 10-Q}, valid `period` and `filed`
  dates, filing lag `filed - period` in [0, 365] days.
  Duplicate originals with the same (`cik`, `period`, `form`):
  keep the earliest `filed`, tie-break smallest `adsh`.
- Amendment: `form` = original form + "/A", same `cik`, same
  `period` exactly, `filed` strictly after the original `filed`
  and at most 730 days after it. Earliest such amendment only.
  Correction latency = amendment `filed` minus original `filed`,
  in days.
- Outcome 1: amended within 730 days (binary).
- Train set: originals in dataset quarters 2019Q1-2020Q4 with
  even `cik`. Holdout set: originals in 2021Q1-2022Q4 with odd
  `cik`. Disjoint in time and registrant; evaluated once.
  Originals in neither set are used only for bridge counts
  (linkage rates, latency distribution), not for fitting or
  evaluation.

## Primary family (two tests, Holm, family alpha 0.01)

- **B-P1a, lag predicts correction.** Logistic regression.
  Simpler model (registered first): form (10-K indicator), `afs`
  filer-status categories (missing as its own category),
  submission volume (count of all submissions by the same `cik`
  in the same dataset quarter, log1p), calendar quarter-of-year
  dummies. Full model adds `log1p(lag days)` and its interaction
  with the 10-K indicator. Primary statistic: holdout AUC(full)
  minus AUC(simpler). Failure term, from the parent
  registration: increment below 0.02 fails, regardless of
  significance. One-sided p-value for increment > 0 by
  registrant-cluster bootstrap on the holdout (2,000 resamples,
  seed 20261215).
- **B-P1b, correction latency predicts revision size.** Among
  linked pairs, revision size from `num.txt`: rows with empty
  `segments` and empty `coreg`, `ddate` equal to the original
  `period`, matched between original and amendment on
  (`tag`, `ddate`, `qtrs`, `uom`), original value nonzero,
  duplicate keys within a submission keep the first row.
  Per pair: mean over matched tags of
  min(|amended - original| / |original|, 10); pairs need at
  least 10 matched tags. Outcome: log1p of that mean.
  Lag-only model: form, `log1p(lag)`. Full model adds
  `log1p(correction latency)`. Fit on train pairs, evaluate
  held-out R-squared increment on holdout pairs. Failure term:
  increment at or below 0 fails. One-sided p-value by
  registrant-cluster bootstrap on holdout pairs (2,000
  resamples, seed 20261215). Share of matched tags changed by
  more than 0.1% relative, median and maximum scaled change,
  and the share of pairs with zero revision are reported as
  bridge/descriptive quantities, not as substitute primaries.

## Controls (must behave, or the result is not interpreted)

- Shuffled linkage: permute `cik` among amendment rows within
  (form, dataset quarter), 20 repetitions, seed 20261215. The
  shuffled match rate to originals must be far below the true
  match rate; if it is not, linkage is not specific and no
  prediction is interpreted.
- Placebo period: match amendments to originals of the same
  `cik` and base form whose `period` is the amendment period
  shifted by +365 days. This rate must be far below the true
  rate.
- Shuffled lag: permute lag within (form, dataset quarter) in
  the holdout, 200 repetitions, rescore the frozen full model.
  The AUC increment distribution must centre near zero; the
  true increment is reported against it.

## Bridge quantities reported regardless of outcome

Originals and amendments counted per quarter and form; linkage
rate overall and by form; share of amended forms with no
matching original in the cohort; correction-latency
distribution; filing-lag distribution by form in the pooled
cohort; `num.txt` matched-tag counts per pair; share of linked
pairs with no numeric change; achieved registrant counts and
event counts in train and holdout (filings are never used as n
for power claims).

## Reporting

Results publish in the same place at the same prominence
whether they confirm or falsify. A failed primary withdraws the
corresponding benefit claim in this domain; secondary or
exploratory quantities cannot promote it. No audit-lag claim is
made from lag alone without the linkage outcome.
