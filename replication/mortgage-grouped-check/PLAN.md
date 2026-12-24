# Plan: mortgage error ranges by whole lender and county

Shehzad Ahmed. Written 25 December 2026, before any grouped error
range was computed on real data.

## Why this check is needed

Three tests used US mortgage applications: Study 102 (Vermont and
Wyoming), Study 104 (Maine and Montana) and F8 (New Hampshire and
Idaho). Each one compared two models of loan denial. One model used
averages for the lender and the county. The other used extra details
about the loan. The main number is the crossover: how much the group
averages help in wide problems, minus how much they help in local ones.

All three tests worked out their error ranges by redrawing single
applications. Applications to the same lender are probably alike, and so
are applications in the same county. If so, the published ranges are too
narrow. This check redraws whole lenders and whole counties instead.

## What is already known

This is a check after the fact, not a new confirmatory test. Every
estimate and every original range in these three tests is already known
and published here. Study 104 passed all its terms. Study 102 and F8
passed some and missed others. What is not known is how wide the ranges
become after grouping. The check can weaken the earlier results. It
cannot upgrade them.

## Data

Six public files from the HMDA Data Browser, each limited to loans that
were made or denied. Vermont and Wyoming, 2022 and 2023. Maine and
Montana, 2023 and 2024. New Hampshire and Idaho, 2024 and 2025. The
SHA-256 value recorded for each file in the original tests is written
into the script.

The files have to be downloaded again. If the provider has revised a
file, its hash will not match. That will be reported, and the rule under
"When a test is not redone" applies.

## What is computed

1. Each original script is run unchanged, up to the line where its own
   redrawing starts. This gives the original predictions, outcomes and
   the split into wide and local problems. Nothing is refitted in a new
   way.
2. Whole lenders in the test year are redrawn 5,000 times. The same is
   done for whole counties, and for each lender and county pair. The
   predictions stay fixed, as in the original tests. One draw is used
   for both wide and local problems, because a lender can appear in both.
3. The three results are combined with the usual two-way formula:
   variance by lender, plus variance by county, minus variance by pair.
4. The standard error used for decisions is the largest of four: the
   two-way value, the lender value, the county value and the originally
   published value. So this check can never report a narrower range than
   the original.
5. Ranges and p-values use the t distribution. Its degrees of freedom
   are the smaller of the number of lenders and counties, minus one.
6. The seed is 20261225.

The terms are the registered ones: the crossover, the gain in wide
problems, the loss in local problems and, for 104 and F8, the
calibration gain. The comparison with shuffled labels did not redraw
applications, so its recorded p-value is kept. It stays in the same Holm
family, at the same 0.01 level. The smallest sizes that count are also
unchanged: 0.02 for the crossover and 0.01 for the gain in wide problems.

These are reported as description only: the lender and county values on
their own, how concentrated the applications are, and the lowest and
highest crossover after leaving out one lender or one county at a time.

## How the results will be read

**Study 104**

- If all five terms still pass, its pass survives grouping.
- If the crossover fails, its pass does not survive grouping. The paper
  will say so in the abstract and wherever it lists the three tests that
  passed everything.
- If the crossover passes but another term fails, the paper will say
  that the pass is only partly kept, and will name the lost term.

**Study 102 and F8**

- The question is whether the terms that passed before still pass. Any
  term that is lost will be named.

**Unclear results**

- If a term stops passing and its new 95% range includes zero, the
  reading is "cannot tell". It is not evidence of no effect.
- If a term stops passing but its range stays above zero, the reading is
  "above zero, but short of the registered threshold".

**The drop from 104 to F8**

- The crossover fell from 0.053 to 0.013. The two new standard errors
  will be combined as if the tests were independent. This is not quite
  true, because some lenders appear in both.
- If the drop is more than 1.96 combined errors, it is larger than
  grouped noise. Otherwise the reading is "cannot tell".

The registered outcomes in the record will not be relabelled. Study 104
will still be listed as passing its registered test, with the result of
this check beside it.

## When a test is not redone

- If the file hashes match, the rebuilt fit must give the recorded
  counts exactly and the recorded AUC values to within 0.000001 (0.0001
  for Study 102, which used a less exact fitting routine). If it does
  not, that test stops there and this is reported.
- If a hash does not match, the test goes ahead only if the gain in wide
  problems and the change in local problems both come within 0.002 of
  the recorded values. It is then labelled "revised data".

There is one run. If the code crashes before any result is written, the
fix will be described and the run repeated. No setting will be changed
after a result is seen.

## Limits

- The predictions are held fixed. The ranges do not cover the
  uncertainty from training the models on one year of lenders.
- Counties are few: 37, 72 and 56 were recorded in the three tests. Ranges
  built from few groups are rough.
- A few large lenders may supply many of the applications. The report
  will show how concentrated they are.

## Test of the code

The script was tested on made-up data only. The results are in
`selftest.json`. The test checks that the three original scripts run up
to the right line, that weighted AUC matches ordinary AUC, that single
rows give back the ordinary error, and that known lender and county
effects are recovered.
