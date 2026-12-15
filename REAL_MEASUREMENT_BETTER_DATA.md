# Real Measurement, Better Data: Three Blockages Removed, One Download Outstanding

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: data pinning and bridge validation only. No prediction
result is claimed. The earlier round ended with three named
blockages: contestability had aggregates without unit records
or a no-appeal control; payment contingency had contingent
payments without a fixed comparator or realised output; organ
quantities were absent from public fitness tables. This round
looked at different data rather than looser data. All three
blockages are removed at bridge level. One organ quantity,
Brake gain and delay, is pinned exactly but its host blocked
the download, so no Brake number is claimed. The prediction
stage is registered in
REAL_MEASUREMENT_BETTER_DATA_PREREGISTRATION.md, SHA-256
087aa2f85c58c30585a95b80bb99258477043635154983716ec5dfdb7445af06,
before any outcome estimand is run. Bridge numbers below were
computed from downloaded, hashed files; full per-track reports,
scripts, and results files are kept with the working records.

## 1. Contestability: EOIR unit records with a by-rule no-appeal control

Source: U.S. Executive Office for Immigration Review case data,
https://www.justice.gov/eoir/foia-library-0 . The primary file
route returned HTTP 403 from the working machine, so the
bridge extract was taken from a documented mirror build of the
September 2026 archive,
https://huggingface.co/datasets/Nason/eoir-database , reading
filtered columns and rows rather than the full 4.7 GB file.
Licence is unverified at the primary source; the mirror states
public domain as a U.S. government work. The extract is not
redistributed on that basis, and re-pulling the primary archive
is a registered gate before outcome work.

What makes this the right data: unit proceedings linked to
Board of Immigration Appeals appeals, immigration-judge codes,
court, custody, presence, nationality, language, decision
codes and dates, and, decisively, a no-appeal-route control
class inside the same judge system. The official page
https://www.justice.gov/eoir/appeal-immigration-judges-decision
states the Board cannot review credible-fear, reasonable-fear,
or claimed-status review decisions. Those classes sit in the
same tables with the same adverse/favourable code structure.
Extract: 5,239,370 proceedings completed 2015-2024 and
554,332 appeals filed 2015-2025; 85 MB, hashed.

Bridge numbers. Appeal within 90 days of an adverse decision:
removal 16.04 percent (263,025 of 1,639,834), withholding
34.77 percent, asylum-only 43.02 percent, against credible
fear 0.087 percent and reasonable fear 0.48 percent. Control
leakage is 265 linked appeal rows, a 0.17 percent noise floor,
reported rather than defined away. Filing party tracks
outcome, a coding specificity check. Correction among decided
linked appeals: respondent appeals 11.23 percent remand or
sustain, government appeals 81.7 percent. That asymmetry is
not capture evidence by itself: government selection and
respondent detention, deadline, and representation constraints
are the competitors to beat, and remand is process correction,
not final relief. Latency: appeal filing median 26 days, Board
decision median 485 days, with undecided share rising to 65.7
percent for 2024 completions, so outcome work is restricted to
earlier completions or must model censoring. Judge variance:
raw removal-rate standard deviation 0.163 across judges against
0.012 binomial, but shuffled judge labels within court and year
still give 0.133, so most raw variance is docket composition;
judge-identity excess is about 0.094. The dominant simpler
competitor is presence and custody: appeal after removal is
0.37 percent in absentia, 10.6 percent detained and present,
59.5 percent non-detained and present. Any contestability
measure that ignores that is measuring detention.

Runner-up: Federal Judicial Center Integrated Database,
unit civil and appellate records, but judge codes are blank in
public files and there is no no-appeal control. Rejected with
reasons recorded: per-judge aggregates, appealed-only records
without denominator, complaint data without reversal.

## 2. Payment contingency: tenancy contracts with both forms and realised output

Source: ICRISAT Village Dynamics in South Asia, raw Cropping
Pattern and Output module, https://doi.org/10.21421/D2/HDEUKU ,
CC BY 4.0 verified in the deposit terms. The compiled plot
table alone is insufficient: it collapses fixed-rent and
share leasing into one flag and drops rent. The raw module is
essential. Coverage: semi-arid tropics India 2009-2014 and
East India 2010-2014, 30 villages; 26,050
household-year-subplot-season-contract units after aggregation.
Columns verified from the downloaded files include ownership
status with leased-in fixed rent and leased-in crop share as
distinct codes, rent value and period, plot area, and output
quantity and price for main and by-product. For shared plots
the questionnaire records actual rent paid after harvest; that
was tested, not assumed.

Bridge numbers, semi-arid tropics, season units with positive
output and payment. Share contracts, n 622: payment-output
log correlation 0.646, within village-year 0.644, median
payment 0.32 of output value. Fixed rent, n 1,272: log
correlation 0.405, within 0.331. Owned plots, the negative
control, n 11,747: 0.311, at fixed-rent level, not share
level. Cleanest subsample, rent recorded per season: share
0.708 against fixed 0.176. Shuffled contract labels: observed
share-minus-fixed log-correlation difference 0.241, permutation
mean -0.001, standard deviation 0.044, zero of 999
permutations reach it. The recorded share payment really is
state-contingent in this region; the fixed payment mostly is
not, and its residual covariation is plot-quality sorting,
which the design must condition on.

Two honest failures inside the find. East India fails the
bridge: share log correlation 0.117 by season, payments
heavily rounded, behaving as stated valuation rather than
post-harvest transfer. East is excluded in advance; pooling
would corrupt the estimand. Matched mean payment is not
automatic: raw mean payment ratio share to fixed is 1.52,
medians close, common support wide, so exact matching needs
reweighting with effective sample size reported. Common
shocks: 160 village-year cells, village-year mean log output
standard deviation 0.465; rainfall correlates only 0.12 with
village-year output, so leave-one-out village-year mean output
is the registered shock proxy and rainfall a cross-check.
Power: powered for large interactions only, roughly 0.15 to
0.30 log points per unit shock after clustering.

Runner-up: Uganda tenancy randomised trial,
https://doi.org/10.7910/DVN/XCB9F9 , CC0, randomised share
intensity with a matched-mean lump arm, but no pure fixed-rent
arm and weak common-shock variation: a sign check on the share
margin, not the interaction estimand. Rejected with reasons:
mortgage loan-level data behind registration with no borrower
output and rate contingency rather than output contingency;
income-contingent student loans closed administrative data;
microequity trial with ideal design and no public microdata,
author or registry request named as next step.

## 3. Organ quantities: direct assays for four of five, Brake pinned

Skin, direct and downloaded. Cano Muniz et al. 2025, Nature
Microbiology, porin permeability,
https://pmc.ncbi.nlm.nih.gov/articles/PMC12669030/ , CC BY 4.0
verified. Single-cell ciprofloxacin fluorescence time series,
79,315 rows, strains including porin deletions and an
efflux-deletion negative control. Influx slope ratio to wild
type: efflux control 0.97, porin deletions 0.50, 0.39, 0.32.
The control separates influx from retention exactly as the
bridge requires. Limit: normalised fluorescence per second,
not molecules per cell per second; absolute flux needs
calibration not in the source data.

Spotlight, direct weights with a provenance limit. Schmidt et
al. 2016 absolute E. coli proteome,
https://pmc.ncbi.nlm.nih.gov/articles/PMC4888949/ , computed
on a documented extraction because the publisher supplement
was blocked; licence unverified for the mirror. 2,347 proteins
by 11 carbon conditions, each column summing to about
1,000 mg/g: true allocation weights. Top-10 proteins hold
0.22 to 0.30 of mass; pairwise reallocation distance median
0.30; translation block 165 mg/g on acetate to 259 mg/g on
glucose. Limit: condition means, no replicates; reliability
needs the publisher workbook or PRIDE PXD000498.

Brake, pinned, not downloaded, no numbers. Granados et al.
yeast Hog1 dynamics, https://doi.org/10.7488/ds/2214 : file
list and README verified, cells-by-time matrices from which
gain, delay, and adaptation are directly estimable, with a
rich-to-rich no-step control. Every download request to that
host closed without response from the working machine. Second
route, chemotaxis FRET archive on Dryad, CC0 verified, also
download-blocked. Until one route delivers, Brake stays
unmeasured. It will not be filled from fitness or another
organ.

Watcher, direct at aggregated level. Sharma et al. 2026 SSB
foci after ultraviolet damage,
https://doi.org/10.6084/m9.figshare.31144990 , licence
unverified. Nineteen time slices, wild type and repair
mutants, about 100 to 212 cells per slice. Pre-damage mean
foci per cell 0.019, monitor near zero before damage;
persistence area ratios to wild type from 0.51 to 2.84 across
mutants; onset estimable within one or two 10-minute slices.
Limit: strain-by-time means, not single-cell latency; the
per-cell archive is pinned for that.

Memory, direct and parsed. Julou and van Nimwegen lac
induction, https://doi.org/10.5281/zenodo.3894719 , CC BY 4.0
verified. Glucose-lactose switching with glucose gaps of 6 to
24 hours and never-primed controls; 36 experiments, 3-minute
frames. Dynamic range 25 to 45 times; re-induction faster
than first induction at hourly resolution; never-primed
controls rise only after the late switch. Per-cell lag
distributions are the registered next step, not claimed here.
This measures priming dwell in this system. It does not rescue
the withdrawn integrated memory-benefit claim or the falsified
dwell-by-memory market result.

## What changed, and what did not

Changed: contestability now has unit records, a by-rule
no-appeal control, judge identity, and latency; payment
contingency now has both contract forms, payment made,
realised output, and village-year common shocks in one file;
four organ quantities have direct assays with controls instead
of fitness proxies. The three sentences that ended the last
round, that these predictions wait for operator records or a
controlled protocol, are no longer true at bridge level.

Not changed: no prediction has been run on any of it; capture
itself is still not observed, only proxies; contract selection
is still a confound; Brake is still unmeasured; no public
dataset measures all five organs jointly in one system; and
better measurement does not revive withdrawn claims. The
registered gates, estimands, competitors, controls, and
falsification terms are in the preregistration named above.
Next mechanical steps: re-pull primary EOIR archive and
extract representation; merge VDSA input module; download
Brake series from an unblocked route. Then outcomes, once,
under the registration.
