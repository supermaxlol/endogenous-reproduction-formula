# EOIR post-remand linkage bridge — counts/dictionary only

Date: 2026-12-16 (frozen before the run). **Bridge protocol — no
model, no verdict.** Follow-up to
`REAL_MEASUREMENT_GATE1_DIRECTION_EXPLORATORY.md`: the
remand-vs-sustain direction coding was degenerate (respondent
corrected-within-3y: 2,339 remand-type vs 3 sustain), and that doc
recorded that any future confirmatory direction estimand needs
new frozen dictionary work *before* next-edition outcomes are
touched — e.g. post-remand relief linkage. This bridge is that
dictionary/feasibility work on the November 2026 archive.

Script: `eoir-data/scripts/eoir_postremand_bridge.py` SHA-256
`b2ab71cacdf1bd3f8f774cd719ce37b60c1bc6fd4d5c25013efc0dd7f7de5663`
(commit `91d7ff7`), importing frozen `gate1_successor_holdout.py`
(SHA-256 `94486a49…acd61a`) unchanged. Workflow
`eoir-postremand-bridge.yml` asserts the November pin
(`e584ba1f…97f6a`), records both hashes, gates on a synthetic
self-test (linked/unlinked synthetic cases, class counts,
same-judge/court — passed locally).

## Frozen bridge protocol

- Remand set: successor appeals (2020–22 completions) with
  within-3y decided, correction == 1, `strBIADecision` ∈ {REM, BCR}
  (Tier-A remand-type coding), per arm (respondent A / government I).
- Linkage: stream all RMV proceedings in the archive; keep rows
  whose `IDNCASE` matches a remand case; linked proceeding =
  earliest with `COMP_DATE` strictly after the BIA decision date.
- Reported (aggregates only): per-arm remand/case counts, linked
  counts (any / ≤1y / ≤3y), gap quartiles, subsequent DEC_CODE
  class counts (successor ADVERSE {X,E,Z,V} / FAVOURABLE {R,T,U} /
  other), subsequent DEC_CODE counter, same-judge/same-court
  counts; archive-wide RMV DEC_CODE dictionary counter and
  completion-date range.

## Use and limits

Sizing/linkability only: whether a remand→relief estimand has a
denominator, a follow-up window, and a non-degenerate outcome
class on this archive's structure. These counts are bridge
statistics (like the Tier-B counts bridge), not effect estimates;
no extremity model is fit and no respondent-specific claim of any
kind is licensed by this run. A confirmatory registration on a
future edition must freeze its coding/estimand without using
this bridge's subsequent-outcome shares as chosen targets.

Deliverable: bridge results appended below after the run
(run ID + evidence pointer `eoir-data/evidence/postremand_bridge_results.json`).
