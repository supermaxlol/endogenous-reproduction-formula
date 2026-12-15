# Empirical Results — Study 106 completions (Mori classes + Granados replicates)

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_COMPLETIONS_REGISTRATION.md` (frozen pre-run).
Run: `eoir-data` 49650154729 (success; script hashes, source hashes and
synthetic self-tests recorded in evidence before analysis steps).
These are descriptive completions of the Study-106 bridges, not new
primary claims; bridge labels from Studies 103/106 are unchanged.

## Mori named classes (EV2/EV3 labels applied to EV8/EV9)

Sources verified in-run: EV8 SHA-256 `15795fc3…b854`, EV9
`50efbf4a…d244e74` (identical to Study-103 programme pins);
column sums = 1.000 in all 66 samples.

**EV9 (36 samples, classes = EV3 Group):** mean within-class pairwise
L1 = 0.206 (median 0.177) vs median between-class L1 = 0.418.
Label-permutation null (2,000 shuffles, seed 20261215): **p = 0.0**
(no permutation matched the observed within-class mean).
Per-group median within-class L1: EQ353 calibration samples
(same-condition replicates) 0.114 — smallest, as expected;
C-limitation (n=15) 0.190; R-limitation (n=7) 0.209;
A-limitation (n=7) 0.269 (titration series, heterogeneous by design).
Named condition classes are therefore strongly structured in
allocation space within EV9, beyond the Study-106 holdout/shuffle
result — with the standing caveat that EV8/EV9 are separate files
(batches) and no cross-file comparison is made.

**EV8 (30 samples, classes = EV2 Description):** replicated classes
are few. The four within-class pairs are all among the closest
distances in the file (percentiles among all 435 pairs):
High osmolarity Lib-02/03 L1=0.272 (8.7th pct), Lib-02/04 0.297
(10.6th), Lib-03/04 0.172 (1.1th); Colony growth Lib-10/16 0.199
(1.8th). Median all-pairs L1 = 0.500. Known frozen-rule limitation:
the Lib-19/Lib-22 LB-stationary repeat pair is **not** in this list
because EV2 Descriptions differ by string
(`LB stationary` vs `LB stationary (repeat of Lib-19)`) under the
exact-string class rule frozen in the script; its distance was not
computed in this run and is not added post hoc.

## Granados replicates (publisher nucLocNorm, hog1/nacl)

Sources verified in-run: expts SHA-256 `5d9f9fa1…adcd5`
(Study-106 pin); replicates MD5 `f6f94871…9696f` as downloaded.

| | rep1 (211 cells) | rep2 (206 cells) |
|---|---:|---:|
| Median peak nucLocNorm, indices [origin, +24] | 14.68 | 15.08 |
| Peak IQR | [12.25, 17.32] | [11.37, 18.43] |
| Fraction peak > 1 | 0.991 | 1.000 |
| Median pre-origin nucLocNorm | −0.0001 | −0.073 |

The two biological replicates agree closely on the publisher scale
(median peaks within 3%), with baseline ≈ 0 before the switch in both.
Reproduction check on the expts file (210 cells, Study-106 derived
definition): median derived peak = **1.6122** (published 1.612) —
the programme’s derived quantity replicates exactly from the
deposited file. Publisher nucLocNorm and the derived ratio are
different scales (medians ~15 vs 1.61) and are not numerically
intercompared; the replicate agreement is within the publisher scale.
Limits (unchanged from Study 106): n = 2 replicates (descriptive
consistency, no replicate-level significance claim), no cell-level
matching between reps and expts files (counts 211+206 vs 210, no IDs
deposited), and the rich-to-rich control remains the single figS7
experiment from Study 106 — no replicates counterpart for the control
exists in ds/2214.

## Files

- Scripts: `eoir-data/scripts/mori_spotlight_classes.py`
  (`dfd6d9ce…`), `granados_replicates.py` (`3a57a9ae…`) @ `26334fd`.
- Results JSONs: `eoir-data/evidence/mori_classes_results.json`,
  `granados_replicates_results.json` (+ hash/self-test evidence).
- Registration: this repo `REAL_MEASUREMENT_COMPLETIONS_REGISTRATION.md`.
