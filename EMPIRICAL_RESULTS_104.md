# Empirical Results 104: Nested Reporting Geometry on Real HMDA Records — Fresh Holdout Retest

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

**Added 25 December 2026.** The error ranges below redraw single
applications. When whole lenders and counties are redrawn instead, the
crossover still passes but three of the other four terms do not.
See `replication/mortgage-grouped-check/RESULTS.md`. The registered
outcome is not relabelled.

## Verdict: supported in this substrate — all five registered terms pass

This study is the fresh-holdout retest of prediction B-P2 that
Study 102 called for. Study 102 (Vermont and Wyoming, train 2022,
test 2023) confirmed the crossover but not the strong form: the
global nested advantage missed Holm, the shuffled-grouping
contrast could not pass because 50 permutations put its p-value
floor above the family threshold, and nested calibration in the
global stratum was worse than flat. This registration fixed those
three design points in advance — different states (Maine and
Montana), fresh years (train 2023, test 2024), 1,000 permutations
so the floor clears the Holm threshold by construction, and a
registered calibration term — and changed nothing else about the
design.

On 2024 Maine and Montana mortgage applications, with models
trained on 2023, every registered term passed. The
nested-minus-flat AUC difference was +0.0357 where signal was
registered as global and −0.0171 where signal was registered as
local, a crossover contrast of +0.0528 AUC (95% bootstrap
interval +0.0418 to +0.0634, Holm-adjusted p ≈ 1.4×10⁻²¹ in a
family of five at alpha 0.01). The global nested advantage passed
on its own this time (+0.0357, interval +0.0254 to +0.0452, Holm
p = 4.5×10⁻¹²), as did the local flat advantage (+0.0171, Holm
p ≈ 4.7×10⁻¹⁶). True grouping beat all 1,000 shuffled groupings
in the global stratum (nested AUC 0.7245 against a shuffled
median of 0.6417 and a shuffled maximum of 0.6476; empirical
p = 1/1001 ≈ 0.000999, Holm p = 0.000999). And the calibration
term that Study 102 failed as a postscript passed here as a
registered prediction: global-stratum log-loss was lower for the
nested model than the flat model by 0.0102 (0.3798 against
0.3900; 95% bootstrap interval for the gain +0.0063 to +0.0140,
Holm p = 2.3×10⁻⁷). Both magnitude floors were met with room to
spare (crossover 0.0528 against a floor of 0.02; global advantage
0.0357 against a floor of 0.01). Under the registered support
terms this is therefore **supported in this substrate, strong
form** — the first substrate in this programme where the strong
form, and not only the relative crossover, is established.

Scope, unchanged: this tests reporting geometry for predicting
mortgage denial in two small states. It is not a test of
consciousness, of the five-organ architecture, or of economies in
general. What two substrates now show is stated under
Interpretation; neither substrate alone, nor both together,
licenses a claim beyond nested-versus-flat reporting geometry of
this kind.

## Registration

Preregistration (`PREREGISTRATION_104.md`, SHA-256
`1674b0689d674f992c210c0cbffee8e5898c491465f80b93d8326940a2df9b8c`)
was written and hashed before any HMDA outcome data for these
states and years were downloaded. Before registration, only the
Study 102 materials and HMDA documentation had been seen; the
documentation lists Data Browser API year options 2018–2025 and a
2024 One Year National Loan-Level Dataset, which is what made the
train-2023 / test-2024 holdout available. The analysis code
(`analyze_104.py`, SHA-256
`cfd8812f6f0be64281cb61d128e49f4c94aec7249da6ddef52c53ef4fa5a787d`)
was also written before download and validated on synthetic data
only: vectorised group aggregates against a naive leave-one-out
implementation (exact agreement, including an unseen-group case),
the Newton logistic fit against L-BFGS-B on the same objective
(largest coefficient difference 5.3×10⁻¹⁰ on synthetic data), and
a full synthetic end-to-end run at 50,000 training / 40,000 test
rows (184 seconds; all 1,000 shuffled refits converged). The code
as run is byte-identical to the registered hash; there were no
deviations (see Deviations).

State and year choices were fixed before outcomes, on size and
structure only. Maine and Montana mirror Study 102's pairing —
one small New England state, one small Mountain West state — and
two states preserve the single state indicator, so the equal
16-feature budget is an exact mirror. Their combined population
(roughly 2.5 million) is about twice Vermont and Wyoming's
(roughly 1.2 million), so the primary strata were expected to be
larger and the global contrast — Study 102's borderline term —
better resolved. That expectation held: the global stratum here
has 16,621 test applications against Study 102's 5,572, and the
local stratum 16,302 against 7,070. Maine has 16 counties and
Montana 56 (72 in total, against 37 in Study 102), so the county
layer is finer and more heavily shrunk on the Montana side; that
is part of the substrate.

Registered design, in brief:

- Outcome: denied (`action_taken = 3`) against originated
  (`action_taken = 1`); all other action codes excluded at the
  request stage.
- Holdout: temporal and doubly fresh. Train on 2023, test on
  2024, in states that did not appear in Study 102, so no
  application here appeared there in either year. The upper layer
  is last year's county and institution reporting applied to this
  year's applications.
- Equal budget: both models are L2-penalised logistic
  regressions (lambda = 10 on standardised features, intercept
  unpenalised) with the same 8 core unit features (log income,
  log loan amount, log property value, loan-to-value ratio,
  debt-to-income ratio at band midpoints, applicant age band
  midpoint, log loan term, Montana indicator) and exactly 16
  features each. The flat model spends its remaining 8 on
  unit-level detail (loan type, loan purpose, subordinate lien,
  non-primary occupancy). The nested model spends its remaining 8
  on county means and institution (LEI) means of debt-to-income
  ratio, loan-to-value ratio, log income, and log loan amount.
- Layer aggregates use training data only: leave-one-out means
  for training rows, full training-period group means for test
  rows, shrunk toward the state mean (county) or overall mean
  (institution) with weight n/(n+20). No group denial rate from
  any period is a predictor; the layer carries covariate
  aggregates only, so the test cannot pass by memorising last
  year's group outcomes.
- Post-decision fields (interest rate, rate spread, loan costs,
  purchaser type, denial reasons, underwriting-system fields) and
  demographic fields are excluded from predictors.
- Local versus global strata are defined from covariates and
  training-period group means only, with no outcome in either
  year entering the definition, exactly as in Study 102. The
  global score measures how extreme a row's county and
  institution means are relative to state and overall training
  means; the local score measures how atypical the row itself is
  within its county and institution. Training medians split the
  test set. **Global stratum:** global score above the training
  median, local score at or below it. **Local stratum:** the
  reverse.
- Primary family: five one-sided contrasts (crossover, global
  advantage, local flat advantage, true grouping against 1,000
  shuffled groupings, global calibration as flat-minus-nested
  log-loss), Holm-corrected at family alpha 0.01. AUC and
  log-loss differences are bootstrapped over test rows within
  stratum (2,000 resamples, seed 20261220; the calibration
  contrast uses the same global resamples as the global AUC
  contrast). Shuffles use seed 20261221.
- Failure terms registered in advance: crossover at or below
  zero, crossover failing Holm, or shuffled grouping failing to
  be beaten under Holm withdraws the nested-reporting benefit
  claim for this substrate, taking precedence over any partial
  reading; a calibration or global-advantage failure with the
  crossover and shuffled terms passing would have been partial,
  not strong support; fewer than 100 denials in either primary
  stratum would make a null uninformative. Support required all
  five contrasts to pass Holm, crossover at least 0.02, and
  global advantage at least 0.01.

## Data

Source: FFIEC/CFPB HMDA Data Browser API, public download. Two
registered single-year requests (single-year because in Study 102
a multi-year request returned only the first year):

`https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=ME,MT&years=2023&actions_taken=1,3`

`https://ffiec.cfpb.gov/v2/data-browser-api/view/csv?states=ME,MT&years=2024&actions_taken=1,3`

Each was issued once, after the preregistration hash, and each
returned HTTP 200: the 2023 file 58,728 rows, 99 columns,
22,647,151 bytes, SHA-256
`653326b032aba9df5060f73275b56caacf8402b8444dc653a248fe79f8d747ae`;
the 2024 file 65,363 rows, 99 columns, 25,013,313 bytes, SHA-256
`cba22a8b1117700fc5317c4bd43f2537cee8dad3f05f2dd402b563a52996b4a8`.
Every row in each file carries its requested activity year, the
two requested states, and action codes 1 or 3 only. The
loan-to-value field is named `loan_to_value_ratio`, as expected
from the Study 102 header and accepted by the frozen code. The
registered fallback (train 2022 / test 2023) was not needed and
not used.

After excluding rows with missing county or institution
identifier (193 training, 157 test): training set 58,535
applications from 2023 (Maine 36,503; Montana 22,032; 72
counties; 703 institutions; 12,506 denials, 21.4%); test set
65,206 applications from 2024 (Maine 40,500; Montana 24,706; 72
counties; 746 institutions; 14,056 denials, 21.6%). Institutions
unseen in 2023 account for 1.0% of test rows; every test county
was seen in training. Both primary strata far exceed the
registered 100-denial informativeness floor (global 2,363
denials; local 4,304), so the result is informative in both
directions, and considerably better resolved than Study 102.

Core-field missingness was higher than in Study 102 and rose
between years for several fields (training / test): income 4.7% /
6.6%, property value 8.9% / 9.7%, loan-to-value 11.1% / 11.9%,
debt-to-income 11.4% / 13.6%, age 2.6% / 2.4%, loan term 8.7% /
8.3%, loan amount 0%. Missing core values were median-imputed
from training data in both models, as registered. The higher
missingness is relevant to the sparse-unit secondary stratum
below.

## Primary results

Held-out 2024 performance by stratum:

| Stratum | n | Denials | Denial rate | AUC flat | AUC nested | Nested − flat | Log-loss flat | Log-loss nested |
|---|---|---|---|---|---|---|---|---|
| Global (primary) | 16,621 | 2,363 | 14.2% | 0.6888 | 0.7245 | **+0.0357** | 0.3900 | 0.3798 |
| Local (primary) | 16,302 | 4,304 | 26.4% | 0.7893 | 0.7722 | **−0.0171** | 0.4617 | 0.4857 |
| Both high (secondary) | 15,875 | 4,906 | 30.9% | 0.8040 | 0.8095 | +0.0054 | 0.4983 | 0.4855 |
| Both low (secondary) | 16,408 | 2,483 | 15.1% | 0.6484 | 0.6345 | −0.0140 | 0.4190 | 0.4120 |
| Overall (secondary) | 65,206 | 14,056 | 21.6% | 0.7467 | 0.7504 | +0.0037 | 0.4416 | 0.4401 |
| Sparse unit, ≥2 core fields missing (secondary) | 8,595 | 2,062 | 24.0% | 0.6191 | 0.6610 | +0.0419 | 0.5407 | 0.5144 |

Primary family, Holm-corrected at alpha 0.01:

| Contrast | Estimate | 95% bootstrap interval | Raw one-sided p | Holm p | Passes 0.01 |
|---|---|---|---|---|---|
| Crossover: global difference − local difference (AUC) | +0.0528 | [+0.0418, +0.0634] | ≈2.9×10⁻²² | ≈1.4×10⁻²¹ | Yes |
| Global: nested − flat (AUC) | +0.0357 | [+0.0254, +0.0452] | 1.5×10⁻¹² | 4.5×10⁻¹² | Yes |
| Local: flat − nested (AUC) | +0.0171 | [+0.0133, +0.0216] | ≈1.2×10⁻¹⁶ | ≈4.7×10⁻¹⁶ | Yes |
| True grouping − shuffled grouping, global stratum (AUC above shuffled median) | +0.0828 | — | 0.000999 (floor 1/1001) | 0.000999 | Yes |
| Global calibration: log-loss flat − nested | +0.0102 | [+0.0063, +0.0140] | 1.2×10⁻⁷ | 2.3×10⁻⁷ | Yes |

P-values for the bootstrapped contrasts use the registered
normal approximation on the bootstrap standard error; the
crossover and local values are computed from the z-statistics
(9.63 and 8.20) via the log survival function, since the plain
normal CDF underflows to 0.0 at the crossover's z in the results
file. No bootstrap resample of any primary contrast was at or
below zero (0 of 2,000 in each case), consistent with the
intervals above.

Shuffled grouping control: across 1,000 permutations of training
county labels and institution labels (independently permuted,
group sizes preserved, aggregates recomputed, model refitted,
strata held at true grouping), nested AUC in the global stratum
had median 0.6417, mean 0.6417, standard deviation 0.0014, range
0.6336 to 0.6476, against 0.7245 for true grouping — a gap of
0.077 AUC above the best of 1,000 shuffles, with no shuffle at or
above the true value. Overall shuffled nested AUC had median
0.7146 (range 0.7112 to 0.7165) against 0.7504 true. The true
layer carries locality, and this time the formal contrast could
say so: the empirical p sits at its floor of 1/1001 ≈ 0.000999,
which under the largest Holm multiplier in this family would
still adjust to ≈0.005, below 0.01. In the event the shuffled
contrast carried the smallest multiplier, so its Holm p equals
its raw p. The Study 102 design error is repaired here by
registration on fresh data, not by re-analysis of Study 102,
whose formal verdict stands as reported there.

## Calibration: ranking and level now cross over together — with a level caveat

In Study 102 the nested model ranked better in the global
stratum while calibrating worse there. Here it does both better:
log-loss 0.3798 against flat 0.3900, a gain of 0.0102 that
passes its registered Holm term. That is the calibration result
as registered, and it is a relative result. In absolute terms
both models overpredict denial in the global stratum by a wide
margin — mean predicted 19.7% (nested) and 19.6% (flat) against
14.2% observed — because the global stratum is, by construction,
where last year's layers were extreme, and neither model carries
a stratum-specific intercept across the year boundary. The nested
layer improves the level relative to flat where signal is global;
it does not make the level right. In the local stratum flat wins
on both measures again (AUC +0.0171, log-loss 0.4617 against
0.4857), and overall the nested model is now slightly ahead on
both (AUC +0.0037, log-loss −0.0015), where in Study 102 it was
slightly behind on both. The overall denial rate barely moved
between years here (21.4% to 21.6%, against 18.0% to 21.2% in
Study 102), so less of the calibration comparison is a
year-boundary level shift than it was there; how much of the
difference between the two studies' calibration results is the
substrate, the years, and the larger strata cannot be separated
within either design, and no such separation is claimed.

Secondary patterns, exploratory only: where both scores are high
the nested model is ahead on both measures (AUC +0.0054,
log-loss 0.4855 against 0.4983); where both are low, flat wins
AUC by 0.0140 while nested has the better log-loss (0.4120
against 0.4190) — the typical application in a typical layer is
again better ranked by unit detail, as in Study 102. In the
sparse-unit stratum (two or more core fields missing; 8,595
applications, 13.2% of the test set) nested is ahead by +0.0419
AUC and 0.0263 log-loss, the largest nested advantage of any
stratum reported, consistent with the registered expectation
that layer reporting helps where unit signal is sparse. This
stratum is secondary and was not needed to promote the primary
verdict, which passes without it.

## Replication against Study 102

The two substrates agree on the shape of the prediction and
differ on its strength:

| Quantity | Study 102 (VT/WY, test 2023) | Study 104 (ME/MT, test 2024) |
|---|---|---|
| Crossover (AUC) | +0.0326, Holm p = 0.0023 | +0.0528, Holm p ≈ 1.4×10⁻²¹ |
| Global nested advantage | +0.0175, Holm p = 0.039 (fail) | +0.0357, Holm p = 4.5×10⁻¹² |
| Local flat advantage | +0.0151, Holm p = 0.000027 | +0.0171, Holm p ≈ 4.7×10⁻¹⁶ |
| Shuffled control (global) | true 0.6990, shuffled median 0.6145, 50 perms, floor-bound fail | true 0.7245, shuffled median 0.6417, 1,000 perms, Holm p = 0.000999 |
| Global calibration (nested − flat log-loss) | +0.0050 (nested worse) | −0.0102 (nested better) |
| Overall nested − flat AUC | −0.0019 | +0.0037 |
| Verdict under its registration | Partial / relative | Supported, strong form |

Every sign in the prediction replicated: nested ahead where
signal is global, flat ahead where signal is local, true
grouping far ahead of shuffled grouping in both. The two terms
that failed in Study 102 for design reasons — the permutation
floor, and a global stratum too small to resolve a +0.0175
advantage at alpha 0.01 — were repaired by registration here and
passed; the calibration term, registered here because it failed
there, also passed. The effects are larger in this substrate,
not merely better resolved: the global advantage doubled and the
crossover grew by about 60%. Whether that is Maine and Montana,
2023–2024, the finer county layer, the higher missingness
(which makes unit signal sparser and the layer relatively more
valuable), or chance variation across substrates is not
identified by two studies, and is not claimed. What is
established is narrower and sufficient for the prediction as
registered: in a second, fresh substrate, at a stricter family
(the same alpha with five contrasts instead of four), the strong
form holds.

## Interpretation

What is established in this substrate: the sign of the
nested-versus-flat difference flips with the registered locality
of the signal, in the registered direction, above both magnitude
floors; nested beats flat outright where signal is global, on
ranking and on calibrated level relative to flat; flat beats
nested outright where signal is local, on both measures; and
true grouping beats 1,000 shuffled groupings without exception.
No registered failure term came close to triggering. The honest
label is supported, strong form, in this substrate — with the
scope limits below kept attached to the label wherever it is
used.

What is not established: anything about large states or national
lenders; anything about county against institution layers
separately (the design tests the combined upper layer); anything
about calibrated levels in absolute terms (both models
overpredict the global stratum by roughly five percentage
points); and anything beyond reporting geometry for denial
prediction. A third substrate — larger states, or a different
year pair in these states — is the natural next registration if
the claim is to be pushed further, and it should keep the
calibration term and the 1,000-permutation floor, which cost
nothing and removed the two ambiguities Study 102 left behind.

## Deviations and errors, logged

None. Both registered requests were issued once, after the
preregistration hash, and returned HTTP 200 with the requested
years, states, and action codes; the registered fallback was not
used; all required columns were present under their expected
names (99 columns in each file); the analysis code as run is
byte-identical to its registered SHA-256; the primary analysis
was run once. All fits converged under the registered rule (flat
and nested in 7 Newton iterations each, largest gradient
component below 10⁻¹¹; all 1,000 shuffled refits converged,
median 6 iterations, maximum 6). Runtime: 159 seconds total, of
which 146 seconds the 1,000 shuffled refits and 8 seconds the
2,000-resample bootstrap — the vectorised aggregates and Newton
refits kept the full permutation count, with no reduction.

One reporting note, not a deviation: the results file stores the
crossover raw p-value as 0.0 because the normal CDF underflows at
z = 9.63 in double precision; the value in the table above
(≈2.9×10⁻²², Holm ≈1.4×10⁻²¹) is the same registered
approximation evaluated via the log survival function.

## Limitations

- Two small states and one test year, as in Study 102.
  Institution composition is dominated by local and regional
  lenders; nothing here estimates the effect for national
  lenders or large states. Montana's 56 counties against Maine's
  16 make the county layer finer on one side of the substrate
  than the other.
- Public HMDA contains no credit score. Both models lack the
  strongest underwriting variable; the comparison is between
  reporting geometries at equal budget, not a claim about
  achievable denial prediction.
- Debt-to-income ratio and age are banded in the public file;
  registered midpoints were used. Core-field missingness is
  substantial (debt-to-income 13.6% in the test year) and
  median-imputed in both models; the sparse-unit advantage is
  partly a statement about that missingness regime.
- County and institution layers are correlated; the design
  tests the combined upper layer, not county against institution
  separately.
- The global/local strata are a covariate-only operational
  definition of signal locality, carried over unchanged from
  Study 102 so that this is a retest of the same prediction. A
  different locality measure is a different registration, not a
  repair of this one.
- Temporal drift between 2023 and 2024 is part of the
  operational test. The overall denial rate was nearly flat
  across this year boundary, unlike Study 102's; calibration
  results across a boundary with a larger level shift could
  differ, and Study 102 is evidence that they can.

## Reproducibility

- Preregistration SHA-256:
  `1674b0689d674f992c210c0cbffee8e5898c491465f80b93d8326940a2df9b8c`
- Analysis code SHA-256 (as registered and as run):
  `cfd8812f6f0be64281cb61d128e49f4c94aec7249da6ddef52c53ef4fa5a787d`
- Data hashes: 2023 file
  `653326b032aba9df5060f73275b56caacf8402b8444dc653a248fe79f8d747ae`
  (22,647,151 bytes); 2024 file
  `cba22a8b1117700fc5317c4bd43f2537cee8dad3f05f2dd402b563a52996b4a8`
  (25,013,313 bytes).
- Results file (`results_104.json`) SHA-256:
  `2a52e8ead1946f39cd4df81671a323996d3833e2902b54ca675aa6dc1de15122`
- Seeds: bootstrap seed 20261220; shuffle seed 20261221. Penalty
  lambda = 10; shrinkage k = 20; 2,000 bootstrap resamples;
  1,000 permutations.
