# Empirical Results 102: Nested Reporting Geometry on Real HMDA Records

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

**Added 25 December 2026.** The error ranges below redraw single
applications. When whole lenders and counties are redrawn instead, neither
of the two terms that passed still passes, and both ranges include zero.
See `replication/mortgage-grouped-check/RESULTS.md`. The registered
outcome is not relabelled.

## Verdict: partial — crossover confirmed, strong form not established

This study is the concrete run of prediction B-P2 from the
real-measurement preregistration: aggregation through an upper
layer (institution, county) predicts denial better than flat
unit reporting only where the signal is global or divided
across units; where the signal is local, flat matches or beats
nested; the crossover is the prediction; shuffled layer
assignment must do worse than true grouping.

On 2023 Vermont and Wyoming mortgage applications, with models
trained on 2022, the crossover was present and passed the
registered multiplicity threshold: the nested-minus-flat AUC
difference was +0.0175 where signal was registered as global
and −0.0151 where signal was registered as local, a crossover
contrast of +0.0326 AUC (95% bootstrap interval +0.0135 to
+0.0533, Holm-adjusted p = 0.0023 in a family of four at
alpha 0.01). The local flat advantage also passed
(+0.0151 AUC, Holm p = 0.000027). Two registered terms did
not pass: the global nested advantage on its own
(Holm p = 0.039) and the shuffled-grouping contrast
(Holm p = 0.039), the latter because 50 permutations give an
empirical p-value floor of 1/51 = 0.0196, which cannot pass a
Holm family at alpha 0.01 however large the gap — a design
error in the registration, owned below. Under the registered
support terms this is therefore **partial / relative support**,
not support for the strong claim. The magnitude floors were
met (crossover 0.0326 against a floor of 0.02; global
advantage 0.0175 against a floor of 0.01); the significance
terms were not all met.

Scope: this tests reporting geometry for predicting mortgage
denial in two small states. It is not a test of consciousness,
of the five-organ architecture, or of economies in general.

## Registration

Preregistration (`PREREGISTRATION_102.md`, SHA-256
`d4808c2f210825e041ec6bc4ccec39a2d24ae5f1fcf08cb68d679ea9a2ad61e3`)
was written and hashed before any HMDA outcome data for these
states and years were downloaded. Only documentation and
column-name verification preceded it. The analysis code was
also written before download (original SHA-256
`df936784aa4d935229d2a8b90ac406e1ec38332737546c967910776f5e8342b8`;
one header-name amendment described under Deviations gives
`937efcf4647f5928822465daaf8ee2cd4a4cc118944c2a7d4e2cbe89d7cbad62`).

Registered design, in brief:

- Outcome: denied (`action_taken = 3`) against originated
  (`action_taken = 1`); all other action codes excluded at the
  request stage.
- Holdout: temporal. Train on 2022, test on 2023. The upper
  layer is last year's county and institution reporting
  applied to this year's applications.
- Equal budget: both models are L2-penalised logistic
  regressions (lambda = 10 on standardised features, intercept
  unpenalised) with the same 8 core unit features (log income,
  log loan amount, log property value, loan-to-value ratio,
  debt-to-income ratio at band midpoints, applicant age band
  midpoint, log loan term, Wyoming indicator) and exactly 16
  features each. The flat model spends its remaining 8 on
  unit-level detail (loan type, loan purpose, subordinate
  lien, non-primary occupancy). The nested model spends its
  remaining 8 on county means and institution (LEI) means of
  debt-to-income ratio, loan-to-value ratio, log income, and
  log loan amount.
- Layer aggregates use training data only: leave-one-out means
  for training rows, full training-period group means for test
  rows, shrunk toward the state mean (county) or overall mean
  (institution) with weight n/(n+20). No group denial rate
  from any period is a predictor; the layer carries covariate
  aggregates only, so the test cannot pass by memorising last
  year's group outcomes.
- Post-decision fields (interest rate, rate spread, loan
  costs, purchaser type, denial reasons, underwriting-system
  fields) and demographic fields are excluded from predictors.
- Local versus global strata are defined from covariates and
  training-period group means only, with no outcome in either
  year entering the definition. The global score measures how
  extreme a row's county and institution means are relative to
  state and overall training means; the local score measures
  how atypical the row itself is within its county and
  institution. Training medians split the test set.
  **Global stratum:** global score above the training median,
  local score at or below it. **Local stratum:** the reverse.
- Primary family: four one-sided contrasts (crossover, global
  advantage, local flat advantage, true grouping against 50
  shuffled groupings), Holm-corrected at family alpha 0.01.
  AUC differences are bootstrapped over test rows within
  stratum (2,000 resamples, seed 20261215).
- Failure terms registered in advance: crossover at or below
  zero, failure under Holm, or shuffled grouping matching true
  grouping withdraws the nested-reporting benefit claim for
  this substrate; fewer than 100 denials in either primary
  stratum would make a null uninformative. Support required
  all four contrasts to pass Holm, crossover at least 0.02,
  and global advantage at least 0.01.

## Data

Source: FFIEC/CFPB HMDA Data Browser API, public download.
Registered request:

`https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=VT,WY&years=2022,2023&actions_taken=1,3`

That request returned HTTP 200 and 38,332 rows, but every row
was activity year 2022: the multi-year parameter delivered
only the first year. A single-year request for 2023
(`states=VT,WY&years=2023&actions_taken=1,3`) was then made,
once, to complete the registered temporal design; it returned
26,385 rows. Combined file: 64,717 rows, 99 columns.
SHA-256 hashes: 2022 file
`2ad7a03696c5a7fc98cc15a854f165360b051727cf529f811758dbed8578d24e`
(14,657,105 bytes); 2023 file
`62fffbfb3ca879e8c6aa5962df5d756b82a894364f8a845ea18452f8cc3b1073`
(10,090,745 bytes); combined file
`79cf5cd8479171871dd83102b44943d3019f071ae2a033d3674c6e16b5710420`.

After excluding 597 rows with missing county or institution
identifier: training set 37,893 applications from 2022
(Vermont 20,030; Wyoming 17,863; 37 counties; 524
institutions; 6,817 denials, 18.0%); test set 26,227
applications from 2023 (Vermont 13,887; Wyoming 12,340;
37 counties; 487 institutions; 5,551 denials, 21.2%).
Institutions unseen in 2022 account for 1.5% of test rows;
every test county was seen in training. Both primary strata
far exceed the registered 100-denial informativeness floor
(global 880 denials; local 1,666), so the result is
informative in both directions.

Core-field missingness was similar across years (training /
test): income 5.6% / 4.2%, property value 5.5% / 6.4%,
loan-to-value 8.8% / 9.7%, debt-to-income 8.1% / 8.4%,
age 2.5% / 2.4%, loan term 4.6% / 5.2%, loan amount 0%.
Missing core values were median-imputed from training data in
both models, as registered.

## Primary results

Held-out 2023 performance by stratum:

| Stratum | n | Denials | Denial rate | AUC flat | AUC nested | Nested − flat | Log-loss flat | Log-loss nested |
|---|---|---|---|---|---|---|---|---|
| Global (primary) | 5,572 | 880 | 15.8% | 0.6814 | 0.6990 | **+0.0175** | 0.4094 | 0.4144 |
| Local (primary) | 7,070 | 1,666 | 23.6% | 0.7977 | 0.7827 | **−0.0151** | 0.4373 | 0.4600 |
| Both high (secondary) | 7,051 | 2,250 | 31.9% | 0.8052 | 0.8051 | −0.0000 | 0.5088 | 0.4932 |
| Both low (secondary) | 6,534 | 755 | 11.5% | 0.6723 | 0.6550 | −0.0173 | 0.3452 | 0.3431 |
| Overall (secondary) | 26,227 | 5,551 | 21.2% | 0.7648 | 0.7630 | −0.0019 | 0.4276 | 0.4301 |
| Sparse unit, ≥2 core fields missing (secondary) | 2,427 | 763 | 31.4% | 0.7189 | 0.7250 | +0.0061 | 0.6064 | 0.5989 |

Primary family, Holm-corrected at alpha 0.01:

| Contrast | Estimate (AUC) | 95% bootstrap interval | Raw one-sided p | Holm p | Passes 0.01 |
|---|---|---|---|---|---|
| Crossover: global difference − local difference | +0.0326 | [+0.0135, +0.0533] | 0.00076 | 0.0023 | Yes |
| Global: nested − flat | +0.0175 | [−0.0015, +0.0372] | 0.037 | 0.039 | No |
| Local: flat − nested | +0.0151 | [+0.0082, +0.0215] | 0.0000067 | 0.000027 | Yes |
| True grouping − shuffled grouping (global stratum) | +0.0845 above shuffled median | — | 0.0196 (floor 1/51) | 0.039 | No |

Shuffled grouping control: across 50 permutations of training
county labels and institution labels (independently permuted,
group sizes preserved, aggregates recomputed, model refitted,
strata held at true grouping), nested AUC in the global
stratum had median 0.6145, range 0.6096 to 0.6201, against
0.6990 for true grouping. Overall shuffled nested AUC had
median 0.7228 (range 0.7214 to 0.7243) against 0.7630 true.
Substantively, shuffled grouping did far worse — the true
layer carries locality, and the gap (0.079 AUC above the best
shuffle in the global stratum) is not marginal. Formally, the
contrast fails the registered Holm term because 50
permutations cannot produce an empirical p below 0.0196. That
is a registration design error: the permutation count should
have been set so the floor could clear the family threshold.
The count was not increased after seeing the result, and the
formal verdict stands as registered. A future registration
should use at least 1,000 permutations.

## Calibration: ranking crosses over, levels do not

Log-loss does not follow AUC. In the global stratum the
nested model ranks better but calibrates worse (log-loss
0.4144 against flat 0.4094; mean predicted denial 21.0%
against 15.8% observed, where flat predicts 17.2%). In the
local stratum flat wins on both measures. Overall the nested
model is slightly worse on both (AUC −0.0019, log-loss
+0.0025). The denial rate rose from 18.0% in 2022 to 21.2%
in 2023, and both models underpredict overall (flat 18.8%,
nested 19.6% mean predicted against 21.2% observed), but the
layer aggregates, fitted to 2022 county and institution
composition, misplace level across the year boundary in the
global stratum specifically. A reporting layer that ranks
better where signal is global but misstates level there is a
weaker result than the AUC crossover alone suggests, and it
is reported as such.

Secondary patterns, exploratory only: where both scores are
high the models tie on AUC (0.8052 against 0.8051) with
nested better on log-loss; where both are low, flat wins AUC
by 0.0173 — a typical application in a typical layer is
better served by unit detail than by layer means, which is
consistent with the locality claim but was not a registered
contrast. In the sparse-unit stratum (two or more core fields
missing) nested is ahead on both AUC (+0.0061) and log-loss,
consistent with the registered expectation that layer
reporting helps where unit signal is sparse; this stratum is
secondary and cannot promote the primary verdict.

## Interpretation

What is established in this substrate: the sign of the
nested-versus-flat difference flips with the registered
locality of the signal, in the registered direction, at a
magnitude above the registered floor, and the flip survives
Holm correction at 0.01. Flat reporting is significantly
better where the application is atypical within its layers.
True grouping is far better than shuffled grouping in raw
terms. What is not established: that nested reporting beats
flat reporting in the global stratum at the registered
significance standard on its own (point estimate +0.0175,
interval including zero), that the shuffled contrast passes
formally, or that the layer improves calibrated prediction
across a year boundary — on log-loss it does not.

The honest label is therefore partial: relative crossover
confirmed, strong nested-benefit claim not established in
this substrate. The claim is not withdrawn — the registered
withdrawal terms (crossover at or below zero, crossover
failing Holm, shuffled matching true in substance) did not
occur — but it is not promoted either. The next test of B-P2
should be registered on fresh data (a later year pair or
different states) with a permutation count that can clear the
family threshold, and should register a calibration term
alongside AUC so the level failure found here is part of the
prediction rather than a postscript.

## Deviations and errors, logged

1. **Multi-year request delivered one year.** The registered
   request with `years=2022,2023` returned only 2022 rows.
   Before the cause was diagnosed, the analysis ran its
   registered fallback split on that file, producing a
   non-registered pooled-2022 analysis (stratified 70/30
   within 2022: train 26,525, test 11,368; crossover +0.0314,
   Holm p = 0.072; global advantage +0.0253, Holm p = 0.072;
   local flat advantage +0.0061, Holm p = 0.127). Those
   numbers are disclosed here and discarded; no parameter,
   feature, stratum definition, or threshold was changed
   because of them. The 2023 file was then fetched with a
   single-year request — one alternative attempt — restoring
   the registered temporal design exactly, with 2023 as a
   fresh test year. This differs from the registered fallback
   clause (2023-only stratified split), which was written for
   a failed download; restoring the primary design was chosen
   over the fallback because the primary design was the
   registered test and its test year remained unseen.
2. **Column name.** The downloaded header names the
   loan-to-value field `loan_to_value_ratio`, not
   `combined_loan_to_value_ratio` as in the static layout. The
   analysis code was amended to accept either name before any
   analysis run; hashes for both versions are given above.
   All other required columns matched the registration. The
   file has 99 columns.
3. **Permutation floor.** As stated above, 50 shuffles give a
   minimum empirical p of 0.0196, structurally unable to pass
   Holm at family alpha 0.01. Registered in error; not
   repaired after the fact.

## Limitations

- Two small states and one test year. Institution composition
  is dominated by local and regional lenders; nothing here
  estimates the effect for national lenders or large states.
- Public HMDA contains no credit score. Both models lack the
  strongest underwriting variable; the comparison is between
  reporting geometries at equal budget, not a claim about
  achievable denial prediction.
- Debt-to-income ratio and age are banded in the public file;
  registered midpoints were used.
- County and institution layers are correlated; the design
  tests the combined upper layer, not county against
  institution separately.
- The global/local strata are a covariate-only operational
  definition of signal locality. They behaved as registered,
  but they are one definition; a different locality measure is
  a different registration, not a repair of this one.
- Temporal drift between 2022 and 2023 is part of the
  operational test and is visible in calibration; a
  within-year split would answer an easier question than the
  one registered.

## Reproducibility

- Preregistration SHA-256:
  `d4808c2f210825e041ec6bc4ccec39a2d24ae5f1fcf08cb68d679ea9a2ad61e3`
- Analysis code SHA-256 (as run):
  `937efcf4647f5928822465daaf8ee2cd4a4cc118944c2a7d4e2cbe89d7cbad62`
- Data hashes: given under Data above.
- Results file SHA-256:
  `3238abde1dd1ad15cf5eabaf089a21959ba41d0b5b899b8bec758bf5a20c5c8f`
- Seeds: bootstrap and split seed 20261215; shuffle seed
  20261216. Penalty lambda = 10; shrinkage k = 20;
  2,000 bootstrap resamples; 50 permutations.
