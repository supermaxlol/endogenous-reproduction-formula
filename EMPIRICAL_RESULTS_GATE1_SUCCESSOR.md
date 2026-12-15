# Empirical Results — Gate 1 successor holdout (C primary, one-shot)

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_GATE1_SUCCESSOR_REGISTRATION.md` (v1.0 frozen,
script SHA-256 `94486a49…acd61a` @ `eoir-data 5dfbf15`, Amendment 1
pre-outcome self-test fix). Bridge:
`REAL_MEASUREMENT_GATE1_SUCCESSOR_BRIDGE.md`. Run: 49659315007
(success; self-test passed in-run; November archive hash
`e584ba1f…97f6a` verified in-run). Decision approved by the
decision-maker 2026-12-16: **C primary, A sensitivity, D1–D5 as registered.**

## Verdict: FALSIFIED IN DOMAIN (primary C)

Contestability-as-registered again fails its conjunctive support
terms on independent data (2020–2022 completions, November archive).
No sensitivity result below rescues it, and none is used as a verdict.

## Cohorts

Proceedings cohort (RMV 2020–2022, adverse+favourable): 651,404
(train 325,277 / held-out 326,127 by hash; 917 training judges;
94 proceedings with empty IJ_CODE).

| Arm | Filed 0–90d | Decided by snapshot | Decided within 3y (primary C) |
|---|---:|---:|---:|
| Respondent | 73,562 | 40,017 (54.4%) | 25,228 |
| Government | 3,344 | 2,726 (81.5%) | 2,364 |

Respondent decided-within-3y share of filed: 2020: 6,600/26,136 (25%);
2021: 4,100/15,948 (26%); 2022: 14,528/31,478 (46%). Not-decided-by-3y
is reported by year/arm in the results JSON and was never coded as
non-correction.

## Primary C results (uniform ≤3y follow-up; correction = {REM,SUS,BCR})

| Arm | Improvement (log-loss) | SE | z | Raw p | Holm p | Permutation p95 (max) | Held-out n |
|---|---:|---:|---:|---:|---:|---:|---:|
| Respondent | **−0.000054** | 0.000069 | −0.78 | 0.781 | **0.781** | 0.000107 (0.000242) | 12,728 |
| Government | +0.005417 | 0.009915 | 0.55 | 0.292 | 0.585 | 0.000684 (0.003285) | 1,229 |

Support required Holm p < 0.01 AND improvement > permutation p95 AND
government improvement < respondent. Respondent is negative (fails
Holm and the null threshold) and government is larger — **falsified
in this successor domain** under the registered rule. By completion
year (respondent, held-out mean diff): 2020 +0.000042, 2021 −0.000047,
2022 −0.000099 — no trend.

## Sensitivity A (reported beside, no verdict drawn)

- Decided-only (eventual): respondent −0.000020 (SE 0.000051,
  Holm p = 0.943); government +0.000556 (SE 0.007738, Holm p = 0.943).
- IPW point estimates (propensity for decided-by-snapshot, clipped
  [0.05, 0.99]): respondent +0.000018 (SE 0.000035, p = 0.311);
  government +0.002417 (SE 0.008187, p = 0.384).
All sensitivities agree with the primary on the respondent arm
(≈0, null) and keep the government point estimate positive but
imprecise. BCR counts are in the results JSON per subset.

## Interpretation (bounded)

Across two independent populations (2015–2019 eventual correction,
Gate 1; 2020–2022 timely correction, successor), residualised judge
extremity does not predict respondent correction beyond
custody/presence/representation, while the government-arm point
estimate is again the larger one. The respondent-specific
contestability reading is therefore falsified twice over in EOIR
data. What remains supported is only the weaker system-level
observation from Gate 1: extremity marks BIA-contested cases in
both directions — a pattern in search of a mechanism, not a
registered effect. Any revised mechanism (e.g. extremity as
salience/prioritisation signal, direction-symmetric) requires its
own new registration on new data; it cannot be extracted from
these holdouts.

Files: `eoir-data/evidence/gate1_successor_results.json` (+ hashes);
registration and bridge docs in this repo as cited above.
