# Gate 1 primary-archive reconciliation — evidence summary (no outcome)

Date: 2026-12-15/16. **No Family 1 outcome was computed. The gate is not
passed by this document.** Full evidence pack (method, member tables, parser
notes, criteria mapping, draft decision record):
`supermaxlol/eoir-data` repo, `GATE1_PRIMARY_RECONCILIATION.md` +
`evidence/gate1_reconciliation_primary.json`, run 49611635214.

## What was done

The October 2026 primary zip (`fileshare.eoir.justice.gov/EOIR Case Data.zip`,
listed on the FOIA Library page as the October 2026 edition) was obtained by
GitHub-hosted US runners (runs 49595217655/49596181817), hosted split in
`eoir-data` Release `eoir-October-2026-20261215`, reassembled, whole-archive
SHA-256 re-verified (`e43dd93f…b75ab3`, 4,640,147,601 bytes; top folder
`EOIR Case Data 2026-1101`, 103 members), and reconciled member-by-member
(tab-delimited permissive read):

- Count.txt vs records: appeals and representatives exact; proceedings +23
  (same parser artefact as the September read); charges +11; applications +9;
  A_TblCase −377,766 under Python-csv (quoted-field carryover on >128k fields;
  September polars read matched exactly — cases table is cross-check only).
- Bridge filter (proceedings completed 2015–2024, types RMV/AOC/WHO/CFR/RFR/CSR):
  **5,239,406 vs September 5,239,370 (+36, all RMV; all other types identical).**
- Appeals filed 2015–2025: **554,478 vs 554,332 (+146)**, of which with
  proceeding ID 522,141 vs 522,139 (+2).
- Headers confirm representation timing fields (`E_27_DATE`, `E_28_DATE`),
  charge/application join keys present under September-identical names.

## Status and decision required

Criteria 1–3 are evidenced with quantified deltas (route deviation to record:
non-browser US-egress download, host-accepted, rather than a live browser
session; edition drift +36/+146 is one monthly step on closed cohorts).
Criterion 4 (join/timing) is schema/presence-evidenced here and was proved
on the September archived original; ID-level field agreement vs the mirror
extract was not rechecked on this edition. Criterion 5 (holdout) not run;
`gate1_holdout.py` is not in either GitHub repo — it must be reconstructed
from the fixed specification in `REAL_MEASUREMENT_GATE1_EOIR.md` before any run.

The decision-maker must now explicitly record, outcome-blind: **(a)** accept
this primary download as satisfying Gate 1, **(b)** accept the September
archived-original reconciliation as satisfying Gate 1, or **decline both**
(Family 1 remains blocked, holdout preserved). Draft decision JSON is in the
evidence pack. No outcome may be computed before that record exists.
