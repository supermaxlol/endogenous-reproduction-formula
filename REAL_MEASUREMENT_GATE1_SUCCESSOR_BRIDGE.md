# Gate 1 successor bridge — November archive counts (no outcome)

Date: 2026-12-16. Run: `eoir-data` 49655810098 (success).
Script: `scripts/gate1_successor_bridge.py` SHA-256
`c9ba4214…30fc6` @ `f5d523a`. Proposal:
`REAL_MEASUREMENT_GATE1_SUCCESSOR_PROPOSAL.md` v0.2.
**No correction outcome, extremity, or judge quantity computed.**

## Archive identity

- File: `EOIR Case Data 2026-1201.zip` (November 2026 edition, FOIA page),
  downloaded by US runner from fileshare.eoir.justice.gov.
- Size 4,641,362,849 bytes; SHA-256
  `e584ba1f1c4338c7d957256132ca94b04e41ef1196fb652b5b003c7011697f6a`.
- 103 members; top folder `EOIR Case Data 2026-1201`.
  Count.txt (inside archive): B_TblProceeding 17,056,798 rows copied;
  tblAppeal 1,620,470; tbl_RepsAssigned and others as in evidence JSON.

## Proceedings population (RMV completions)

| Year | RMV total | Adverse {X,E,Z,V} | Favourable {R,T,U} |
|---|---:|---:|---:|
| 2020 | 233,309 | 112,773 | 36,353 |
| 2021 | 277,841 | 47,363 | 85,956 |
| 2022 | 647,002 | 154,310 | 214,649 |
| 2023 | 907,253 | 261,772 | 309,114 |
| 2024 | 1,223,048 | 354,798 | 383,129 |

Adverse+favourable cohort 2020–2024: 1,960,217 proceedings.
Completions surge after 2021 (2024 is 5.2× 2020).

## Appeals cohort filed 0–90 days, decided share by completion year

Decided = datBIADecision present AND strBIADecision present
(as registered in Gate 1). Counts only; no correction rates.

| Arm | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---:|---:|---:|---:|---:|
| Respondent filed | 26,136 | 15,948 | 31,478 | 31,836 | 37,269 |
| Respondent decided share | **56.9%** | **50.8%** | **54.2%** | 45.2% | 32.2% |
| Government filed | 1,531 | 935 | 878 | 2,037 | 2,517 |
| Government decided share | 90.5% | 75.7% | 72.1% | 73.1% | 54.4% |

Proposed primary cohort 2020–2022 (D3): respondent filed 73,562,
decided 40,017 (54.4%); government filed 3,344, decided 2,726 (81.5%).

## D3 censoring trigger — successor cannot freeze as drafted

The proposal’s D3 check (“any year <80% decided is flagged and
excluded by pre-outcome amendment”) triggers for **every** respondent
year 2020–2024 (max 56.9%) and for government years after 2020.
Contrast Gate 1 (September archive, 2015–2019 completions):
respondent undecided share was 0.0% for 2015–2017, 0.11% for 2018,
11.5% for 2019. By the November 2026 snapshot, even 2020 completions
(appeals filed ~2020–21, 5–6 years of follow-up) are only 56.9%
decided on the respondent side.

Substantively: the BIA correction channel’s throughput did not keep
pace with the post-2020 completion surge. Decided-only analysis in
this window therefore conditions on a selected ~half of respondent
appeals (and the selection is plausibly non-random — summary/fast
decisions first). Options for the freeze decision (decision-maker):

- **A. Proceed decided-only 2020–2022** with pre-declared censoring
  sensitivities (decided-share by year/court reported; inverse-
  probability-of-decision weighting by pre-appeal covariates frozen
  in the script; undecided never coded as non-correction).
- **B. Wait for a later snapshot** (e.g. a 2027 edition) when
  2020–2022 decided shares have matured; cost is time and another
  edition shift to reconcile.
- **C. Uniform follow-up outcome definition:** correction decided
  within a fixed window (e.g. ≤3 years from filing) among appeals
  with ≥3 years potential follow-up at snapshot, undecided-after-
  window treated as a separate reported category (not as failure).

No outcome script will be written or run until one option (or another
recorded choice) is approved in the registration. D1 (BCR), D2 (Both),
D4 (route, already evidenced by this bridge download) and D5 (split)
remain as proposed in v0.2 pending that approval.
