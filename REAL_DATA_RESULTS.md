# Real-Data Results: Dwell x Memory Test (Public-Data Fallback)

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Real market data, one holdout evaluation. The registered prediction
failed. This file reports that failure in the same place a success
would have been reported, as registered in advance.

## Design as run
Implements the public-data fallback in REAL_DATA_PREDICTION.md;
operator trading logs were not available to this run.
Preregistration frozen and SHA-256 hashed before outcome data were
fetched (`f4b99754...`; files in `replication/fund-price-test/`). The registered source (Stooq) returned a
browser-verification page and no prices; Amendment 1, hashed before
any price data were obtained (`25579722...`), substituted exactly
one source and nothing else: Yahoo Finance chart API, public, no
credentials, daily adjusted close, same six tickers
(SPY, QQQ, IWM, EFA, GLD, TLT), same sample and rules.

Data obtained: 4,781 common trading dates, 2006-01-03 to
2024-12-31, all six tickers present on every date; 4,780 log-return
days. Chronological split: training 2,867 days to 2017-05-25,
holdout 1,912 days, 2017-05-26 to 2024-12-31, evaluated once.

System: per asset, position for next day is the sign of an
exponentially weighted mean of past log returns; equal-weight
portfolio; 5 basis points cost per unit position change. Only the
memory halflife differs: fixed fast 5 days, fixed slow 60 days,
adaptive 3/15/90 days by estimated regime dwell (run length of the
sign of trailing 60-day cumulative return, median across assets;
long dwell = median run at least 60, short = under 20).
Baseline chosen on training only: slow (training mean net
+1.22 bp/day vs fast -3.83 bp/day).

## Holdout results (mean net bp/day)
Overall (1,912 days): fast -0.88, slow +1.29, adaptive -1.32.
Long dwell (358 days): fast -1.24, slow -1.19, adaptive -1.91.
Short dwell (559 days): fast -2.50, slow +2.55, adaptive -3.29.
Middle (995 days): fast +0.16, slow +1.48, adaptive -0.00.
Daily standard deviations are about 70-97 bp, so these means are
noisy; confidence intervals below are the relevant measure.

## Primary tests (Bonferroni, family alpha 0.05)
P1, adaptive beats baseline in long dwell: difference
-0.72 bp/day, 95% CI [-3.37, +1.73], adjusted p = 1.0.
NOT confirmed; point estimate is in the wrong direction, and
adaptive also lost gross of costs (-0.45 bp/day), so costs are
not the explanation.
P2, slow underperforms fast in short dwell: slow minus fast
+5.06 bp/day, 95% CI [-1.03, +11.27], adjusted p = 1.0.
NOT confirmed; point estimate is opposite to the prediction.
Slow memory did not harm in short dwell in this test; it was the
best variant in every dwell class.

Negative control: with dwell run lengths shuffled in time, the
adaptive variant's long-dwell advantage over baseline was
+0.91 bp/day, larger than the true-dwell advantage of
-0.72 bp/day. The registered artefact criterion is therefore also
triggered: whatever the adaptive rule was doing, true dwell
information was not carrying it.

## Verdict
Falsified as registered. The dwell x memory interaction predicted
from Studies 5-7 did not appear on this public-data holdout; both
primary tests failed with point estimates opposite to prediction.
Under the registered falsification terms, the memory claim is
withdrawn to simulation-only for this domain: regime-dependent
memory, as operationalised here, does not beat fixed slow memory
on these assets and years, and slow memory does not harm in
short dwell.

Limits, stated plainly: one strategy family (sign of EWMA trend),
six correlated ETFs, one holdout period, wide intervals, and a
dwell estimator (trend-sign run length) that may not measure the
regime dwell the theory means. A different operationalisation
could behave differently, but testing one now would be tuning
after seeing the holdout; any new version needs a new
preregistration and untouched data. The secondary audit-lag
prediction was not tested (no audit data in public prices) and
is not claimed. Nothing here bears on five organs, market
cognition, or consciousness.
