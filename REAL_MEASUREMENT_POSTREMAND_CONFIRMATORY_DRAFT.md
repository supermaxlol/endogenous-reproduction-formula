# DRAFT registration — EOIR post-remand confirmatory (T11)

**Status: DRAFT. Do not hash/run until the trigger fires.**
Trigger: next EOIR edition released (expected `2027-0101`
naming), downloadable, SHA-256 pin verifiable in-workflow.
This draft freezes the *coding logic* now; the edition pin,
script hash and seed are frozen in an amendment at trigger,
before any direction outcome on that edition is computed.

Contamination disclosure: bridge counts on the November 2026
archive were seen for sizing only
(`REAL_MEASUREMENT_POSTREMAND_BRIDGE.md`: respondent linked
≤3y 2,093; government 1,272). Coding below uses successor
dictionary sets frozen long before that bridge; thresholds
are not tuned to bridge shares. Confirmatory population =
next-edition cohorts whose direction outcomes do not yet exist.

## Estimand (frozen logic)

- **Population:** BIA remands (strBIADecision ∈ {REM, BCR})
  decided within 3y of filing (successor loader, unchanged),
  in next-edition completion cohorts (freeze cohort years at
  trigger amendment; default: the three most recent complete
  cohorts in the edition).
- **Linkage:** earliest subsequent RMV proceeding by IDNCASE
  with COMP_DATE strictly after BIA decision date, within 3y.
- **Outcome:** subsequent DEC_CODE class — favourable
  {R,T,U} vs adverse {X,E,Z,V} (successor sets); blank/other
  = censored (primary decided-only); sensitivity: ≤1y window.
- **Arms:** respondent (filed-by A on adverse IJ outcome)
  primary; government (filed-by I on favourable) specificity.
- **Feature:** successor judge-extremity reconstructed
  verbatim (stage-1 residualisation, shrunk judge means, LOO).
- **Split:** new proceeding hash (seed string fixed at trigger
  amendment, pattern `md5('POSTREMAND1:<pid>') % 2`), 50/50.
- **Models/metric:** successor make_logreg; simple vs
  simple+extremity test log-loss improvement, judge-clustered
  SE, by-year descriptives.
- **Verdict rule (freeze at amendment):** support requires
  respondent improvement CI excluding 0 in the predicted
  direction with government arm not larger — exact thresholds
  to be set from Gate-1-scale reasoning at freezing, before
  outcomes. No post-hoc windows/classes after seeing shares.

## Power sketch (from bridge, for sizing only)

Decided ≤3y denominators ≈ respondent 1,537 (634 fav / 903
adv on Nov archive), government 1,109 (906 / 203). Next-edition
multi-cohort pooling should exceed these; final power statement
at freeze amendment using Gate-1 effect scales, not bridge shares.

## Deliverables at trigger

Registration amendment (pin + hashes + seed + thresholds) →
script (successor loader/extremity imported unchanged) →
synthetic self-test gate → one-shot run → results doc +
evidence in `replication/` update. Registered Report Stage-1
submission to be attempted before the run if a venue agrees.
