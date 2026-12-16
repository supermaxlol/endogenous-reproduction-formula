# Post-remand direction — EXPLORATORY analysis on November archive (labelled)

Date: 2026-12-17 (frozen before the run). **Exploratory protocol —
non-confirmatory by design.** Purpose: size the judge-extremity →
relief-on-remand gradient on existing November-archive data to
inform the confirmatory registration on the next EOIR edition
(`REAL_MEASUREMENT_POSTREMAND_CONFIRMATORY_DRAFT.md`, T11).

**Contamination disclosure:** arm-level subsequent-outcome shares
on this archive were already computed in the counts bridge
(respondent linked ≤3y: favourable 634 / adverse 903 / other 587;
government 906 / 203 / 205) and the blank/other censoring concern
was shaped by seeing them. Coding nonetheless uses successor
ADVERSE/FAVOURABLE dictionary sets frozen long before the bridge.
Therefore **no confirmatory verdict, Holm rule or support claim
is computed or permitted from this run**, regardless of estimates.
The confirmatory path remains the next edition with untouched
direction outcomes.

Script: `eoir-data/scripts/postremand_exploratory.py` SHA-256
`296bb39e07df3d30b6fd5fb03b681b588bd303594e1dbfe5f2faebf874400188`
(commit `87fd99d`), importing frozen successor
(`94486a49…acd61a`) and bridge (`b2ab71ca…7de5663`) modules.
Workflow `eoir-postremand-exploratory.yml` asserts the November
pin, records hashes, gates on a synthetic self-test (planted
extremity→relief signal; passed locally, +0.160 recovered).

Frozen exploratory protocol: within-3y remands {REM,BCR} linked
≤3y to a subsequent proceeding with DEC_CODE in successor sets;
outcome favourable=1 vs adverse=0; blank/other/unlinked/>3y
excluded with counts reported; NEW hash split
`md5('20261217:<pid>') % 2`; simple vs simple+extremity
(successor make_logreg); descriptive log-loss improvement with
judge-clustered SE, AUCs, base rates, by-year; no verdict.

Deliverable: exploratory results section appended after the run
(run ID + evidence in `eoir-data/evidence/`).
