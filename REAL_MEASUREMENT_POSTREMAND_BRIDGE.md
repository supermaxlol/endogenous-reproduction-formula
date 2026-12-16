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

## Bridge results (run 49687612046, 2026-12-16, success)

In-run script hashes match the frozen pins above. Archive
dictionary: 14,982,877 RMV proceeding rows, completion dates
1979-10-11–2026-12-01; DEC_CODE counter dominated by blank
(7,003,391 — undecided/pending rows in snapshot), X (5,040,147),
T (812,195), R (765,586), V (670,529), U (656,752).

| Arm | Remands (≤3y) | Cases | Linked any | Linked ≤1y | Linked ≤3y | Median gap |
|---|---:|---:|---:|---:|---:|---:|
| Respondent | 2,339 | 2,301 | 2,124 (90.8%) | 1,799 | 2,093 | 103 d |
| Government | 1,542 | 1,524 | 1,314 (85.2%) | 1,077 | 1,272 | 226 d |

Subsequent proceeding (earliest after BIA decision) DEC_CODE
classes, successor sets frozen before this bridge (ADVERSE
{X,E,Z,V} / FAVOURABLE {R,T,U} / other):

- **Respondent** (2,124 linked): adverse 903 (X 824, V 44, E 18,
  Z 17), favourable 634 (R 311, U 207, T 116), other 587
  (blank 525, G 46, O 9, J 7). Same judge 1,477 (69.5%), same
  court 2,003 (94.3%). Gap quartiles 42/103/230 days.
- **Government** (1,314 linked): favourable 906 (T 689, U 107,
  R 110), adverse 203 (X 183), other 205 (blank 196). Same judge
  660 (50.2%), same court 1,301 (99.0%). Gap quartiles
  120/226/320 days.

## Feasibility conclusion (bridge purpose)

Linkage via `IDNCASE` works at scale on this archive: ~85–91%
of within-3y remands have a subsequent proceeding, most within
1–3 years, predominantly same-court. A remand→relief estimand
is therefore *structurally* feasible, with two frozen-coding
obligations for any future registration: (i) the blank/other
subsequent class is large on the respondent arm (587/2,124,
mostly blank DEC_CODE = still pending at snapshot) and needs a
pre-declared censoring rule (e.g. decided-only primary with
≤3y window, mirroring successor A/C logic); (ii) outcome classes
above use the successor ADVERSE/FAVOURABLE sets frozen long
before this bridge — a confirmatory registration must keep
dictionary-based coding and must not tune classes/windows to
these bridge shares. Arm asymmetry in subsequent classes
(government-remand → mostly favourable-coded, respondent-remand
→ plurality adverse) is reported as bridge description only; it
is not an extremity effect, no model was fit, and no
respondent-specific claim is licensed. Confirmatory path remains
a fresh-edition multi-cohort registration with this linkage
coding frozen in advance.

Evidence: `eoir-data/evidence/postremand_bridge_results.json`
(+ both script hashes, archive hash, self-test) from run
49687612046, committed `3b95c5f`.
