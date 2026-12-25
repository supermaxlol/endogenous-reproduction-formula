# Master plan — addressing everything (plain language, 2026-12-16)

This is the single plan for closing every gap found across the
programme's reviews: the four missing pieces (no prospective
win; two unjoined Lean empires; three gates without data;
provenance loose ends), the literature/Q1 review, the external
repository assessments, and the on-disk audits. Tasks are
T11–T18 in `TASKS.md`. Companion docs: `ADDRESS_ALL_PLAN.md`
(first cut, same day), `PRIOR_ART_GAPS.md`,
`FALSIFICATION_AND_LITREVIEW_MAP.md`, `ON_DISK_INVENTORY.md`,
Desktop hub `~/Desktop/Full Formula Research/INDEX.md`.

## Rules that apply to every task

1. **Freeze before outcomes.** Registration + script hash
   committed before any outcome data is touched. No rescue
   reruns on seen outcomes. Engineering fixes only pre-results,
   with a dated amendment + new hash.
2. **No secrets in any repo or doc.** Keys stay in their files;
   scripts read them internally. (See T17 — one repo needs
   key revocation/history cleaning by the owner.)
3. **Single-owner Lean rule.** Do not edit `closure-1060`
   while its owner lane is active. OWRV folder work is ours.
4. **Transcripts are intuition only.** Verify at primary
   sources before anything enters a registration.
5. **Report negatives.** Failed predictions stay failed;
   estimates are published either way.

## A. One decisive prospective test (T11) — the missing win

**What:** EOIR post-remand confirmatory study on the *next*
EOIR edition (expected 2027-01-01 naming; archive server was
returning 520s on 2026-12-16).
**Frozen coding (draft now, hash at trigger):** population =
within-3y BIA remands (REM/BCR) linked by case ID to a later
proceeding ≤3y after the BIA decision; primary outcome =
decided-only favourable-vs-adverse subsequent DEC_CODE
(successor ADVERSE/FAVOURABLE sets, frozen long before);
blank/other codes censored with a pre-declared sensitivity;
respondent arm primary, government arm specificity control;
feature = successor judge-extremity (verbatim reconstruction);
new hash split. Bridge sizing (Nov archive): respondent
linked ≤3y n=2,093 (favourable 634 / adverse 903 / other 587),
government n=1,272 — thresholds set from Gate-1-scale
reasoning, never tuned to these shares.
**Trigger:** edition released + downloadable + pin verified.
**Done when:** registration+script hashed pre-outcome, one-shot
run reported win or lose, evidence committed. This is also
the only legitimate Registered Report (Stage 1 before touching
the new edition's direction outcomes).

## B. The three gates need new data (T13)

- **Skin (first — cheapest, lab protocol).** Design to the
  frozen checklist: tolC-deficient vs WT paired accumulation,
  ≥3 biological replicates, membrane-integrity control,
  cell-size covariate, raw traces. Dev et al. (2026) show the
  field moving this way but meet none of the checklist items
  (different concentrations by design, no integrity/size
  arms). Deliverable now: costed protocol + partner search;
  collection only after owner go-ahead.
- **Brake (design only).** Needs gain+delay+adaptation with a
  *measured* downstream recovery outcome across ≥2 mismatch
  strata + rich-to-rich and non-cognate controls. Moore et al.
  (2024) Dryad deposit exists but is login-walled and its
  fitness benefit is modelled, not measured. No collection
  without a microfluidics lab partner.
- **Watcher (feasibility only).** Full re-tracking of the
  179 GB Jaramillo-Riveri timelapse is a compute project.
  Scope now: one-experiment subset lineage-recovery bridge
  (≥90% traceable birth→outcome) as the go/no-go test. W-R
  already used author tracks, labelled Tier-R; do not
  re-register on author tracks.

## C. Join the mathematics (T12) — in dependency order

1. **OWRV freeze (user steps 1–2, in progress).** Baseline
   **tagged and pushed 2026-12-16**: `baseline-2039` →
   `adacdd4` (2,039 statements, CI green) on
   OpenWorldRecursiveViabilityLib. Local expansion **landed
   2026-12-16**: commit `60820eb` (403 files; build green
   9,312 jobs; audit 3,465 entries parsed, 0 `sorryAx`,
   axiom universe = standard three; paper compiles +
   cross-refs verified) tagged `expansion-3473`, pushed;
   its CI failed only on stale AXIOM_AUDIT.txt (baseline
   2,039 entries vs expanded Audit.lean); owner follow-ups
   same day fixed it — heads through `4db132f` CI-green.
   Yeast bulk
   data excluded via `.gitignore`.
   **No new theorem-count expansion until that freeze lands.**
   Central-theorem map adopted 2026-12-16:
   `cybernetics/CENTRAL_THEOREMS.md` (canonical survival
   theorem, 8 core modules, boundaries, TEER connection:
   OWRV = agent viability kernel, TEER = reproductive
   viability for economies, Shehzad Equation = shared skeleton). Data caution: `analysis/real_yeast_pairs/data/`
   is 1.5 GB of public SGA text files (12 files total in that
   folder) — commit code/docs/prereg only, exclude or LFS the
   data; do not push 1.5 GB to git history by accident.
2. **Central theorems (step 3).** `CORE_MAP.md`'s 8 core
   modules are the canonical list; publish the dependency map.
3. **Foundational paper (step 4).** `paper/owrv_infinite_survival.tex`
   exists locally (untracked) — cross-references verified
   2026-12-16 (111/117 identifiers present in Lean sources,
   all 11 module files exist; misses are `sorryAx` mentions).
   Push it with the freeze commit; compile-check LaTeX.
4. **Independent review + generality (step 5).** External
   mathematical review of assumptions/novelty; then the
   README's open list (nonlinear convex upkeep with decay,
   general Tikhonov–Fenichel, MIMO internal model, continuous
   states, unbounded novelty).
5. **The join (M1–M5 from the external review).** M1 partially
   done 2026-12-16: `Formula.lean` extended with `CorrSystem` +
   M2 steps 1–3 (rights-bundle predicates; supplier participation
   derived from payment≥cost; derived divergence theorem —
   compiles, axiom-clean); steps 4–5 same day (ESC composition
   produce→recognise→settle→ruleUpdate, claims lemma,
   esc_recognised_kernel witness via kernel_greatest,
   corr boundary + witness — all compile, 0 sorryAx) +
   robust predecessor + embedding theorem (deterministic kernel
   = correspondence kernel of singleton embedding; compiles
   core-only, new declarations axiom-free). Correspondence
   \(\Gamma:S\rightrightarrows A\) + robust predecessor in
   `Formula.lean` importing OWRV; one endogenous economy
   (derived \(\Omega\) in Schlager–Ostrom bundle terms, \(R'\),
   joint decisions); kernel nonempty via a *non-trivial*
   reproducing trajectory + boundary; OWRV machinery
   instantiated inside the economic model; discriminating
   preregistered prediction = T11. Plus the theory lane's
   candidate: Nayebi (average-case regret) ↔ OWRV (pathwise
   survival) bridge theorem.
6. **Consciousness:** flagged hypothesis only, until an
   operational measure exists. No empirical claims.

## D. Provenance, security, preservation (T14, T17, T18)

- **T17a (owner action, urgent):** LLMSimulate git history
  contains provider API keys (its own P1, unresolved). Revoke
  both keys at provider consoles, then `git filter-repo`
  before sharing/pushing that repo. Do not paste keys anywhere.
- **T17b (done):** consciousness corpus copied off the fragile
  backup volume to `Full Formula Research/sources/consciousness/`
  (775 files) while mounted 2026-12-16. Volume drops
  intermittently — re-copy/re-verify whenever it remounts;
  treat the Desktop hub copy as the preservation copy.
- **T14 (done):** public replication package
  (`replication/`: 37 scripts + 107 evidence files + workflows,
  secret-scan clean) closes the “zero public code” finding.
  Permanent DOI published 2026-12-24: `10.5281/zenodo.25603800`.
  Version 1.1.0 published 2026-12-25: `10.5281/zenodo.25619455`.
- **T14 (done 2026-12-24):** original code and raw output for
  Studies 1 to 106 recovered and added in
  `replication/studies-001-106/`. RC-001 is a different study
  and stays packaged separately. F8 was written before the
  original Study 104 code was recovered, so it is still
  described as a reconstruction.
- **T18:** OWRV count reconciliation (2,039 committed vs
  3,473 working copy) resolved by the C1 freeze; Lean
  `STAGE_COMPILE_STATUS.md` recount owner-side when
  `closure-1060` idles (README totals already fixed);
  Desktop hub INDEX kept current (every new doc added there
  + formula repo).

## E. Publication — three papers, no mega-paper (T15, T16)

Completed work cannot become a Registered Report retroactively,
and the unified synthesis faces >90% desk-reject at
Nature/Science/PNAS/Econometrica. Split:

- **Paper A — memory timescale** (Studies 108+112, Julou dwell,
  T3 kink): *PLOS Computational Biology* or *eLife*. Assets
  exist; position vs Lambert–Kussell/George/Moens (Moens is
  RL/neuro, corrected). Draftable now (T15).
- **Paper B — specificity-falsification synthesis** (EOIR×2,
  HMDA, SEC/audit-lag, payment, source-switch×2): *PLOS
  Biology* Meta-Research Articles / eLife Reviewed Preprint.
  No longer waits for T11 (changed 23 December 2026). First full
  draft written 24 December 2026, not yet published (T16).
- **Paper C — theory** (OWRV freeze + foundational paper +
  join M1–M5): later, separate; consciousness flagged open.
- LTEE is cited as replication (Wiser 2015 anticipated the
  held-out power-law test), never as discovery.

## Sequencing

| When | Work |
|---|---|
| Now | C1 build/audit → commit/tag freeze; T11 coding draft; Skin protocol design; T14 harness recovery search; Paper A draft; T17a owner key revocation |
| On EOIR next edition | **On hold (23 December 2026):** T11 hash + one-shot run. Paper B no longer waits for it |
| On lab partner | Skin collection; Brake design → collection |
| Owner lane idle | C5 port to `closure-1060`; STAGE_COMPILE_STATUS recount |

## Risks / failure modes to respect

- Build expansion may fail or take hours (external-volume
  packages); do not push red code to chase a date.
- 1.5 GB data folders and 179 GB archives must never enter
  git history by accident (check `git status` sizes first).
- The backup volume's intermittency can strand the canonical
  consciousness corpus — preservation copy first, analysis second.
- Any milestone that “must” pass is a rescue waiting to happen:
  thresholds stay frozen, verdicts stay published either way.
