# Gate 1 successor registration v1.0 (FROZEN pre-outcome)

Date: 2026-12-16. Decision: decision-maker approved **C primary +
A sensitivity** (not B), D1–D5 as proposed in
`REAL_MEASUREMENT_GATE1_SUCCESSOR_PROPOSAL.md` v0.2, after the bridge
stage (`REAL_MEASUREMENT_GATE1_SUCCESSOR_BRIDGE.md`) triggered the D3
censoring flag. **No successor outcome had been computed when this
registration was committed.** The script hash below was recorded
before dispatch; the workflow re-records it in evidence before running.

## Frozen script and data

- Script: `supermaxlol/eoir-data` commit `af7a77d`,
  `scripts/gate1_successor_holdout.py` SHA-256
  `5d9773d9526511ce0118403539771cb3e074a4e3afc4bf85156e33858154add8`.
  Workflow `eoir-gate1-successor.yml` runs a synthetic `--self-test`
  first (failure ⇒ no outcome), then the real run once, 200 permutations.
- Data: November 2026 archive
  `EOIR Case Data 2026-1201.zip`, 4,641,362,849 bytes, SHA-256
  `e584ba1f…97f6a` (bridge-verified; re-verified in-run).
  US-runner host-accepted download (D4, deviation recorded).
- Bridge counts (pre-outcome): respondent decided-by-snapshot shares
  2020: 56.9%, 2021: 50.8%, 2022: 54.2% — the reason for option C.

## Amendment 1 (pre-outcome engineering fix, 2026-12-16)

Run 49658718398 failed at `--self-test` before the real run:
the synthetic appeals were all decided-by-snapshot, so the IPW
propensity target had one class in training and the (correct)
single-class guard returned `None`, tripping the self-test assert.
No outcome was computed. Fix is synthetic-data only (mixed
decided/undecided synthetic appeals); estimand, coding, and frozen
choices unchanged. New script: `eoir-data` commit `5dfbf15`,
SHA-256 `94486a49f198c0bf0035da6155def93bf0757296f816f9b479243c6ea8acd61a`,
superseding `af7a77d`/`5d9773d9…` above for the rerun. (Also noted:
sklearn 1.10 deprecates `C=` in favour of `alpha=1/C`; warnings only,
fallback constructor already in effect.)

## Frozen population and outcome

- RMV proceedings completed **2020-01-01–2022-12-31** (D3);
  adverse DEC_CODE ∈ {X,E,Z,V}, favourable ∈ {R,T,U}.
- Extremity, split (hash, seed 20261215; D5), representation,
  simpler-competitor and permutation machinery: identical to the
  Gate 1 reconstruction (`REAL_MEASUREMENT_GATE1_HOLDOUT_RECONSTRUCTION.md`),
  including C=1.0 L2 logistic via version-agnostic constructor.
- Appeals: IJ category, Case Appeal type, filed 0–90 days after
  completion; respondent arm FiledBy=A on adverse, government arm
  FiledBy=I on favourable; FiledBy=B excluded from primary (D2).
- **PRIMARY (C):** correction decided **within ≤3 calendar years of
  filing** (decision date ≤ filing date + 3 years; Feb 29 → Feb 28).
  Analysis subset = appeals decided within that window; correction =
  strBIADecision ∈ {REM, SUS, BCR} (D1; BCR counted/reported separately).
  Not-decided-by-3y appeals are a reported category by year/arm and
  are **never** coded as non-correction. All 2020–2022 filings have
  ≥3 years potential follow-up at the Nov/Dec 2026 snapshot.
- **SENSITIVITY A (no verdict drawn from it):**
  (A1) eventual decided-only (any decision time to snapshot), same
  machinery, Holm reported separately;
  (A2) IPW point estimate: propensity for decided-by-snapshot fit on
  training filed rows per arm (court, year, custody, presence,
  nationality, language, representation; C=1.0 L2 logistic), weights
  1/clip(p, 0.05, 0.99) for decided rows, weighted fits/log-loss;
  no permutation null for A2.
- Temporal sensitivity: primary-C holdout improvement reported
  separately by completion year (2020/2021/2022 subsets of the same
  hash-split holdout; descriptive only, D5).

## Support rule (primary C only, conjunctive, unchanged form)

Support requires ALL of: respondent Holm-adjusted one-sided p < 0.01
(Holm across C respondent + government primaries); respondent
improvement > 95th percentile of its 200-permutation null;
government improvement strictly smaller than respondent.
Any failed term ⇒ falsified in this successor domain.
No rescue by sensitivity A, subgroup, or alternative outcome definition.
Extremity is a labelled proxy (not capture); correction is correction
of process (not final relief). Aggregates only; no extracts redistributed.
