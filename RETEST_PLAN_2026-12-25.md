# Retest plan: what the next round of tests must look like (25 December 2026)

This plan is written before any new data are downloaded and before any new
outcome is looked at. It covers the claims in the case series, states what each
retest would need, and names the ones that are closed. Nothing here lowers a
bar that a test already failed.

The rule used throughout: to have a 90% chance of detecting an effect at a
two-sided threshold of 0.01, the standard error must be about the effect divided
by 3.86 (2.576 + 1.282). Every target below is computed from a standard error
already reported in the case series, so the arithmetic can be checked without
new data.

The grouping unit comes first, not last. In each retest the unit of
independence is named here, the intervals are drawn by that unit from the start,
and the degrees of freedom come from the effective number of groups, not the
number of rows.

---

## A. Retests that can be run

### A1. Company filings, on quarters not yet used

- **Claim being retested:** an amendment that changes a reported number is
  followed by a measurable change in later reporting behaviour (test 105).
- **Why retest:** it passed as registered, but its interval for the gain runs
  from 0.016 to 0.087. That is consistent with a result that just clears the
  preset 0.02 and with one four times larger.
- **Binding quantity:** held-out amendments that changed a number. The passing
  test had 75.
- **Target:** a standard error about 3.5 times smaller, which is about twelve
  times as many such events, roughly 900.
- **Data:** US Securities and Exchange Commission, Financial Statement Data
  Sets, https://www.sec.gov/files/dera/data/financial-statement-data-sets/.
  Quarterly archives, several years rather than two quarters. In the recent
  quarters already inspected each archive is roughly 80 to 130 MB. The exact
  file list and byte sizes are to be reported before anything is fetched.
- **Fixed in advance:** the cleaned control (the outcome must not appear in any
  control variable, which is the mistake that sank test 101), the
  numeric-change outcome, and the preset size of 0.02.
- **Unit:** the company. Companies are held out, not filings. Intervals are
  drawn by company.
- **Counts as support only if:** the main test passes at 0.01 two-sided, the
  held-out-companies check passes, and the gain survives dropping the largest
  filer decile.
- **Reported as no support otherwise.** A null here would rule out a gain above
  roughly 0.02, not a small one.

### A2. The mortgage crossover, nationwide, with whole lenders held out

- **Claim being retested:** the crossover between applicant and lender
  characteristics (test 104).
- **Why retest:** it passed as registered, but with lender and county grouping
  only two of five terms hold. The grouped standard error for the crossover is
  0.0173 against a preset size of 0.02, so the test could not reliably clear its
  own threshold.
- **Target:** a standard error near 0.0052, which is about eleven times the
  information, or roughly 280 lenders of equal size against the 25 the test
  effectively had. More rows in the same states will not supply it. The
  shortage is in lenders.
- **Data:** public Home Mortgage Disclosure Act records,
  https://ffiec.cfpb.gov. A national extract rather than the six state files
  used before. These files are large, in gigabytes rather than megabytes. The
  exact file names and byte sizes are to be reported before anything is
  fetched, and the download is to be approved separately.
- **Fixed in advance:** the crossover is the single main result. No family of
  five terms, so no selection across terms.
- **Unit:** the lender, with counties as a second dimension. Intervals are drawn
  by lender and by county from the start, and the degrees of freedom come from
  the effective number of lenders, computed and reported with the result.
- **Counts as support only if:** the crossover clears 0.02 with the grouped
  interval excluding zero at 0.01 two-sided, the effective number of lenders is
  at least 200, and the result survives holding out whole lenders.
- **Reported as no support otherwise.** If the effective number of lenders comes
  out below 200 the test is reported as underpowered and not as a failure of the
  claim.

### A3. The stress-gene claim, in other species

- **Claim being retested:** genes needed under stress are the ones whose loss
  costs most under stress (test 103, passed at +0.303 against a preset 0.05).
- **Why retest:** the risk is transfer, not power. A pass in one organism says
  little about the next.
- **Data:** fitness data already public for many bacteria, from the Fitness
  Browser (Wetmore et al., 2015), https://fit.genomics.lbl.gov. Per-organism
  files are tens of megabytes. The file list and sizes are to be reported before
  fetching.
- **Unit:** the species. Species are held out, so the model is fitted on some
  and judged on others.
- **Fixed in advance:** the preset size stays at 0.05, so that a weaker effect
  elsewhere is reported as weaker and not quietly accepted.
- **Counts as support only if:** the held-out-species estimate clears 0.05 at
  0.01 two-sided, and the number of species with usable data is stated before
  the estimate is read.
- **Reported as no support otherwise,** including the case where it holds in
  some species and not others, which is reported as partial transfer with the
  species named.

---

## B. A design that needs a laboratory, not a dataset

### B1. Memory that separates dilution from elapsed time

The bacterial memory claim failed to be a test at all, because the two
explanations moved together: protein left in a cell and hours elapsed tracked
each other almost perfectly. No reanalysis of the existing recordings can
separate them.

A real contest varies the growth rate so that the two come apart, for example by
holding cells at different dilution rates and reading the response at matched
elapsed times. The plan must state the margin before the data exist: the
dilution model has to lead the elapsed-time model by a fixed amount, not merely
do as well. Without a stated margin a tie counts as a pass, which is what
happened the first time (0.831 against 0.829).

**Status: blocked on laboratory access.** This is a protocol, not a queued run.

---

## C. Claims that are closed

### C1. The court question, as designed

Detecting a difference between respondent appeals and government appeals as
small as the respondent effect itself would need roughly 800 times the
information in the government group. The government group had 7,539 cases
against 56,459. No feasible dataset supplies 800 times that, so the design is
finished rather than unlucky.

The programme's stop rule already requires a new registration on a new mechanism
or new data before this leg is touched again. Estimand variants on the same
mechanism are not allowed. A different question on these records, such as which
way a decision is corrected rather than whether it is, would need its own
registration and its own rival explanation. The pre-2015 edition test is
stopped, and the next-edition check stays on hold.

### C2. The farm claim

Detecting a difference of 0.2 between sharecropped and owner-farmed plots, given
a standard error of 0.21 from eight held-out villages, would need about 130
villages. The survey has eight. The programme's own stop rule closed this claim
after Holm correction (p = 0.466) and recorded that it must not be rerun as a
rescue. The arithmetic here says why that was right.

**What would reopen either:** evidence that does not involve the outcome. For
the courts, a count of usable cases per judge showing a spread below about 25%
of the average, or a design with many more judges. For the farm claim, a survey
with on the order of 130 independent villages. Lowering a bar because a test
failed is not allowed.

---

## D. The limit that no single retest fixes

One person designed, ran and judged every test in the case series. Nothing in
the method needs that. The same four checks, grouping, a named smallest size, a
power check and a direct test against the rival explanation, could be applied by
several analysts to a shared set of claims. That would turn a case series into
something that can carry a rate. This is an organisational step, not a
computation, and it is listed here so that it is not quietly dropped.

---

## E. Order of work and what is not yet permitted

1. This plan is saved and published before any new file is downloaded.
2. For each retest in section A, the file names, sources and byte sizes are
   reported, and the download is approved, before anything is fetched.
3. Each retest is registered with its thresholds, its grouping unit and its rule
   for unclear results fixed, in the same form as this plan, before the outcome
   is computed.
4. Each runs once. A failure is reported as a failure.

Nothing in section A has been downloaded or run as of the date of this plan. No
outcome from any new data has been looked at.

## Source of the figures

Standard errors, group counts and preset sizes are taken from the case series
draft and the saved results it cites, archived at
https://doi.org/10.5281/zenodo.25619455 (version 1.1.0). The power arithmetic in
this plan is reproduced by the checking script `check_numbers.py` in the Paper B
folder, which recomputes each multiplier from those saved standard errors.
