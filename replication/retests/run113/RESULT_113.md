# Result of retest 113

One run, on 25 December 2026, at the registered settings: 2,000 registrant
bootstrap resamples, seed 113, 999 predictor shuffles, 200 linkage shuffles.
No re-specification, no second run.

Registration: `PREREGISTRATION_113.md`, sections 1 to 11, hash
`aadeccf9f362a26e1a54d64dcc75d87481f2ceec951792dfe3369d9567021b58`.
Amendment: `AMENDMENT_1_113.md`, hash
`4736f7da18ad4ec2bc46ae00110ad37cad0b9c28d912fbfb6bc0ece189d6e3d8`.
Addendum: `ADDENDUM_1_113.md`, hash
`c6cd6eb0e177a72547124fa66eb72a15cca4d4809412c5861788ecb4a122dd9a`.
All three were written and pushed before any value was matched.

## The verdict, in the registered words

**Not supported.**

The registration requires all five of the following. Four hold and one does
not, and the rule says that is a failure.

| Registered condition | Result | Holds |
|---|---|---|
| point estimate above the 0.02 failure term | AUC gain 0.0201 | yes |
| 99% cluster-bootstrap lower bound above 0.02 | lower bound 0.0114 | **no** |
| positive lag coefficient, cluster p below 0.01 | +0.355, SE 0.0375, p = 2.6e-21 | yes |
| positive rho passing Holm at 0.01 | rho 0.536, Holm p = 0 | yes |
| at least 900 held-out numeric-change events | 1,369 | yes |

The test had the power it was designed for. The bootstrap standard error is
0.00346, against the 0.00518 that 90% power at two-sided 0.01 for a 0.02 effect
requires. The failure is not a failure of power. It is a point estimate sitting
on the threshold: 49.2% of the bootstrap resamples fall at or below 0.02.

## The estimate against Study 105

| | Study 105 | Retest 113 |
|---|---|---|
| cohort | 2022Q1-2022Q2, 8 quarters of data | 2012Q1-2020Q4, 43 quarters of data |
| held-out units | 6,590 | 115,369 |
| held-out numeric-change events | 75 | 1,369 |
| competitor AUC | 0.608 | 0.659 |
| full-model AUC | 0.657 | 0.679 |
| AUC gain | 0.0492 | 0.0201 |
| 95% interval | 0.0157 to 0.0869 | 0.0135 to 0.0271 |
| 99% interval | 0.0052 to 0.1025 | 0.0114 to 0.0290 |
| bootstrap SE | 0.0186 | 0.0035 |

The gain did not vanish. It shrank, by a factor of about two and a half, and it
shrank into the bottom corner of Study 105's own interval. Everything in
105's interval above 0.029 is now excluded. The honest reading is that Study
105 measured a real effect and overstated its size, which is what a first pass
on 75 events does.

## Controls

- **Shuffled predictor, as registered** (999 permutations within form by
  filer-status cells, holdout column scrambled): shuffled mean **-0.0107**,
  SD 0.0023, maximum -0.0036, empirical p = 0.001. The real gain is above
  every one of the 999 shuffles.
- **Shuffled predictor, refitted** (200 permutations in both halves, model
  refitted, added by the addendum): shuffled mean **+0.0001**, SD 0.0009,
  maximum +0.0027, empirical p = 0.005. The real gain is above every shuffle
  here too.
- The addendum predicted the registered control's drift from its sign rule: the
  competitor's AUC is 0.659, above 0.5, so the registered control should centre
  **below** zero and be the permissive of the two. It centred at -0.0107, and
  the refit control, which has no such drift, centred at +0.0001. The
  prediction was written before the run and holds. The gain clears both.
- **Shuffled linkage** (200 permutations): true amendment rate 0.0203 against a
  shuffled mean of 0.0118, ratio 1.73, empirical p = 0.005. The linkage carries
  signal that random reassignment within quarter does not.
- **Placebo window, 731 to 1460 days**: 183,707 units in the quarters where
  that window is observable, 38 linked amendments, 36 measurable, **16 held-out
  events**. As registered, that is too few to estimate, so counts are reported
  and no placebo estimate is claimed. This is a real gap in the control, not a
  passed check: amendments that late are almost nonexistent in this data, so
  the placebo cannot discriminate.

## Sensitivities for unclear cases

Both registered sensitivities return the same verdict, and the registration's
flip test is negative.

| Coding of unmeasurable pairs | events | gain | 99% interval | verdict |
|---|---|---|---|---|
| counted as no change (primary) | 1,369 | 0.0201 | 0.0114 to 0.0290 | not supported |
| counted as change | 1,375 | 0.0201 | 0.0113 to 0.0288 | not supported |
| dropped (Study 105's registered set) | 1,369 | 0.0201 | 0.0114 to 0.0290 | not supported |

Only 14 of 4,650 linked pairs were unmeasurable, against a far higher share in
Study 105, because the cohort now sits in years with fuller XBRL coverage.
The coding of unmeasurable pairs cannot drive this result either way.

## Stability across the window

Per-year AUC gain, descriptive, each year fitted and tested within itself:
2012 0.0114, 2013 0.0153, 2014 0.0374, 2015 0.0425, 2016 0.0296, 2017 0.0476,
2018 0.0316, 2019 0.0051, 2020 0.0277.

No year is negative and none is near the pooled value by accident: the spread
is wide, from 0.005 to 0.048, on a few dozen to a few hundred events each. The
quarters the amendment added, 2012 to 2014, are in the same range as the
quarters that were registered first, so the extension did not import a
different effect. The amendment rate falls across the window, from 3.6% in
2012Q1 to 1.0% in 2020Q4, and the numeric-change rate with it, so the later
years contribute fewer events than the earlier ones.

A time holdout, training on the first twenty-four quarters and testing on the
last twelve, gives a gain of 0.0371 on 509 events, higher than the pooled
registrant split. That is exploratory and shares registrants across the split,
so it is not evidence for the claim.

## What this result is, and what it is not

It is one well-powered, pre-registered failure to clear a threshold that the
same programme chose in advance. The effect it measures is real by every
control the registration specified: the lag coefficient is positive with a
cluster p of 2.6e-21, the gain beats all 1,199 shuffles across the two
controls, and the latency correlation holds at rho 0.536 on 4,636 pairs from
2,629 registrants. What fails is the size claim. Filing lag predicts which
filings get a numeric correction, and it predicts it by about two points of
AUC, not by five.

It does not show that no larger effect exists in some other coding, cohort or
outcome. It shows that the one registered here, on the data this programme
registered it on, is about 0.02 and cannot be shown to be more.

The placebo window remains unestimated for want of events, so the specific
alternative it was meant to rule out, that any later amendment is equally
predictable, is untested rather than refuted.

Full record: `results/results113.json`. Pair-level table:
`results/pairs113.csv`, not committed, reproducible from the code and the
extraction logs.
