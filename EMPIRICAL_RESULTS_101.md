# Empirical Results 101: SEC Cross-Quarter Amendment Linkage — Filing Lag Predicts Subsequent Amendment

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: first real-data prediction test of registered
prediction B-P1 (audit lag and correction), run under
`PREREGISTRATION_101.md`, written and hashed before any
outcome in this study was examined (SHA-256
`3b636d2cfd53ddfdd14ff4481d855c2a29918ebe5899f40f518a6277c5d1865a`).
This is a prediction result about amendment of SEC filings.
It is not a theorem result, it does not change any theorem
label, and it does not rescue the falsified dwell-by-memory
result or the withdrawn memory and reflexive benefit claims.
One calibration defect in the registered design was found
during analysis and is reported prominently below: the
registered submission-volume competitor is contaminated by
the outcome. The registered primary test is reported as
registered, defect included; cleaned variants are labelled
exploratory and do not replace it.

## Verdict in one paragraph

Cross-quarter linkage works where the in-quarter `prevrpt`
flag failed: 350 of 12,391 cohort filings (2.82%) link to a
same-registrant, same-period amended form within 730 days,
against 1.66% under shuffled registrant linkage. On
held-out registrants, adding form-conditioned filing lag to
the registered simpler model raises AUC from 0.7250 to
0.7471, a difference of +0.0221 (registrant-cluster bootstrap
95% CI +0.0142 to +0.0302), which clears the registered
failure term (lag must add at least 0.02) — narrowly, and
against a simpler competitor whose AUC is inflated by
outcome leakage that works against lag. Against a cleaned
competitor with the leakage removed, the increment is
+0.0414 (exploratory). The lag coefficient itself is
positive as registered but does not survive the family
alpha of 0.01 (cluster-robust p = 0.030). Amendment is not
synonymous with error correction: 46.3% of linked amendments
change no matched face-financial value at all, and quick
amendments are mostly non-numeric while late amendments are
mostly numeric revisions. Correction latency predicts the
share of values changed (Spearman rho = 0.456; held-out
R-squared 0.172 against -0.028 for lag alone, exploratory
measure), while the registered median-gap measure is
degenerate (median zero) and its registered test is
essentially uninformative.

## Data and extraction

Source: U.S. Securities and Exchange Commission, Financial
Statement Data Sets, quarterly archives
`https://www.sec.gov/files/dera/data/financial-statement-data-sets/{quarter}.zip`,
quarters 2023q1 through 2025q2. Only the `sub.txt` member of
each archive was extracted, by HTTP range requests against
the zip central directory and the member's compressed byte
range; whole archives were not retained. The 2025q2 member
came from the archive already held from the bridge round
(its size matches the archive currently served). Ten
archives totalling 1,160,347,188 bytes were represented by
5,547,131 bytes transferred. Extracted members, with
SHA-256 hashes:

| Quarter | Archive bytes | Transferred | `sub.txt` bytes | Rows | SHA-256 of `sub.txt` |
|---|---|---|---|---|---|
| 2023q1 | 113,974,946 | 596,523 | 2,037,632 | 6,754 | `cdac82dc4c6cb6ed63b37eabbab49f5c7b7f58e3e0f7495d0280684adbce510c` |
| 2023q2 | 116,914,392 | 686,218 | 2,446,972 | 8,039 | `ce8187645c8e6ddcd0fe3acad5a9c4f04df1937dd18b40679f02a5a8a2354a54` |
| 2023q3 | 117,776,944 | 616,375 | 2,132,903 | 7,067 | `39018609468f6ff75d3f79c29bec8b8af266d77b53b9adade9a45365b6909021` |
| 2023q4 | 120,272,357 | 600,267 | 2,077,229 | 6,882 | `b8124ce83f4f595f0de85c955716a9d683f5e843f8ff14ce2633b2d0079412b7` |
| 2024q1 | 124,336,804 | 595,433 | 1,811,493 | 6,028 | `4a69e3aa0e42cac4056238f17c260ccb1a35b53cd67c76776c2581818fbfbb66` |
| 2024q2 | 119,119,954 | 656,413 | 2,330,878 | 7,675 | `b40357b0abfd25415c8512b937d340ad00178e37bac1da937745afbd79589541` |
| 2024q3 | 118,280,418 | 590,942 | 2,024,936 | 6,699 | `db892c40cddbf8a4d47e351e3f580c317d9bbed36c0e7ca2c4a5097d42549843` |
| 2024q4 | 122,932,548 | 635,518 | 1,961,415 | 6,491 | `3fe6959d8751761a8ae088e7687ffd28ef86bfeee54314c9bd3f374bc39a8791` |
| 2025q1 | 127,765,057 | 569,442 | 1,876,540 | 6,231 | `99b34664dca79c4435eb2a107b3a06a2f8f094dac144dfe06813e2e106649316` |
| 2025q2 | 78,973,768 | 0 (local) | 2,129,036 | 7,009 | `e0cc345207057d5d7706c6d53453ec1f2aa5b7296bfd23fc56692bb89e79f51a` |

`num.txt` members for 2023q1–2024q4 (the quarters containing
every linked original and first amendment) were streamed by
the same range route in 16 MB chunks and filtered during
decompression to the 700 linked submission identifiers;
full members were not stored. Eight `num.txt` members
totalling 811,245,465 bytes transferred (compressed members
95.8–107.1 MB each; 3.39–3.71 million rows scanned per
quarter, 28.18 million in total) yielded 261,899 rows for
the 700 linked original and amendment submissions, all 700
found. Full decompressed-stream SHA-256 hashes, member
sizes, and row counts per quarter are recorded in the
extraction log kept with the preregistration; the retained
linked-rows file hashes to
`3a0fa5ed9ab5df0264786b3c4a51d408363d323d103b3917ab1f413f566a8096`.

## Cohort

Originals are 10-K and 10-Q submissions in 2023Q1–2023Q2,
one unit per (`cik`, `period`, `form`), followed for
amendments (10-K/A, 10-Q/A, same `cik` and `period`, filed
after the original) through 2025Q2, outcome window 730 days
from the original filing date. Flow: 14,793 submissions in
the cohort quarters, 12,447 of them 10-K (5,453) or 10-Q
(6,994); 0 excluded for missing dates; 56 excluded for lag
outside [0, 365] days (excluded lags run from 368 to 2,887
days — these are very late filings, and excluding them is a
registered choice whose cost is noted below); 0 duplicates.
Final cohort: **12,391 units from 6,344 registrants**
(5,434 10-K, 6,957 10-Q; 5,723 units filed in 2023Q1, 6,668
in 2023Q2; filing dates 3 January to 30 June 2023, so every
730-day window closes by 29 June 2025, inside the follow-up
quarters — follow-up is complete, no censoring). Units per
registrant: mean 1.95, median 2, maximum 5. Inference
clusters by registrant throughout; filing counts are never
used as n.

Filing lag (`filed` minus `period`, days) by form: 10-K
median 68, interquartile range 55–89, 90th percentile 97,
mean 72.5, SD 23.6, maximum 320. 10-Q median 40, IQR 34–45,
90th percentile 48, mean 41.7, SD 21.7, maximum 365. Lag
must be form-conditioned, as the bridge round established;
it is also filer-status-conditioned in everything below.
Amendment rate by `afs` filer status: `4-NON` 4.10%
(270/6,586), `2-ACC` 2.18% (33/1,511), `1-LAF` 1.09%
(47/4,294). Within form the same ordering holds (10-K:
5.73%, 2.90%, 1.58%; 10-Q: 2.86%, 1.58%, 0.71%), and median
lag rises across the same categories, which is exactly the
confounding the simpler competitor is there to absorb.

## Bridge: cross-quarter linkage recovers the correction record

Follow-up quarters contain 1,650 amended-form submissions
(794 10-K/A, 856 10-Q/A). Of these, 399 match a cohort unit
on `cik` + `period` + base form at any date; 7 were filed on
or before the matched original (excluded), 391 fall within
730 days after it, 1 falls after 730 days. The remaining
1,251 amended submissions match no cohort unit — they amend
periods outside the cohort, which is expected, and they
bound what linkage can see: linkage is specific, not
exhaustive over all amendment activity.

**Linkage rate (primary outcome prevalence): 350 of 12,391
units amended within 730 days, 2.82%.** By form: 10-K 3.92%
(213/5,434), 10-Q 1.97% (137/6,957). By cohort quarter:
2023Q1 3.25%, 2023Q2 2.46%. Amended units carry a mean of
1.12 linked amendments (maximum 4; 33 units have two or
more). Compare the bridge failure this replaces: `prevrpt`
equalled 1 for 1 of 7,009 submissions in 2025Q2. That flag's
behaviour is itself unstable across the window — it equals 1
for 413 submissions in 2023Q1 and 464 in 2023Q2, declining
through 2024 (84 in 2024Q4) to 0 in 2025Q1 and 1 in 2025Q2,
and in 2023 most `prevrpt = 1` rows are not amended forms at
all. Whatever it marked, it is not a correction measure in
any quarter examined; cross-quarter linkage is.

**Correction latency** (original filing to first linked
amendment): median 97 days, IQR 26–222, 90th percentile 330,
mean 141.7, maximum 667. By form: 10-K median 90 days
(IQR 23–215), 10-Q median 115 days (IQR 41–240). 45.7% of
first amendments arrive within 90 days, 66.6% within 180,
93.7% within 365. The 24-month window is therefore not
binding for most corrections, but the tail is long: a
one-quarter or two-quarter follow-up would miss a third to
a half of amendments, which is the quantitative form of the
bridge round's warning.

**Shuffled linkage control.** Permuting `cik` labels among
the 1,650 amendment submissions (999 permutations, form,
period, and filed date preserved) and re-linking gives a
mean spurious linkage rate of 1.662% (SD 0.067, 95th
percentile 1.775%, maximum 1.864%), against the true
2.825% (empirical p = 0.001). The bridge passes: registrant
identity carries the linkage. But the shuffled rate is high
in absolute terms — period-end dates are concentrated, so a
random registrant's amendment often lands on some cohort
unit with the same period — and the true rate is 1.70 times
the shuffled rate, not an order of magnitude above it.
Linkage specificity is real and modest, and any future use
of this linkage for rarer outcomes must carry that base
rate with it.

Amendment rate by within-form lag quartile (full cohort,
descriptive): 10-K quartiles (cutpoints 55, 68, 89 days)
amend at 1.46%, 2.11%, 3.90%, 7.86%; 10-Q quartiles
(cutpoints 34, 40, 45 days) at 0.75%, 0.93%, 1.78%, 4.10%.
The gradient is monotone in both forms and steepest in the
top quartile: the slowest quarter of filers amend at roughly
five times the rate of the fastest quarter.

## Prediction: registered primary test

Design as registered: registrant-disjoint split by SHA-256
of `cik` (training 6,223 units, 3,196 registrants, 173
amended, 2.78%; holdout 6,168 units, 3,148 registrants, 177
amended, 2.87%; zero registrant overlap). Simpler competitor:
logistic regression on `afs` category, form, and log
submission volume. Full model: the same plus within-form
standardised lag. Fitted on training registrants, evaluated
once on holdout registrants.

| Stratum | n | Amended | Simpler AUC | Full AUC | Difference | 95% CI (cluster bootstrap) |
|---|---|---|---|---|---|---|
| Pooled | 6,168 | 177 | 0.7250 | 0.7471 | **+0.0221** | [+0.0142, +0.0302] |
| 10-K | 2,690 | 107 | 0.7132 | 0.7391 | +0.0259 | [+0.0106, +0.0404] |
| 10-Q | 3,478 | 70 | 0.7135 | 0.7614 | +0.0479 | [+0.0276, +0.0689] |

99% interval for the pooled difference: [+0.0117, +0.0324]
(2,000 registrant-cluster bootstrap resamples). No bootstrap
resample in any stratum gave a difference at or below zero
(two-sided bootstrap p < 0.001 in each stratum at bootstrap
resolution). The lag coefficient on the training fit is
+0.0986 per within-form standard deviation of lag
(registrant-cluster-robust SE 0.0454, z = 2.17, two-sided
p = 0.0297, odds ratio 1.10): positive, as registered, but
small per standard deviation because the standard deviation
is inflated by the long right tail of lag (a 365-day 10-Q lag
is about 15 within-form SDs), which also inflates its
standard error.

**Multiplicity.** Registered family of four tests, Holm at
family alpha 0.01: pooled, 10-K, and 10-Q AUC differences
all survive (Holm-adjusted p < 0.004 each); the lag
coefficient does not (Holm-adjusted p = 0.0297). The honest
reading is that lag's incremental discrimination on held-out
registrants is established at the family level, while the
linear per-SD coefficient is not the right summary of the
effect — the quartile gradient and the capped-lag
sensitivity below show the effect is concentrated in slow
filers rather than linear across the whole lag range.

**Failure term.** Registered: lag must add at least 0.02 to
held-out AUC or the prediction fails at registered size.
Observed +0.0221. The prediction therefore **passes its
registered failure term, narrowly** — the point estimate
clears 0.02, the 95% interval does not exclude values below
it. That narrowness must be read with the defect below,
which handicaps lag in this exact comparison.

**Shuffled lag control.** Permuting lag within form on the
holdout set (999 permutations, coefficients fixed) gives AUC
differences with mean +0.0035, SD 0.0034, 95th percentile
+0.0096, maximum +0.0149, against the true +0.0221
(empirical p = 0.001). Unit-level lag information, not its
distribution, carries the increment. (The shuffled mean is
slightly positive because adding independent noise to a
discrete score can raise AUC when discordant pairs sit at
smaller score gaps than concordant pairs; the control is
reported as computed, not recentered.)

**Secondary time holdout** (fit 2023Q1, evaluate 2023Q2;
5,394 of 6,122 test registrants also appear in training, so
this checks temporal transport only): AUC 0.7371 to 0.7582,
difference +0.0211; 10-K +0.0118 (only 790 test units, but
a 7.85% amendment rate — 10-Ks filed in the second quarter
are late filers for December year-ends), 10-Q +0.0292. Same
sign, similar size, weaker in the small late-10-K stratum.

## Calibration defect: the registered volume competitor leaks the outcome

The registered volume variable counts all submissions by the
registrant in 2023Q1–2023Q2, including amended forms. A
typical registrant files exactly two submissions in that
half-year (a 10-K and a 10-Q, or two 10-Qs): 10,740 of
12,391 units belong to registrants with volume 2, and those
units amend at 1.42%. Units whose registrants have volume 3
amend at 14.48%, and volume 4–8 at 12.7–16.1%. The reason
is mechanical: 152 of the 350 first amendments were
themselves filed inside the cohort quarters, so for those
units the outcome is literally counted inside the competitor
variable. Volume as registered is also not knowable at the
original filing date, since it counts later submissions in
the half-year. The simpler model's AUC of 0.7250 is
therefore not a filing-time prediction performance, and the
registered comparison handicaps lag: leakage absorbs outcome
variance that lag would otherwise explain.

Exploratory cleaned variants (same split, same models, not
the registered primary): counting only non-amended
submissions in volume gives simpler AUC 0.6411 and a lag
increment of **+0.0414** (10-K +0.0510, 10-Q +0.0552);
counting cohort units only gives 0.6271 and +0.0374; dropping
volume entirely (afs + form only) gives 0.6442 and +0.0437.
Under every cleaned competitor the lag increment is roughly
double the registered figure and clears 0.02 with room. This
does not retroactively change the registered test — the
registered verdict stands as a narrow pass against a
contaminated competitor — but a corrected registration on a
fresh cohort should define volume from pre-period filings
only, and the expected increment there is the cleaned
magnitude, not 0.022.

Further exploratory sensitivities, all on the same holdout:
winsorising standardised lag at ±3 raises the increment to
+0.0291 against the registered competitor (+0.0472 against
the cleaned one); log lag gives +0.0240; a top-quartile lag
indicator gives +0.0221; excluding the 68 units with lag
above 180 days gives +0.0250. The effect is not an artefact
of extreme-lag outliers — removing or capping them
strengthens it — and it is better described as "slow filers
amend" than as a linear per-day effect.

## Secondary: numeric revision size (num.txt)

Extraction was feasible by the registered route and was
run in full: all 350 linked pairs are measurable. Two
mechanical defects in the registered construction were found
and are reported as deviations, with both versions computed.
First, the registered match key included taxonomy `version`,
which rolls annually (`us-gaap/2022` to `us-gaap/2023`) and
equals the filing identifier for custom tags; under the
registered key 90 of 350 pairs match zero rows for purely
mechanical reasons. Second, the first extraction pass dropped
the `segments` column, which makes segment breakdowns
indistinguishable from consolidated values and inflates
apparent revision roughly tenfold on the checkable subset
(median share of values changed 0.096 ignoring segments
against 0.000 with segments respected, 34 pairs). The
extraction was therefore repeated retaining `segments`, and
the corrected key is (`tag`, `ddate`, `qtrs`, `uom`,
`segments`, `coreg`) — `version` dropped, `segments` added.
Registered-key results are given alongside; conclusions do
not differ in sign, only in measurable pairs (260 against
350).

Under the corrected key, matched numeric rows per pair have
median 216.5 (mean 257.5). The headline calibration result:
**162 of 350 linked amendments (46.3%) change no matched
face-financial value at all** (consolidated-only matching:
168 of 350, 48.0%). By form, 54.9% of 10-K amendments
(117/213) and 32.8% of 10-Q amendments (45/137) are
numerically inert. The share of matched values changed has
median 0.93%, mean 8.47%, 75th percentile 11.8%, 90th
percentile 25.5%. Amendment-with-numeric-change is therefore
a 1.52% cohort outcome (188/12,391; 10-K 1.77%, 10-Q 1.32%),
roughly half the amendment rate. Any reading of the primary
result as "lag predicts correction" must carry this: lag
predicts amendment, about half of which revises no reported
number.

Composition by correction latency is stark. Amendments
arriving within 30 days (90 pairs) are 75.6% numerically
inert, median share changed 0.0%. At 31–90 days 47.1% are
inert; 91–180 days 45.2%; 181–365 days 26.3%; beyond 365
days (22 pairs) 13.6%, with median share changed 13.8%.
Quick amendments are mostly exhibits, Part III, and
certifications; late amendments are mostly numeric
revisions. Latency is therefore partly a composition
variable, not only a delay variable.

Registered secondary test: correction latency against pair
gap size, where gap size is the median absolute relative
change over matched rows. That measure is degenerate here —
median zero, 90th percentile zero, because the median matched
value almost never changes — so the test is weak by
construction. As computed: Spearman rho between latency and
gap size is +0.184 (p = 0.0005, 350 pairs; registered key
+0.154, p = 0.013, 260 pairs), and held-out R-squared for
log(1 + gap size) on the registrant split (173 training
pairs, 177 test pairs) is +0.0003 for latency alone against
-0.0046 for lag alone. Latency beats lag in the registered
direction and the association is positive, so the registered
failure term is not triggered; but both R-squared values are
effectively zero, and claiming support from them would be
overclaiming a degenerate measure. The honest verdict is
that the registered gap-size test is uninformative at this
calibration.

The informative revision measure, registered as a reported
quantity but with its test exploratory, is the share of
matched values changed. Latency predicts it strongly:
Spearman rho = +0.456 (p = 2.2e-19; registered key +0.468;
consolidated-only +0.461), held-out R-squared 0.172 for
latency alone against -0.028 for lag alone (0.150 for both
together — lag adds nothing once latency is in). Lag itself
is negatively associated with share changed among amended
units (rho = -0.143, p = 0.0075): slow original filers who
amend tend to amend sooner and more inertly. This is the
second clause of B-P1 in substance — latency carries
revision-size information that lag does not — but it is
labelled exploratory because the registered outcome measure
was the degenerate median gap, and a corrected registration
should name share-changed (or a high quantile of relative
change) as the gap measure in advance.

Exploratory, same holdout and models as the primary test
but with amendment-with-numeric-change as the outcome (90
holdout events): lag adds +0.0322 AUC against the registered
competitor (0.6498 to 0.6820; 10-K +0.0479, 10-Q +0.0649)
and +0.0428 against the cleaned competitor. The lag signal
is not carried by numerically inert amendments; if anything
it is stronger for amendments that revise reported values.
This is post-registration and does not replace the primary
outcome, but it answers the obvious objection to it.

## Limitations, stated plainly

- **Amendment is not correction.** 46.3% of linked
  amendments change no matched face-financial value.
  Amendments also add exhibits, Part III information, and
  certifications. The primary outcome measures amendment
  propensity; the numeric analysis shows the lag signal
  persists (exploratorily, strengthens) for amendments that
  do revise values, and B-P1's language about "correction"
  is supported only to that extent.
- **Coverage.** The Financial Statement Data Sets contain
  submissions with XBRL face financials. Amendments filed
  without XBRL face financials are invisible here, so 2.82%
  is a lower bound on the EDGAR amendment rate for this
  cohort, and differential invisibility by lag would bias
  the prediction in an unknown direction.
- **Confounding.** Lag is conditioned on form and filer
  status only. Fiscal calendar, industry, registrant
  complexity, auditor identity, and reporting cost are not
  in `sub.txt` and are not conditioned on. This is a
  prediction result, not a causal estimate of audit delay.
- **Excluded very late filers.** The registered lag cap
  excluded 56 filings with lag above 365 days, plausibly
  among the most amendment-prone. The estimate is for the
  lag range [0, 365] and likely understates the full-range
  gradient.
- **One cohort.** Two quarters of originals in one year.
  The time holdout is within the same half-year. Transport
  to other years, and to 20-F filers (excluded by design),
  is untested.
- **No-amendment-route negative control** registered in B-P1
  was not constructible in this dataset (both cohort forms
  have an amendment route; forms without one are outside
  face-financial coverage) and was not replaced by a looser
  control. The shuffled-linkage and shuffled-lag controls
  were run as registered.
- **Low base rate.** At 2.82% prevalence, AUC differences
  are compressed and absolute risk differences are small:
  even top-quartile 10-K filers amend at 7.86%. The result
  is a ranking result, not a claim that amendment is common
  or individually predictable with precision.

## Deviations from the registration

None in cohort, outcome, linkage, split, primary models,
family, or failure terms. One deviation in the secondary
numeric construction: the registered match key included
taxonomy `version` and omitted `segments`; the corrected
key drops `version` and adds `segments`, for the mechanical
reasons given in the secondary section, with registered-key
results reported alongside. Implementation notes: exclusions
were applied before deduplication (0 duplicates existed
either way); bootstrap p-values are reported at bootstrap
resolution (p < 0.001 where no resample crossed zero); the
cleaned-volume, lag-functional-form, share-changed-test, and
numeric-change-outcome analyses are post-registration
exploratory sensitivities, labelled as such wherever they
appear, and the registered primary result is reported first
and unchanged. The volume leakage was discovered during
analysis, after the registered test was computed; it is a
defect of the registered competitor definition, reported
here rather than repaired silently.

## Assignment of the result

Bridge: cross-quarter `cik` + `period` + amended-form
linkage is a working amendment measure (2.82% recovered,
1.70 times the shuffled rate, latency median 97 days) where
the in-quarter flag was not. Prediction: form-conditioned
filing lag predicts subsequent amendment on held-out
registrants beyond filer status, form, and volume, clearing
the registered 0.02 AUC increment narrowly against a
leakage-inflated competitor (+0.0221) and by roughly double
that against cleaned competitors (+0.037 to +0.044,
exploratory). Secondary: about half of
amendments revise no reported number; latency strongly
predicts the share of values changed (exploratory measure,
held-out R-squared 0.172) while the registered median-gap
test is degenerate and uninformative. A corrected
registration on a fresh cohort should define volume from
pre-period filings, name share-changed as the gap measure,
and keep the 0.02 failure term, which the cleaned increment
(+0.041) clears with room.
Nothing here changes a theorem label, and the programme-level
terms in the real-measurement preregistration are unaffected
by a single-domain pass.
