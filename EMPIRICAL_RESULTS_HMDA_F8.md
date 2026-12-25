# Empirical Results — F8 HMDA durability replication of Study 104

**Added 25 December 2026.** The error ranges below redraw single
applications. When whole lenders and counties are redrawn instead, only
the shuffled-label term still passes, and the drop from Study 104 cannot
be told apart from chance.
See `replication/mortgage-grouped-check/RESULTS.md`. The registered
outcome is not relabelled.

Author: Shehzad Ahmed, Dhaka, 16 December 2026. Registered before
analysis: `PREREGISTRATION_HMDA_F8.md` (formula repo, commit
`cd761d3`). Script `eoir-data/scripts/hmda104_replication.py`
SHA-256 `eaa89647aabaed8d752256b0984a22b1ca9e35f5a55bedd67262526ccd10e6dc`;
one-shot run 49683532309 (success; in-run data/script hashes match
the frozen pins: 2024 `044fdcd9…`, 2025 `358a49f4…`). Evidence:
`eoir-data/evidence/hmda_f8_results.json` (commit `203b7de`).

## Verdict: PARTIAL — strong form NOT supported

Strong support required all five Holm passes **and** floors
(crossover ≥ 0.02, global advantage ≥ 0.01). Observed on NH/ID
(train 2024, n=99,982 → test 2025, n=114,712; both primary strata
informative: global 3,894 denials, local 6,728):

| Contrast (one-sided) | Estimate | Holm p | Floor | Term |
|---|---:|---:|---:|---|
| Crossover (global − local AUC diffs) | +0.0129 [0.0055, 0.0203] | 0.0013 ✓ | ≥0.02 ✗ | size fail |
| Global AUC nested−flat | +0.0082 [0.0011, 0.0154] | 0.0246 ✗ | ≥0.01 ✗ | both fail |
| Local AUC flat−nested | +0.0047 [0.0020, 0.0074] | 0.0013 ✓ | — | pass |
| Global calibration log-loss flat−nested | +0.0012 [−0.0014, 0.0040] | 0.189 ✗ | — | fail (≈0) |
| True vs shuffled grouping (5,000 perms) | AUC 0.686 vs shuffled median 0.650 | 0.0010 ✓ | — | pass |

None of the registered withdrawal triggers fired (crossover > 0
and Holm-passing; shuffled grouping Holm-passing at the 1/5001
floor, repairing F8's original arithmetic defect), so the claim
is recorded as **partial**, not withdrawn: the crossover *pattern*
replicates in direction on fresh states/years, at roughly a
quarter of Study 104's size (crossover +0.0129 vs +0.0528), with
the global advantage below its floor and the calibration term
absent (CI centred on zero). Study 104's strong-form claim
(all five terms at size) does **not** survive on this substrate.

Strata/descriptive: global AUC flat 0.678 → nested 0.686; local
flat 0.772 → nested 0.767 (flat better, as registered); overall
AUC nested−flat +0.0010 (negligible overall — the geometry is
stratum-specific, as in 104).

## Root-cause reading (with reconstruction caveat)

F8 was a declared *reconstruction* replication: Study 104's code
is absent from both repositories, so strata-score formulas and
the flat model's detail indicators were re-specified in the
registration from 104's prose. Attenuation therefore cannot be
cleanly decomposed into substrate heterogeneity (NH/ID 2024→25
vs ME/MT 2023→24) versus reconstruction differences. What can be
said without that decomposition: (i) true county/LEI grouping
carries real signal beyond shuffled labels by a wide margin —
the nested reporting layer is not label noise; (ii) its
stratum-specific AUC/log-loss advantages here are small
(≤0.008 AUC, ~0.001 log-loss) and the calibration advantage that
completed Study 104's five-term pass is zero within precision.
Any future claim at 104's sizes would need a fresh substrate
*and* the original 104 pipeline recovered or a new registration
accepting this reconstruction as the operative definition — not
a re-run of either dataset at smaller floors.

Scope unchanged: reporting geometry for mortgage-denial
prediction in two small states. No organ/architecture claim.
