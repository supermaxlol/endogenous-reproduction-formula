# Preregistration: Real-Data Dwell x Memory Test (Public-Data Fallback)

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before outcome data are fetched or examined.
Implements the fallback in REAL_DATA_PREDICTION.md. Operator trading
logs were not available to this run, so the public-data fallback is used.

## Data (fixed in advance)
Daily prices from Stooq (public, no credentials), symbols:
spy.us, qqq.us, iwm.us, efa.us, gld.us, tlt.us.
Sample: 2006-01-03 to 2024-12-31 inclusive. Close prices as served.
Assets are aligned on common trading dates; a date is used only if
all six closes are present and positive. Log returns r(t) per asset.
If Stooq is unavailable or returns no usable data for any symbol,
the test is not run, the blocker is documented, and no substitute
data source is searched for after seeing that failure.

## System (only free component is the memory rule)
For each asset and day t, forecast is the exponentially weighted
mean of log returns up to and including t, halflife h days,
alpha = 1 - exp(-ln2/h), initialised at the first return.
Position for day t+1 is sign(forecast): +1, -1, or 0 if exactly 0.
Gross return is position * r(t+1). Transaction cost is 5 basis
points (0.0005) per unit change in position, charged on the day the
new position earns its return, including the first position from 0.
Daily portfolio return is the equal-weight mean across six assets,
net of costs. Gross returns are also recorded.

Variants, identical except halflife:
(a) fixed fast: h = 5.
(b) fixed slow: h = 60.
(c) adaptive: h depends on estimated regime dwell (below):
    run < 20 days: h = 3; 20 <= run < 60: h = 15; run >= 60: h = 90.

## Regime dwell estimate (causal)
Per asset, regime sign at t is sign of the trailing 60-trading-day
cumulative log return including t (requires 60 returns; earlier days
have no dwell estimate and are excluded from subset tests but still
warm up the EWMA). Run length is the number of consecutive days up
to t with the same regime sign. Portfolio dwell class at t is the
median run length across assets: long if median run >= 60,
short if median run < 20, middle otherwise (excluded from primary
subset tests, included in overall reporting).

## Split and baseline
Chronological split of usable return days: first 60% training,
final 40% holdout, evaluated once. Baseline is the better of
fixed-fast and fixed-slow by mean daily net portfolio return on
training, chosen before holdout outcomes are computed. No tuning
of any parameter on holdout. Parameters above are fixed by this
document, not selected from data.

## Primary family (Bonferroni alpha 0.05, two one-sided tests)
P1: In long-dwell holdout days, mean daily net return of adaptive
    minus baseline is > 0.
P2: In short-dwell holdout days, mean daily net return of slow
    minus fast is < 0 (slow memory harms when dwell is short).
Inference: paired daily differences; circular block bootstrap,
block length 20 days, 10000 resamples, seed 20261215; report mean
difference in basis points/day, 95% percentile CI, one-sided
bootstrap p-value, Bonferroni-adjusted p = min(1, 2p). A test is
confirmed only if adjusted p < 0.05 and the sign matches.
The dwell x memory interaction claim requires both P1 and P2.

## Negative control
Shuffled dwell: the per-asset run-length series over the holdout is
permuted in time (seed 20261216, same permutation for all assets)
and the adaptive variant is rerun on holdout using shuffled run
lengths to set halflife, evaluated on true long-dwell days. If the
shuffled adaptive advantage over baseline in long dwell is as large
as the true adaptive advantage, the advantage is an artefact and
the claim is withdrawn regardless of P1/P2.

## Reporting and falsification
Report: data rows/dates actually obtained, training baseline choice,
holdout overall and long/short/middle means for all variants net
and gross, turnover, primary tests with CIs, negative control.
Falsified as registered if: either primary test fails; adaptive
wins in short dwell as well as long (regime story wrong); shuffled
control retains the advantage; or adaptive wins gross but not net.
A pass shows one pre-registered interaction prediction beating a
simpler baseline on public data once. It does not show the formula
is true in general, five organs are necessary, markets think, or
anything about consciousness. Secondary audit-lag prediction is
not tested here (no audit data in public prices) and is not claimed.
