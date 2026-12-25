# Addendum 1 to the registration of retest 113

Written on 25 December 2026, after a synthetic test of the analysis code and
before any `num.txt` row for this study had been matched to a filing. Nothing
in the registered design changes. One control is added beside a registered one,
and one property of the registered control is written down so that nobody has
to discover it in the result.

## 1. What was observed when this was written

Only the output of `synth_test113.py`, which builds fake filings and fake
numbers with a known answer and runs the pipeline on them twice. No SEC value
had been matched, no model had been fitted on SEC data, and the only SEC
quantities seen were the `sub.txt` counts already recorded in
`COHORT_COUNTS_24Q_PREAMENDMENT.md` and in the cohort-stage record.

The synthetic run with a lag effect planted in it returned an AUC gain of
0.173, an empirical p of 0.016 against its own shuffles, and a shuffled-lag
mean of **+0.032**. The synthetic run with no effect planted returned a
shuffled-lag mean of +0.0003. Nine of ten assertions passed. The one that
failed was my own check that the shuffled control centres on zero.

## 2. Why the shuffled control did not centre on zero

The cause is in the control, not in the estimate. As registered and as coded,
the control scrambles the lag column in the holdout half and keeps the
coefficients that were fitted on the real lag. When the lag coefficient is
large, the scrambled column dominates the score, which drags the AUC towards
0.5 from wherever the competitor sat. In the synthetic data the competitor's
AUC was 0.465, below 0.5, so the drag towards 0.5 reads as a gain of about
three and a half points.

The sign of this drift is therefore fixed by the competitor, not by the
predictor:

- competitor AUC below 0.5 pushes the shuffled mean up, which makes the control
  harder to beat, so the test is conservative;
- competitor AUC above 0.5 pushes the shuffled mean down, which makes the
  control easier to beat, so the test is permissive.

Study 105's competitor sat above 0.5. If this retest's competitor does too, the
registered control is the permissive one of the two directions, and the result
has to be read with that in mind. Writing this down now, before the number
exists, is the point of the addendum.

## 3. What is added

A second version of the same control, `shuffled_lag_control_refit`, which
permutes the lag within the same form by filer-status cells in **both** halves
and refits the full model on the permuted training half. No coefficient fitted
on the real lag survives it, so its null expectation does not depend on where
the competitor's AUC sits. It runs at 200 permutations, the same floor as the
registered control.

## 4. What does not change

The registered control stays the one the stop rule reads, exactly as section 7
and section 9 of `PREREGISTRATION_113.md` state. The estimand, the predictor,
the competitor, the outcome, the split, the 0.02 failure term, the 900 and 700
event thresholds, the decision rule, the sensitivities, the linkage control,
the placebo window and the one-run rule are untouched. The refit control
cannot rescue a failed test and cannot condemn a passed one. If the two
controls disagree, both are reported, with this addendum as the explanation of
why they can.

## 5. Why not simply replace the registered control

Because it was registered and this retest exists to be read strictly. Swapping
a control after seeing a synthetic result, even a synthetic one, is the kind of
move the programme's own stop rules are written against. Reporting both costs
about a minute of compute and leaves the reader to judge.

Addendum text hash (sections 1 to 5), recorded before the run:
c6cd6eb0e177a72547124fa66eb72a15cca4d4809412c5861788ecb4a122dd9a
