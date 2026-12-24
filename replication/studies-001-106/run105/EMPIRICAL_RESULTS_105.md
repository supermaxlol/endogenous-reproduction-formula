# Empirical Results 105: SEC Share-Changed Fresh-Cohort Test — Filing Lag Predicts Numeric-Change Amendment on a Fresh Cohort, and Correction Latency Predicts Share of Values Changed

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: fresh-cohort replication and corrected registration of
Study 101, run under `PREREGISTRATION_105.md`, written and
hashed before any outcome in this cohort was examined and
before any member for this study was extracted (SHA-256
`f9713d9c76dbe6e6f6cff121d78347ccd06d0414a7cb3b96826a5625435fa383`).
Cohort: 2022Q1–2022Q2 originals, amendments through 2024Q2 —
no unit or outcome overlaps Study 101's 2023Q1–2023Q2 cohort.
The three corrections registered in advance were: the primary
outcome is amendment-with-numeric-change (share of matched
face values changed > 0), not plain amendment; the simpler
competitor is cleaned (form, filer status, and pre-filing size
proxies only — pre-period volume from 2021Q3–2021Q4 and
log registrant count on the filing — so outcome leakage of
the Study 101 kind is impossible by construction); and
share-changed is the registered revision-size measure, with
the predictor standardised within form-by-filer-status cells
and capped at ±3. This is a prediction result about amendment
of SEC filings. It is not a theorem result, it does not change
any theorem label, and it does not rescue the falsified
dwell-by-memory result or the withdrawn memory and reflexive
benefit claims. Three defects found after the registered run
are reported prominently below: the log-registrant-count
competitor variable separates the training outcome, the
registered shuffled-lag control permutes at the wrong level
for a cell-standardised predictor, and one exploratory
variant was miscomputed by a code bug. None of the three
changes the registered verdict under the corrected
sensitivities, which are labelled post-hoc wherever they
appear; the registered numbers are reported first and
unchanged.

## Verdict in one paragraph

The registered conjunctive claim is **supported**. On held-out
registrants, adding form- and filer-status-conditioned filing
lag to the cleaned simpler model raises AUC for
amendment-with-numeric-change from 0.6080 to 0.6572, a
difference of **+0.0492** (registrant-cluster bootstrap 95% CI
+0.0157 to +0.0869; 99% CI +0.0052 to +0.1025), clearing the
registered 0.02 failure term by roughly two and a half times
at the point estimate, though the 95% interval does not
exclude values below 0.02. The lag coefficient is +0.4997 per
capped within-cell standard deviation (cluster-robust SE
0.1140, z = 4.38, p = 1.17e-05), positive as registered.
Correction latency predicts the share of matched values
changed with Spearman rho = **+0.363** over 323 measurable
linked pairs (cluster-bootstrap 95% CI +0.250 to +0.467).
All three family tests survive Holm at family alpha 0.01
(Holm-adjusted p = 0.003, 2.3e-05, and < 0.001 at bootstrap
resolution respectively), both directions are positive, and
the 0.02 size term passes, so the failure term is not
triggered. The calibration facts replicate Study 101 closely:
2.47% of the cohort amend within 730 days, 1.29% amend with a
numeric change, and 48.0% of linked amendments change no
matched face-financial value at all (Study 101: 2.82%, 1.52%,
46.3%). The honest qualifications are that the holdout has
only 75 events, so the AUC increment is imprecisely estimated;
that the cleaned competitor itself transports poorly across
the split (its pre-period volume coefficient reverses its
usefulness out of sample, and its registrant-count variable
separates), which flatters the increment relative to a
stronger competitor — dropping both size proxies still leaves
+0.0467, post-hoc; and that two secondary checks are weak:
the pooled increment for plain amendment is only +0.0165
(by-form increments +0.039 and +0.036; the pooled figure is
compressed because form and filer status already separate
pooled prevalence), and the exploratory time holdout
increment is +0.0142 with a negative 10-K stratum. The
registered claim passes; it passes as a ranking result at a
1.29% base rate, not as precise individual prediction.

## Data and extraction

Source: U.S. Securities and Exchange Commission, Financial
Statement Data Sets, quarterly archives
`https://www.sec.gov/files/dera/data/financial-statement-data-sets/{quarter}.zip`.
Only the `sub.txt` member of each archive was extracted, by
HTTP range requests against the zip central directory and the
member's compressed byte range; whole archives were not
retained. Twelve archives (2021q3–2024q2: two pre-period
quarters for the competitor, two cohort quarters, ten
follow-up quarters counting the cohort quarters) totalling
1,321,729,964 bytes were represented by 7,670,560 bytes
transferred. Extracted members, with SHA-256 hashes (the
2023q1–2024q2 hashes match Study 101's extraction of the same
members exactly, an independent check on the route):

| Quarter | Archive bytes | Transferred | `sub.txt` bytes | Rows | SHA-256 of `sub.txt` |
|---|---|---|---|---|---|
| 2021q3 | 97,252,395 | 643,352 | 2,268,169 | 7,499 | `325ebe0b81ae8f58b8838d978964e69c27b29f31a02a6b980af61a3db7236e3c` |
| 2021q4 | 102,642,081 | 648,338 | 2,284,171 | 7,556 | `2e3112ec4f8e291d091dd20bd584b600f452094930c6838e1e6a582a8c3829ff` |
| 2022q1 | 103,669,919 | 625,717 | 2,181,982 | 7,237 | `0602161b3e42b93f5497f8c877392237aa6f6f267548813d2c4fb8447af06d2e` |
| 2022q2 | 97,089,251 | 721,262 | 2,583,817 | 8,509 | `7626538fe45445bd0b926ef15bed0289fccbf97cd8b7a1201688c5c932ab7d90` |
| 2022q3 | 97,589,396 | 650,341 | 2,257,608 | 7,474 | `bfca5d4af747b5daf2d0c87549460847cf0a80a7dfb180ce7c71028459b0e435` |
| 2022q4 | 111,091,525 | 630,321 | 2,200,127 | 7,280 | `2329a871f5fc1211f9efbf5de7510f97e852b438b19c67971162a11e162fce84` |
| 2023q1 | 113,974,946 | 596,523 | 2,037,632 | 6,754 | `cdac82dc4c6cb6ed63b37eabbab49f5c7b7f58e3e0f7495d0280684adbce510c` |
| 2023q2 | 116,914,392 | 686,218 | 2,446,972 | 8,039 | `ce8187645c8e6ddcd0fe3acad5a9c4f04df1937dd18b40679f02a5a8a2354a54` |
| 2023q3 | 117,776,944 | 616,375 | 2,132,903 | 7,067 | `39018609468f6ff75d3f79c29bec8b8af266d77b53b9adade9a45365b6909021` |
| 2023q4 | 120,272,357 | 600,267 | 2,077,229 | 6,882 | `b8124ce83f4f595f0de85c955716a9d683f5e843f8ff14ce2633b2d0079412b7` |
| 2024q1 | 124,336,804 | 595,433 | 1,811,493 | 6,028 | `4a69e3aa0e42cac4056238f17c260ccb1a35b53cd67c76776c2581818fbfbb66` |
| 2024q2 | 119,119,954 | 656,413 | 2,330,878 | 7,675 | `b40357b0abfd25415c8512b937d340ad00178e37bac1da937745afbd79589541` |

`num.txt` members for the nine quarters containing a linked
original or first amendment (2022q1–2023q4 and 2024q2; no
linked submission was filed in 2024q1) were range-streamed in
8 MB chunks with 8 parallel range requests, decompressed
incrementally, and filtered during processing to the 646
linked submission identifiers; full members were not stored.
Nine members totalling 837,153,890 bytes transferred
(compressed members 77.8–103.8 MB each; 3.05–3.70 million rows
scanned per quarter, 30.60 million in total) yielded 216,422
rows, and every one of the 646 target submissions was found
in its filing quarter (225, 231, 71, 60, 35, 15, 4, 3, and 2
targets by quarter respectively). Full decompressed-stream
SHA-256 hashes, member sizes, and row counts per quarter are
in `num_extraction_log.json` kept with the registration; the
retained linked-rows file (28,095,352 bytes) hashes to
`df324a3d300fec71afa49aae4aae1b0ce995784e413d7f146c07ecf2d28e76ca`.

## Cohort

Originals are 10-K and 10-Q submissions in 2022Q1–2022Q2,
one unit per (`cik`, `period`, `form`), followed for
amendments (10-K/A, 10-Q/A, same `cik` and `period`, filed
after the original) through 2024Q2, outcome window 730 days
from the original filing date. Flow: 15,746 submissions in
the cohort quarters, 13,134 of them 10-K (5,714) or 10-Q
(7,420); 0 excluded for missing dates; 67 excluded for lag
outside [0, 365] days (one at −45 days, the rest 373 to 2,532
days — very late filings whose exclusion is a registered
choice whose cost is noted below); 1 duplicate dropped.
Final cohort: **13,066 units from 6,662 registrants**
(5,684 10-K, 7,382 10-Q; 5,963 units filed in 2022Q1, 7,103
in 2022Q2; filing dates 3 January to 30 June 2022, so every
730-day window closes by 29 June 2024, inside the follow-up
quarters — follow-up is complete, no censoring). Units per
registrant: mean 1.96, median 2, maximum 5. Inference
clusters by registrant throughout; filing counts are never
used as n. No linked pair was unmeasurable (below), so the
primary analysis set is the full cohort of 13,066.

Filing lag (`filed` minus `period`, days) by form: 10-K
median 69, interquartile range 56–89, 90th percentile 95,
mean 71.9, SD 21.0, maximum 286. 10-Q median 40, IQR 35–45,
90th percentile 46, mean 41.6, SD 20.0, maximum 365. Within
form, median lag rises steeply across filer status (10-K:
`1-LAF` 55, `2-ACC` 67.5, `4-NON` 88; 10-Q: 35, 36, 43),
which is why the predictor is standardised within
form-by-status cells and why the competitor conditions on
status. Cohort composition by `afs`: `4-NON` 7,321 units,
`1-LAF` 4,508, `2-ACC` 1,237; no missing category occurred.
Pre-period volume (non-amended submissions in 2021Q3–2021Q4)
is 2 for 10,752 units (82.3%), 0 for 492 (3.8%), 1 for 836,
and 3 or more for 986; the pre-period files contain 15,055
submissions, 14,070 non-amended, latest filed 30 December
2021, before every cohort filing. Log registrant count is
positive for only 213 units (1.6%) — the sparsity behind the
separation defect reported below.

## Bridge: linkage, amendment, and numeric-change rates

Follow-up quarters contain 1,972 amended-form submissions
(836 10-K/A, 1,136 10-Q/A). Of these, 357 match a cohort unit
on `cik` + `period` + base form at any date; 9 were filed on
or before the matched original (excluded), 345 fall within
730 days after it, 3 fall after 730 days. The remaining
1,615 amended submissions match no cohort unit — they amend
periods outside the cohort, as expected.

**Amendment rate: 323 of 13,066 units amended within 730
days, 2.47%** (10-K 3.59%, 204/5,684; 10-Q 1.61%, 119/7,382;
2022Q1 cohort 3.00%, 2022Q2 cohort 2.03%). Amended units
carry a mean of 1.07 linked amendments (maximum 3; 19 units
have two or more). Study 101's corresponding figures were
2.82% overall, 3.92% and 1.97% by form. The supplied
`prevrpt` flag equals 1 for 345–608 submissions per quarter
across 2021Q3–2024Q2 in this extraction (401 in 2022Q1, 413
in 2022Q2), most of them not amended forms; as in Study 101
it is not a correction measure in any quarter examined, and
cross-quarter linkage remains the working bridge.

**Correction latency** (original filing to first linked
amendment): median 109 days, IQR 28.5–232, 90th percentile
337, mean 148.6, maximum 711. By form: 10-K median 98 days
(IQR 25.8–233.8), 10-Q median 136 days (IQR 52–223.5).
41.5% of first amendments arrive within 90 days, 63.8%
within 180, 92.9% within 365 (Study 101: median 97 days,
45.7%, 66.6%, 93.7%). A one- or two-quarter follow-up would
again miss a third to a half of amendments.

**Numeric matching.** All 323 linked pairs are measurable
under the registered corrected key (`tag`, `ddate`, `qtrs`,
`uom`, `segments`, `coreg`); 0 pairs have fewer than 10
matched rows, 0 matched zero rows, and 0 duplicate key rows
were dropped. Matched rows per pair: median 215, mean 236.8,
IQR 128.5–306.5, maximum 876. **155 of 323 linked amendments
(48.0%) change no matched face-financial value at all**
(10-K 57.8%, 118/204; 10-Q 31.1%, 37/119), replicating Study
101's 46.3% (54.9% and 32.8% by form). The share of matched
values changed has median 0.70%, mean 6.87%, 75th percentile
9.9%, 90th percentile 21.9%, maximum 66.7%. The median
absolute relative change is again degenerate (median zero,
90th percentile zero), confirming that share-changed, not
median gap, is the right registered measure.

**Primary outcome prevalence: amendment-with-numeric-change
is 168 of 13,066 units, 1.29%** (10-K 1.51%, 86/5,684; 10-Q
1.11%, 82/7,382; 2022Q1 cohort 1.21%, 2022Q2 cohort 1.35%).
By filer status: `4-NON` 1.84% (135/7,321), `2-ACC` 0.97%
(12/1,237), `1-LAF` 0.47% (21/4,508); plain amendment rates
by status are 3.51%, 2.10%, and 0.89% respectively. The
status gradient and the lag gradient run together, as
registered confounding requires the competitor to absorb.

Composition by correction latency replicates Study 101's
pattern with one non-monotone bin: amendments arriving
within 30 days (83 pairs) are 78.3% numerically inert, median
share changed 0.0%; at 31–90 days 43.1% are inert (median
share 3.9%); 91–180 days 34.7% (7.1%); 181–365 days 40.4%
(1.4%); beyond 365 days (23 pairs) 21.7% (17.1%). Quick
amendments are mostly non-numeric; late amendments are
mostly numeric revisions.

Amendment and numeric-change rates by within-form lag
quartile (full cohort, descriptive) are monotone in both
forms. 10-K quartiles (cutpoints 56, 69, 89 days):
numeric-change rates 0.38%, 0.62%, 1.71%, 3.25% (5, 9, 25,
47 events); amendment rates 0.98%, 2.34%, 4.03%, 6.78%.
10-Q quartiles (cutpoints 35, 40, 45 days): numeric-change
0.31%, 0.52%, 0.99%, 2.43% (5, 9, 21, 47 events); amendment
0.44%, 0.87%, 1.56%, 3.31%. The slowest quarter of filers
amends with a numeric change at roughly eight times the rate
of the fastest quarter in both forms.

**Shuffled linkage control.** Permuting `cik` labels among
the 1,972 amendment submissions (999 permutations, seed 105,
form, period, and filed date preserved) and re-linking gives
a mean spurious linkage rate of 1.546% (SD 0.061, 95th
percentile 1.645%, maximum 1.783%), against the true 2.472%
(empirical p = 0.001). The bridge passes: registrant identity
carries the linkage, at 1.60 times the shuffled rate (Study
101: 1.70). Linkage specificity is again real and modest,
because period-end dates are concentrated.

## Prediction: registered primary family

Design as registered: registrant-disjoint split by SHA-256
of `"105:" + cik` (training 6,476 units, 3,293 registrants,
93 numeric-change events, 1.44%; holdout 6,590 units, 3,369
registrants, 75 events, 1.14%; zero registrant overlap).
Cleaned simpler competitor: logistic regression on `afs`
category (reference `4-NON`), form, log(1 + pre-period
non-amended volume), and log registrant count. Full model:
the same plus capped within-cell standardised lag. Fitted on
training registrants, evaluated once on holdout registrants.

| Stratum | n | Events | Simpler AUC | Full AUC | Difference | 95% CI (cluster bootstrap) |
|---|---|---|---|---|---|---|
| Pooled | 6,590 | 75 | 0.6080 | 0.6572 | **+0.0492** | [+0.0157, +0.0869] |
| 10-K | 2,873 | 36 | 0.6133 | 0.6824 | +0.0691 | [+0.0135, +0.1236] |
| 10-Q | 3,717 | 39 | 0.6082 | 0.6418 | +0.0336 | [−0.0050, +0.0756] |

99% interval for the pooled difference: [+0.0052, +0.1025]
(2,000 registrant-cluster bootstrap resamples, seed 105;
0.15% of resamples at or below zero, two-sided bootstrap
p = 0.003). By-form intervals are descriptive, outside the
family: the 10-K increment is the larger, the 10-Q interval
includes zero at 95% (bootstrap p = 0.096) on 39 events.
The pooled increment +0.0492 sits between the strata, as it
should. For scale against Study 101: the cleaned-competitor
increment there was +0.0414 for plain amendment and +0.0428
for numeric-change amendment (both exploratory, 90 holdout
events); this fresh-cohort registered increment for the
numeric-change outcome is +0.0492 on 75 holdout events.
The two are consistent; neither is precise.

**Lag coefficient (family test 2).** +0.4997 per capped
within-cell standard deviation of lag on the training fit
(registrant-cluster-robust SE 0.1140, z = 4.38, two-sided
p = 1.17e-05, odds ratio 1.65). Positive as registered, and
unlike Study 101's per-SD coefficient (p = 0.030, outside its
family alpha), it survives easily — the cell standardisation
and ±3 cap registered here remove the tail inflation that
weakened the Study 101 coefficient. The post-hoc corrected
uncapped variant (below) gives a smaller per-SD coefficient
(+0.2122, SE 0.0466, p = 5.3e-06) and a smaller AUC increment
(+0.0261), so the cap is doing real work and is part of the
registered predictor, not a cosmetic choice.

**Latency–share association (family test 3).** Spearman rho
between correction latency and share-changed over all 323
measurable pairs is **+0.363** (registrant-cluster bootstrap
95% CI +0.250 to +0.467, 99% CI +0.219 to +0.491, no
resample at or below zero, bootstrap p < 0.001 at resolution;
scipy p = 1.7e-11 ignoring clustering). Study 101's
exploratory figure was +0.456; the fresh-cohort registered
figure is smaller and of the same order. Lag itself is
negatively associated with share-changed among amended units
(rho = −0.154, p = 0.0055), replicating Study 101's −0.143:
slow original filers who amend tend to amend sooner and more
inertly. Held-out R-squared for share-changed on the
registrant split (169 training pairs, 154 test pairs,
descriptive, outside the family) is +0.133 for latency alone
against −0.092 for lag alone and +0.082 for both together —
latency carries revision-size information that lag does not,
and lag adds nothing once latency is in (Study 101: 0.172,
−0.028, 0.150).

**Multiplicity and failure term.** Registered family of
three tests, Holm at family alpha 0.01: pooled AUC
difference raw p = 0.003, Holm-adjusted 0.003; lag
coefficient raw p = 1.17e-05, Holm-adjusted 2.3e-05;
latency–share rho bootstrap p = 0 at resolution,
Holm-adjusted 0. All three pass. The AUC increment +0.0492
clears the 0.02 failure term at the point estimate; both
directions are positive. The conjunctive registered claim is
therefore **supported**. The qualification that must travel
with it: the 95% interval [+0.0157, +0.0869] does not exclude
increments below 0.02, so "clears 0.02" is a point-estimate
statement at 75 holdout events, exactly as the narrow pass in
Study 101 was, in the opposite direction of comfort.

**Shuffled lag control — registered version flawed, corrected
version clean.** As registered, lag was permuted within form
on the holdout (999 permutations, seed 105, coefficients
fixed): mean AUC difference −0.0567, SD 0.0220, 95th
percentile −0.0215, maximum +0.0576, empirical p = 0.002.
That distribution is not a valid null for this predictor.
Permuting within form breaks the lag–status association, so
the cell-standardised shuffled score carries filer-status
information (events are disproportionately `4-NON`), which
produces a heavy right tail: the largest permutation
(+0.0576) is isolated, the next largest being +0.0107, and a
second seed (999, post-hoc) gives mean −0.0556, maximum
+0.0057. The negative mean itself is expected noise dilution:
adding a permuted score with coefficient 0.50 to the simpler
score degrades ranking on average. The corrected control,
permuting lag within form-by-status cells (post-hoc,
exploratory), gives mean −0.0105, SD 0.0134, 95th percentile
+0.0113, maximum +0.0261, empirical p = 0.001 at seed 105,
and mean −0.0099, maximum +0.0341, p = 0.001 at seed 999.
Unit-level lag information, not its distribution, carries
the increment. The registered control is reported as
registered and labelled flawed; the corrected control is
post-hoc and does not retroactively become registered.

## Defect: the registrant-count competitor variable separates

No numeric-change event occurs among the 213 units with
registrant count above 1 — 0 of 85 in training, 0 of 128 in
holdout (1 of the 213 amends at all, numerically inertly).
The registered log-registrant-count coefficient therefore
diverges: the fitted value is −37.16 in the full model
(−37.68 in the simpler model), a separation artefact stopped
by the iteration limit and ridge, with a meaningless
cluster-robust SE of 0.42. In both models those 128 holdout
units are ranked at the bottom, which, since none is an
event, flatters both AUCs roughly equally. The post-hoc
sensitivity dropping log registrant count (exploratory) gives
simpler AUC 0.6060, full AUC 0.6550, increment **+0.0490**
(10-K +0.0716, 10-Q +0.0341), lag coefficient +0.5042
(SE 0.1133, p = 8.6e-06). The separation does not drive the
result, but a competitor variable that is 98.4% constant and
separates when it is not is a design defect: it should not
have been registered, and no future registration should carry
it in this form.

A related competitor weakness, not a defect of construction
but of transport: pre-period volume's training coefficient is
+1.09 (SE 0.45), driven by high event rates at volume 3–4 in
training (4.2% and 5.3%), but in holdout the pattern is
different (volume 0: 3.5%, volume 2: 0.9%, volume 3: 3.5%,
volume 4+: 0 of 139). The competitor's holdout AUC of 0.6080
is therefore depressed by its own volume term: dropping
pre-period volume (registered exploratory variant) raises
simpler AUC to 0.6263 and full AUC to 0.6709, increment
+0.0446; dropping both size proxies (post-hoc) gives 0.6234
to 0.6700, increment +0.0467 (10-K +0.0839, 10-Q +0.0651).
So part of the registered +0.0492 is competitor weakness
rather than lag strength — roughly 0.003–0.005 of it by these
variants — and the increment against an afs-plus-form-only
competitor, the strongest simple competitor here, is +0.0467.
That still clears 0.02 with room. It also means pre-period
submission volume, at least as a raw log count over two
quarters, is a poor size proxy in this population: 82% of
units sit at exactly 2, and the tails are small-count noise.

## Secondary and exploratory results, labelled

- **Plain amendment outcome** (Study 101's primary outcome,
  same split and models, outside the family): pooled AUC
  0.6829 to 0.6993, increment **+0.0165**, below the 0.02
  size term, on 154 holdout events; by form, 10-K 0.6400 to
  0.6789 (+0.0389) and 10-Q 0.6146 to 0.6508 (+0.0361). The
  pooled increment is compressed because form and status
  already separate pooled amendment prevalence (simpler pooled
  AUC 0.6829 exceeds both within-form AUCs), leaving less
  pooled ranking for lag to add, while within each form the
  increment is comfortably above 0.02. Dropping the separating
  registrant-count variable (post-hoc) gives pooled +0.0175.
  Read plainly: in this cohort, lag's pooled incremental
  discrimination for *any* amendment is below registered size
  even though its within-form and numeric-change increments
  are above it. This does not fail the registered claim,
  whose outcome is numeric-change amendment, but it bounds
  how the result may be stated: the supported claim is about
  amendments that revise reported values.
- **Time holdout** (fit 2022Q1, evaluate 2022Q2; exploratory;
  5,660 of 6,476 test registrants also in training): AUC
  0.6939 to 0.7081, increment +0.0142; 10-Q +0.0289
  (6,265 units, 68 events), 10-K **−0.0219** (838 units, 28
  events — 10-Ks filed in the second quarter are late filers
  for December year-ends, a selected stratum where lag's
  meaning changes). Temporal transport within the half-year
  is weaker than registrant transport, driven by that
  stratum. It cannot promote or demote the registered
  primary, but it is a real caution about the late-10-K
  subpopulation.
- **Lag functional form** (exploratory, same holdout):
  within-form-only capped standardisation +0.0437 (10-K
  +0.0546, 10-Q +0.0371); log lag +0.0317; corrected uncapped
  within-cell standardisation +0.0261 (post-hoc correction of
  the bug below). Every variant is positive and above 0.02;
  the registered capped cell form is the strongest, which is
  expected since it was chosen from Study 101's sensitivities
  — that selection is exactly why this fresh cohort, rather
  than Study 101 itself, is the test.
- **Unmeasurable-coded-zero** sensitivity is identical to the
  primary, because no pair was unmeasurable.

## Limitations, stated plainly

- **Numeric-change amendment is not proof of error
  correction.** A changed value may be a reclassification or
  an update. The primary outcome is narrower than plain
  amendment — it excludes the 48.0% of amendments that change
  nothing — not a restatement measure.
- **First amendment only.** 19 units have two or more linked
  amendments; a numerically inert first amendment followed by
  a numeric second is coded 0. Bounded and small.
- **Coverage.** The Financial Statement Data Sets contain
  submissions with XBRL face financials. Amendments without
  XBRL face financials are invisible; 2.47% and 1.29% are
  lower bounds on EDGAR rates, and differential invisibility
  by lag would bias the prediction in an unknown direction.
- **Confounding.** Lag is conditioned on form and filer
  status, in the competitor and in the predictor's
  standardisation. Fiscal calendar, industry, registrant
  complexity, auditor identity, and reporting cost are not in
  `sub.txt`. This is a prediction result, not a causal
  estimate of audit delay.
- **Excluded very late filers.** The registered lag cap
  excluded 67 filings (one negative lag, 66 above 365 days),
  plausibly among the most amendment-prone. The estimate is
  for lag in [0, 365] and likely understates the full-range
  gradient.
- **Precision.** 75 holdout events. The increment's 95%
  interval spans +0.016 to +0.087; the 10-Q stratum interval
  includes zero. Two cohorts (101 and 105) now give cleaned
  numeric-change increments of +0.043 and +0.049, but each
  individually is imprecise, and pooling them post-hoc would
  need its own registration to be a claim.
- **Registrant recurrence.** Registrants recur between Study
  101 and this cohort, so this is a fresh-unit, fresh-outcome
  replication, not a fresh-population one. The split seed was
  changed so the same registrants are not systematically the
  holdout in both studies.
- **Competitor quality.** As reported above, the registered
  competitor contains a separating variable and a poorly
  transporting volume term. The increment against the
  strongest simple competitor (afs + form) is +0.0467
  post-hoc, so the verdict does not hinge on competitor
  weakness, but the registered +0.0492 should be quoted with
  that context.
- **No-amendment-route negative control** remains not
  constructible in this dataset and was not replaced by a
  looser control. The shuffled-linkage control passes; the
  shuffled-lag control passes in its corrected (post-hoc)
  form and is flawed as registered.
- **Low base rate.** At 1.29% prevalence, even top-quartile
  10-K filers amend with a numeric change at 3.25%. This is a
  ranking result, not individual predictability with
  precision.
- **One fresh cohort.** Two quarters of originals in one
  year, the year before Study 101's. Transport to other
  years, to 20-F filers, and to the late-10-K stratum (where
  the time holdout is negative) is untested or cautioned.

## Deviations from the registration

None in cohort, outcome, linkage, numeric matching, split,
primary models, family, or failure terms; the registered
analysis was run once. Three defects found after that run,
each reported with both versions:

1. **Registrant-count separation** (design defect, above):
   registered coefficient −37.16 is a separation artefact;
   dropping the variable post-hoc gives increment +0.0490
   against the registered +0.0492. Registered result stands.
2. **Shuffled-lag control level** (design defect, above):
   registered within-form permutation is not exchangeable for
   a cell-standardised predictor (mean −0.0567, isolated
   maximum +0.0576, p = 0.002); corrected within-cell
   permutation post-hoc gives mean −0.0105, maximum +0.0261,
   p = 0.001. The control's conclusion is unchanged; its
   registered form was wrong.
3. **Exploratory uncapped variant bug** (code defect): in the
   registered run, the exploratory `cell_uncapped` variant
   was in fact capped, because the cap condition tested a
   string suffix that "cell_uncapped" also satisfies; it
   therefore duplicated the primary increment exactly
   (+0.0492). Corrected post-hoc, the uncapped increment is
   +0.0261. The primary predictor (`cell_capped`) was
   computed correctly throughout; only that exploratory
   variant was affected. The fix and the post-hoc checks are
   in `posthoc105.py`, with output in
   `results/posthoc105.json`; the registered run's output is
   preserved in `results/results105.json` and
   `results/final_stdout.json`.

Implementation notes: analysis code was tested end-to-end on
synthetic data before extraction (`synth_test.py`), which
caught a singular-matrix risk from constant competitor
columns; the mechanical rule adopted before extraction —
drop a competitor column with zero training variance — was
not triggered in the real data. Bootstrap p-values are
reported at bootstrap resolution. All post-hoc and exploratory
analyses are labelled as such wherever they appear.

## Assignment of the result

Bridge: cross-quarter linkage again recovers a
non-degenerate amendment record (2.47%, 1.60 times the
shuffled rate, latency median 109 days), and the numeric
check again shows about half of amendments (48.0%) revise no
reported value. Prediction: on a fresh cohort with no unit
overlap with Study 101, form- and status-conditioned filing
lag predicts amendment-with-numeric-change on held-out
registrants beyond a cleaned, leakage-free simpler model,
increment +0.0492, clearing the registered 0.02 failure term;
the lag coefficient (+0.4997, p = 1.17e-05) and the
latency–share-changed association (rho = +0.363) both
survive Holm at family alpha 0.01. The registered conjunctive
claim is supported. The bounds on that support are equally
part of the result: 75 holdout events and a 95% interval that
does not exclude sub-0.02 increments; a competitor whose
weakness contributes a few thousandths to the increment
(+0.0467 against afs + form alone, post-hoc); a pooled
plain-amendment increment below 0.02 (+0.0165) despite
within-form increments above it; and a weak time holdout
(+0.0142, negative late-10-K stratum). Together with Study
101, the programme now has two independent-cohort,
leakage-free estimates of lag's increment for numeric-change
amendment of the same sign and similar size (+0.043
exploratory there, +0.049 registered here), and two
latency–share associations (+0.456 exploratory, +0.363
registered). Nothing here changes a theorem label, and the
programme-level terms in the real-measurement preregistration
are unaffected by passes in a single domain.
