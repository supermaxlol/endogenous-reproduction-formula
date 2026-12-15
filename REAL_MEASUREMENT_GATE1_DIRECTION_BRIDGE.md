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
