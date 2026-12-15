# Empirical Results — Study 107 H5: AllHands 40–60k extension

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` H5 amendment (frozen;
script SHA-256 `eeac0cc2…6eeb` @ `eoir-data 05dbe1c`; data pins
2013 file `d9a4802f…2115b`, AllHands file `9646dea0…5182f`).
Run: 49664987226 (success; hash + synthetic self-test gates passed
in-run). Estimator reproduced from the authors’ Dryad R script
(generations ratio, zero-count rows dropped: 8 of 1,134 dropped).

## Primary result (growth ratios 40k → 50k/60k, 18 points)

Per-population power/exp/linear fits on 2013 ancestor-relative
fitness at generations ≤20,000 predict each population’s
\(W(t)/W(40{,}000)\); observed ratios are AllHands median fitness
vs the common 40,000-generation competitor, normalised at 40,000
(competitor constant cancels):

| Model | Ratio RMSE | Chained absolute RMSE (secondary) |
|---|---:|---:|
| **Power** | **0.0274** | **0.1796** |
| Exponential saturation | 0.0394 | 0.3065 |
| Linear | 0.1960 | 1.0692 |

**Primary criterion met** (power < exp). The exponential fits
saturate by ~40,000 generations (predicted ratios ≈1.000 at
50–60k for most populations), while observed fitness keeps rising
1–6% per 10,000 generations (ratios 1.01–1.06); power-law fits
predict ratios 1.02–1.13 and track the continued rise.

Sanity: Ara−5 at 40,000 vs its own Ara⁺-derived competitor clone
median relative fitness = 0.988 ≈ 1 (marker/competitor identity
check passed). Chaining constant \(W_{C40}\) = 2013 Ara−5 mean
fitness at 40,000 = 1.735 (quoted for the secondary absolute
comparison only; the primary ratio test does not use it).

Per-population detail is in the results JSON
(`eoir-data/evidence/ltee_allhands_results.json`); largest power
miss is Ara−4 (predicted ratio 1.129 at 60k vs observed 1.046),
largest exponential misses are the systematic zero-growth
predictions at 60k.

## Interpretation (bounded)

H1 (fit ≤20k → predict 20–50k) and H5 (fit ≤20k → predict
40→60k growth ratios, different assay/reference design) both
reject fixed-asymptote saturation in favour of continued
power-law-like gain. That is the calibration content: in a
constant environment with a frozen archive, mean fitness shows
no plateau at 60,000 generations, because the accessible state
space keeps expanding from the population’s own innovations.
It does not by itself validate the full formula architecture;
it is the quantitative shape prediction that architecture
+ fitted \(\Gamma/T\) makes, tested out-of-sample twice.
