# Amendment 1: Data Source

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Written after the preregistration was hashed
(f4b99754259262097fcf78ef13bd956b18516dd4931a56457f7d4870131e1408)
and before any price/outcome data were obtained.

The registered source, Stooq, returned an HTML browser-verification
page instead of CSV data for the first symbol requested. No prices,
returns, or outcomes were seen. To avoid data-source shopping, this
amendment makes exactly one substitution and no other change:
same six tickers (SPY, QQQ, IWM, EFA, GLD, TLT), same sample
(2006-01-03 to 2024-12-31), same alignment, system, split, tests,
negative control, and falsification rules. Source becomes the
Yahoo Finance chart API (public, no credentials), daily interval,
adjusted close. If that source also fails to return usable data for
any ticker, the test is not run and the blocker is documented;
no further source will be tried in this run.
