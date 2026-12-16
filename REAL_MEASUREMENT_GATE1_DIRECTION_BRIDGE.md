# Gate 1 direction study — Tier-B bridge registration (counts only)

Date: 2026-12-15 (frozen before the bridge run). Design context:
`MECHANISM_EXPANSION.md` §1 (EOIR correction-direction tiers).
Script: `eoir-data/scripts/gate1_direction_bridge.py` SHA-256
`336677791256dea4ec6f3e7d8689e07fadafe5a756ecf7df46ff70b7be7d47a3`
(commit `dd8b667`); workflow `eoir-gate1-direction-bridge.yml`
asserts the November archive pin in-run (4,641,362,849 bytes,
SHA-256 `e584ba1f…97f6a`), records the script hash, and gates on a
synthetic self-test (2023-cohort boundaries: exactly-+3y corrected,
+3y+1d decided-after, undecided, post-2023-12-01 filing excluded
from Tier-B counts but counted unfiltered).

## Purpose and firewall

Power/feasibility bridge for the Tier-B direction study: counts
only — **no direction split is tabulated** (corrected-within-3y is
reported as a single total per arm; REM vs SUS/BCR subgroups are
never computed in this run), no extremity, no judge quantities, no
model fitted. Direction outcomes for the 2023 cohort have never
been computed in this programme; this bridge preserves that
firewall (occurrence counts in aggregate are the bridge output,
as in the successor bridge).

## Frozen bridge design

- Archive: November 2026 EOIR edition (top folder
  `EOIR Case Data 2026-1201`), pin asserted in-workflow.
- Cohort: RMV completions in calendar 2023 with adverse
  {X,E,Z,V} / favourable {R,T,U} decisions; appeals IJ Case Appeal
  filed 0–90 days after completion; respondent = FiledBy A on
  adverse, government = FiledBy I on favourable (successor
  machinery unchanged).
- Tier-B population: additionally filed ≤ 2023-12-01 (≥3y potential
  follow-up at the 2026-12-01 snapshot).
- Counts per arm (Tier-B population): filed; corrected within ≤3y
  of filing (decision date ≤ add_years(filed,3), code in
  {REM,SUS,BCR} — successor D1 coding, BCR not split out here);
  decided-not-corrected within 3y; decided after 3y; undecided at
  snapshot; not-decided-by-3y (= after3y + undecided); shares of
  filed. Unfiltered filed counts (all 2023-cohort appeals before
  the ≤2023-12-01 restriction) reported alongside.

## Decision rule after the bridge

If corrected-within-3y counts by arm support the Tier-B direction
registration (power check recorded in the bridge results doc), the
direction study will be separately registered (direction coding
frozen from the successor dictionary, hash-split primary,
government specificity arm, Holm logic as Gate 1) **before** any
direction outcome is computed. If counts are inadequate, Tier B
degrades to descriptive and the confirmatory path returns to the
next EOIR edition (2027+) as previously registered. Tier A
(2020–22 successor population, new hash) remains exploratory-only
regardless of bridge counts.

Deliverable: bridge results appended to this document after the run
(counts table + run ID + evidence pointer).

## Bridge results (run 49678410265, 2026-12-15, success)

Archive pin verified in-run (4,641,362,849 bytes, SHA-256
`e584ba1f…97f6a`); script hash `33667779…` recorded in-run;
synthetic self-test passed. 2023 cohort proceedings (adverse +
favourable): 570,886. Tier-B population counts (filed ≤2023-12-01,
0–90d appeal window, successor arm definitions):

| Arm | Filed (Tier-B) | Corrected ≤3y | Decided-not-corr ≤3y | Decided ≤3y | Decided after 3y | Undecided at snapshot | Not decided by 3y |
|---|---:|---:|---:|---:|---:|---:|---:|
| Respondent | 27,755 | **971** (3.5% of filed) | 10,650 | 11,621 (41.9%) | 893 | 15,241 | 16,134 |
| Government | 1,872 | **1,059** (56.6% of filed) | 223 | 1,282 (68.5%) | 72 | 518 | 590 |

(Unfiltered 2023-cohort filed: respondent 31,836; government 2,037.
No direction split was computed — firewall held.)

## Power assessment and decision (per frozen rule above)

Respondent corrected-within-3y n = 971 total (≈485 in a hash test
fold; direction split unknown by design). At Gate-1 effect scales
(log-loss improvements 0.0002–0.003), a standalone Tier-B respondent
direction test on the 2023 cohort alone is **underpowered**; the
government arm (1,059 corrected) is similarly sized. Per the
decision rule: **Tier B degrades to descriptive for confirmatory
purposes.** Confirmatory direction registration is deferred to a
multi-cohort design on the next EOIR edition (pooling 2023–2025
completion cohorts under the same C-window gives ~3× the corrected
counts), frozen before that edition's direction outcomes are
computed. Tier A (2020–22 successor population, new hash) remains
exploratory-only and is the recommended next step to size the
direction effect before committing to the multi-cohort registration
— labelled exploratory in any record, never upgraded post hoc.

Evidence: `eoir-data/evidence/direction_bridge_counts.json` (+
archive/script hashes, self-test) from run 49678410265.
