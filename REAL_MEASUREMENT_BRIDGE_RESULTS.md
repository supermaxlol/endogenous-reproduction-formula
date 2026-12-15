# Bridge Validation Results: First Real-Data Measurement Round

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Status: bridge validation only. These are measurement checks
on pinned public data, computed by `bridge_validation.py`
from the hashed files listed in DATASETS_PINNED.md, with full
output in `bridge_results.json`. No outcome prediction is
tested here, and nothing below rescues the falsified
dwell-by-memory result or the withdrawn memory and reflexive
benefit claims.

## Track A: Keio selective impairment bridge passes its checks

Data: 3,789 genes by 162 successful experiment columns;
sucrose and D-mannitol columns excluded under the source's
2021 stock warning, leaving 158 columns. Fitness is the
normalised log2 ratio supplied by the source.

- **Replicate reliability.** 45 replicate pairs (same
  condition label, distinct experiments): Pearson correlation
  across genes, median 0.940, interquartile range
  0.926 to 0.951, 10th percentile 0.893. Replicate
  difference standard deviation, median 0.276 log2 units.
  The measurement is repeatable at well below the effect
  sizes of interest (a fitness of -1 is mildly deleterious,
  -2 to -3 very sick, on the source's own scale).
- **Negative control.** Time0 self-comparisons (n = 13):
  `cor12` mean -0.006, median 0.001, standard deviation
  0.022. Successful experiments (n = 162): `cor12` median
  0.316, interquartile range 0.236 to 0.352. The control
  sits at zero where the bridge says it must, and real
  conditions separate from it. This is specificity evidence,
  not an outcome result.
- **Selective impairment exists and is sized.** Per gene,
  minimum fitness across kept conditions minus median
  fitness: median -0.92 log2, interquartile range -1.95 to
  -0.53; 922 of 3,789 genes (24%) have selective impairment
  below -2 in at least one condition. Condition-specific
  impairment is therefore a measurable, non-degenerate
  quantity in this system, distinct from a gene's typical
  fitness. Total or median fitness is the registered
  simpler-model competitor for any prediction using it.
- **What this does not show.** It does not measure Skin
  influx, Spotlight allocation, Brake gain/delay, Watcher
  latency, or memory dwell. Those variables are absent from
  the tables. The bridge that passed is selective impairment
  measurement; the organ bridges still require the
  controlled protocol.

Power, stated with its limit: at gene count 3,789, the
minimum detectable correlation at two-sided alpha 0.01 and
80% power is r = 0.055, and the minimum detectable paired
mean shift using the median replicate difference standard
deviation is 0.015 log2 units. Genes are not independent
units for condition-level claims, so these are upper bounds
on power, not the design power. Condition and replicate are
the units there; with 45 replicate pairs the corresponding
correlation floor is about r = 0.47, which is why the
registered design adds conditions and replicates rather
than counting genes.

## Track B: SEC audit lag measurable; in-quarter correction flag fails

Data: SEC Financial Statement Data Sets, 2025Q2, `sub.txt`:
7,009 submissions, 6,081 distinct registrants (`cik`).

- **Filing lag is measurable in days.** `filed` minus
  `period`: median 42 days, interquartile range 37 to 58,
  90th percentile 118, mean 60.0, standard deviation 51.2
  (n = 7,004 with lag in [0, 730] days). By form, median lag
  is 38 days for 10-Q (n = 5,224), 100.5 days for 10-K
  (n = 624), and 118 days for 20-F (n = 538). Form must be
  conditioned on: lag partly encodes the reporting regime,
  not only audit delay. Any audit-lag prediction that pools
  forms without that control is confounded by construction.
- **The supplied correction flag fails as a bridge.**
  `prevrpt` equals 1 for exactly 1 of 7,009 submissions in
  the pinned quarter, and its rate by lag quartile is
  0, 0, 0.0006, 0. Within one quarter, the flag carries
  essentially no correction information, because amendments
  arrive in later quarters. Amended forms (`/` in `form`)
  are 4.5% of submissions in the quarter (10-K/A 80,
  10-Q/A 33, 20-F/A 29 among them), which shows corrections
  exist in the record system but must be linked back to the
  original submission by registrant and period across
  quarters. The registered correction-latency and gap-size
  quantities therefore require that linkage plus `num.txt`
  values. They are not estimated here, and no audit-lag
  outcome claim is made from lag alone.
- **Power.** At 6,081 registrants, the minimum detectable
  correlation at alpha 0.01 and 80% power is r = 0.044;
  counting filings instead of registrants would overstate
  power and is not done. A correction-rate contrast of
  5% versus 7% needs about 3,289 registrants per group at
  the same alpha and power, so one quarter is not enough
  for small correction-rate effects; the registered design
  pools quarters with registrant clustering.

## Bridges that could not be run, and why

- **Contestability.** UK PIP and tribunal sources are
  quarterly aggregates. Appeal and reversal shares and
  clearance times are measurable in aggregate, but the
  registered prediction needs unit decisions, a matched
  no-appeal-route class, and a capture contrast. None is in
  the public tables. Blocker: granularity, not effort.
- **Payment contingency.** SBA PPP forgiveness and USDA
  crop-insurance indemnity are state-contingent payments
  without a fixed-payment comparator at matched mean
  payment or a per-unit realised-output series. The
  registered interaction cannot be estimated from them.
  Blocker: missing contrast, not missing rows.
- **Nested reporting.** HMDA Snapshot 2023 file links
  rendered as "File not found" in text fetch and the
  nationwide file is stated at 5.8 GB; FFIEC Call Report
  bulk files require the bulk-download route (web service
  requires an account). No rows downloaded, no quantity
  claimed. Blocker: exact filtered request not yet recorded
  and hashed; that is the next mechanical step.
- **Skin, Spotlight, Brake, Watcher, Memory priming.** No
  public table found containing influx/leakage, allocation
  weights, feedback gain/delay, monitor latency, or priming
  dwell. Blocker: the quantities require the controlled
  protocol; public fitness data cannot substitute.

## Assignment of failures

The `prevrpt` failure is a bridge failure, assigned to
measurement: it does not refute any theorem, and theorem
truth does not rescue it. The Keio pass is likewise only a
measurement pass. Prediction claims begin only where a
bridge has passed in the same domain, under the
preregistration that accompanies this document.
