# Research Tasks — empirical queue

Set up 2026-12-15 (evening Dhaka). Ordered by recommended sequence.
Standing rules for every task: freeze the estimand/coding in a
registration and hash the script **before** any outcome run; synthetic
self-test gates the real run; one-shot holdouts, no rescue reruns or
post-hoc coding changes (engineering-only fixes allowed pre-results,
with amendment + new hash); report negative/shuffled/specificity
controls beside primaries; bridges are not benefits.

## T1 — Memory payoff vs environmental timescale (simulation) — DONE

- **Status:** complete 2026-12-15. **Inverted-U verdict PASS**
  (C1 ∧ C2 ∧ C3, plus C4): hidden-arm fixed-memory benefit rises
  −0.180 (D=2) → +0.213 (D=1000), zero-crossing between D=10–25;
  observable arm ≤ 0 everywhere. Registration
  `PREREGISTRATION_MEMORY_TIMESCALE.md`; results
  `EMPIRICAL_RESULTS_MEMORY_TIMESCALE.md` (full Q1-style methods,
  controls, limitations, reproducibility); evidence
  `eoir-data@fbcfd08`, run 49670128122. Harness note: the Studies
  28–100 radCAD code was not in any repo then (added 2026-12-24) and the coupled harness has
  no observation channel, so a purpose-built minimal cue-task sim
  was registered instead (justification in the registration).
- **Decision:** on user “continue”.
- **Question:** is memory benefit an inverted-U in regime duration
  relative to retention time — zero when switching is much faster
  than forgetting (stale), zero when the regime is fully observable
  (redundant), positive in between, larger with switchable upkeep?
  (Tests the §33 value condition; reconciles sim falsification
  0/6 integrated with the bacterial dwell replication.)
- **Design to freeze in registration:** reuse the integrated-agent
  simulation harness from Studies 28–100 (pin commit + hash); arms =
  no memory / fixed memory / switchable-upkeep memory; factors =
  regime duration grid × observable-vs-hidden regime; primary metric
  = task-performance difference vs no-memory arm; pre-declared
  inverted-U criterion and failure terms.
- **Deliverable:** `EMPIRICAL_RESULTS_MEMORY_TIMESCALE.md`
  (+ evidence in `eoir-data`).

## T2 — LTEE antimutator candidates (descriptive, existing pinned data) — DONE

- **Status:** complete 2026-12-15. **Primary criterion NOT met:**
  recurrent post-peak acquisition S=337 vs null mean 375.9 (p=0.9931)
  across Ara+3/Ara−2/Ara−4 — no shared second-site compensation loci
  at clone resolution; no loci nominated. Secondary late-all excess
  is the known H3/H9 convergence. Full documentation:
  `EMPIRICAL_RESULTS_LTEE_ANTIMUTATOR_CANDIDATES.md`; evidence
  `eoir-data@e927cca`, run 49670637830.
- **Question:** in the fixed-driver mutators with falling
  accumulation slopes (Ara+3, Ara−2, Ara−4; H6/H7/H8), are there
  recurrent second-site gene hits in post-decline clones beyond a
  length-weighted null (H3 method)?
- **Data:** `barricklab/LTEE-Ecoli@2307710381…` clones (pinned);
  Good et al. trajectories `@6eec1338…` for candidate-frequency
  checks. **Candidate generation only** — no confirmatory claim
  registered.
- **Deliverable:** `EMPIRICAL_RESULTS_LTEE_ANTIMUTATOR_CANDIDATES.md`.

## T3 — Dwell-kink derivation (Julou, held-out lanes) — DONE

- **Status:** complete 2026-12-15. **Primary verdict PASS**
  (C1 AUC 0.831 ≥ 0.80; C2 dilution ≥ hours-only by +0.003 —
  razor-thin, reported as effectively tied; C3 MAE 0.092).
  Training-recovered \(N_{50}\approx1.3\) molecules. Registration
  `PREREGISTRATION_MEMORY_KINK.md`; results
  `EMPIRICAL_RESULTS_MEMORY_KINK.md`; evidence `eoir-data@278831c`,
  run 49671527899.
- **Question:** does dilution-to-threshold, using per-lane measured
  growth/doubling, quantitatively predict the 16–24 h short-share
  collapse in held-out experiments?
- **Design to freeze:** lane split (fit subset vs held-out lanes),
  threshold rule, and prediction metric registered before fitting
  held-out lanes; observed curves from the dwell replication
  (Amendment-2 run) used only as the comparison target.
- **Deliverable:** amendment to the Memory results documentation.

## T4 — Lean lane recount + README totals (owner lane; gated on idle)

- **Status:** DONE (README totals) 2026-12-16. Lane verified idle
  (head `53a19b2d2` unchanged 4.5 h, three consecutive successes);
  recount at that head (1,136 modules; stages 250–1290, tranche
  1120–1290 = 171 docs; owner-consistent first-label counts
  13 PROVED / 158 PARTIAL, reproducing the README's 12/15 on the
  1120–1146 subset exactly; declaration-sum method validated on
  that subset = 183, but 128 later docs use other formats so no
  verifiable 1147–1290 declaration total exists). README updated
  at those four totals sites (declarations flagged "through
  Stage 1146") and pushed as `27062fe` on `closure-1060`;
  CI run `49734518598` triggered. STAGE_COMPILE_STATUS recount
  remains owner-side work, not done here.
- **Re-verified at `a516f4afc`** (2026-12-16 00:43Z, read-only API
  tree): head unchanged since owner's 00:29Z push, run `49683839047`
  success, ~15 min idle at check — still treated as owner-active
  (push cadence ~15–30 min), branch untouched. Counts identical:
  1,136 formal modules, stage docs to 1290; README headline still
  “988 modules, stages to 1146”.
- **Ready numbers** (read-only recount at `8d8a729a4`, 2026-12-15):
  `formal/*.lean` = **1,136** modules (README headline “988 modules,
  stages to 1146” is stale); `docs/stages/` = 1,041 files, numbered
  stages 250–1290, tranche 1120–1290 complete (171), explicit-label
  counts PARTIAL 158 / COMPILED-first-label 12 / PROVED-first-label 1;
  no `sorry` tactic in `formal/` (hits are comments).
- **When idle:** recount `STAGE_COMPILE_STATUS.md` (the 270-stage
  1147–1416 snapshot with 139 verified clean is dated 15 Dec evening,
  head `179a140` — superseded) at a named head, fix the README
  totals, then only the exposed error layer if CI shows one.

## T5 — Synthesis manuscript (no new data) — DONE (draft)

- **Status:** complete 2026-12-15 as `EMPIRICAL_SYNTHESIS.md`
  (consolidated scorecard Studies 1–108 incl. T1–T3, failure-mode
  taxonomy, blocked gates, explicit non-claims, provenance). No new
  analysis; transcripts-saving sub-item remains pending user
  confirmation with source text (see below).
- **Content:** consolidated scorecard (Gate 1 ×2 falsified, Memory
  dwell, completions, LTEE H1–H9), failure-mode taxonomy
  (timescale mismatch, wrong-level attribution, unpoliced
  conversion, unreconciled state), and explicit non-claims.
- **Transcripts:** save cleaned Omni transcripts into
  `five-organ-theory/sources/` only on user confirmation with
  source text; transcripts remain intuition sources, never evidence.

## T6 — Two-timescale memory extension (Study 109) — DONE (FAIL as registered)

- **Status:** complete 2026-12-15. Dual-rate (fast 0.3 + slow 0.02,
  equal weights) **loses** to single EMA at D=50/100 net and gross
  (C1 fail); stale-tail and redundancy controls pass. Falsifies the
  frozen instantiation only. Registration
  `PREREGISTRATION_MEMORY_TWORATE.md`; results
  `EMPIRICAL_RESULTS_MEMORY_TWORATE.md`; evidence `eoir-data@c53544e`,
  run 49672437927. (Added to queue after T5 while T4 remained gated
  on Lean-lane idle.)

## T7 — Adaptive dual memory (Study 110) — DONE (FAIL; line closed)

- **Status:** complete 2026-12-15. Expert-weighted dual **loses** to
  single at D=100/250 (C1 fail; also trails fixeddual there) despite
  \(w_{slow}\) rising with persistence (0.11→0.79). Fixed-environment
  dual-rate line **closed** after Studies 109–110; only a
  mixed-timescale-environment study (fresh registration/seeds) could
  reopen it — not started. Registration
  `PREREGISTRATION_MEMORY_ADAPTIVE.md`; results
  `EMPIRICAL_RESULTS_MEMORY_ADAPTIVE.md`; evidence `eoir-data@f4a31bc`,
  run 49672952224.

## T8 — Mixed-timescale environments (Study 111) — DONE (FAIL; dual-EMA line closed)

- **Status:** complete 2026-12-15. In mixed fast/slow episodes,
  adaptdual (+0.0346) trails single (+0.0414) and fixeddual (+0.0410)
  (C1/C2 fail; C3 pass). Block decomposition: duals win fast blocks,
  lose slow blocks. Dual-EMA line closed after Studies 109–111 (three
  registered failures, no retuning descent). Registration
  `PREREGISTRATION_MEMORY_MIXED.md`; results
  `EMPIRICAL_RESULTS_MEMORY_MIXED.md`; evidence `eoir-data@2ea0723`,
  run 49673450188.

## T9 — Batch-12 root-cause follow-ups (F1–F12) — RUNNABLE COMPLETE

- **Status:** complete 2026-12-15. Registration
  `PREREGISTRATION_BATCH12.md` (+A1); results
  `EMPIRICAL_RESULTS_BATCH12.md`; evidence `eoir-data@dee9fe4`.
  Runnable: **F1 PASS** (≤3-comp beats full everywhere), **F10 PASS**
  (permutation p=0.0017), **F11 PASS** (p=0.0001, candidates
  descriptive); F2 FAIL (inverted-U in observability instead),
  F3 FAIL (audit lever on wrong state variable), F4 FAIL as
  registered (magnitude gradient), F12 FAIL overall (mixed
  component passes). Deferred with frozen designs/triggers:
  F5 (field data), F6/F7 (next EOIR edition). Since run:
  F8 PARTIAL (strong form not supported,
  `EMPIRICAL_RESULTS_HMDA_F8.md`), F9 FAIL at registered size
  (`EMPIRICAL_RESULTS_F9.md`).

## T10 — Mechanism expansion + Omni archive — DONE (design stage)

- **Status:** complete 2026-12-15. `MECHANISM_EXPANSION.md`:
  EOIR direction older-data tiers (Tier B 2023 cohort runnable after
  counts bridge; Tier A 2020–22 exploratory only; next-edition
  confirmatory path unchanged), non-EMA memory menu (Bayesian HMM
  filter first, then hazard-adaptive α; no EMA tuning descent),
  expanded Brake/Skin/Watcher qualifying-dataset checklists.
  Data search: F9 FOUND (PRIDE PXD000498, Schmidt 2016; bridge on
  PMC supplements next), F8 HMDA bucket `cfpb-hmda-public`
  identified (portal keys pending), F5 no new VDSA panel located.
- **Omni archive:** 18 transcripts saved to
  `five-organ-theory/sources/omni/` (+ `INDEX.md` with
  reread-at-every-compaction instruction, also wired into
  `~/CLAUDE.md` and the five-organ README).

## T11 — Decisive prospective win: EOIR post-remand confirmatory — ON HOLD (2026-12-23)

- **On hold since 2026-12-23.** No run is planned. The text below is the
  plan as it stood before the hold.
- **Status (2026-12-16):** plan set 2026-12-16 (`ADDRESS_ALL_PLAN.md` W1);
  coding draft written (`REAL_MEASUREMENT_POSTREMAND_CONFIRMATORY_DRAFT.md`),
  hash/run gated on next edition.
  Coding frozen-draft from successor dictionary sets (decided-only
  favourable-vs-adverse ≤3y, blank/other censored, respondent
  primary + government specificity); hash + one-shot run only
  when the next EOIR edition lands (fileshare 520 on 2026-12-16).
  Bridge feasibility done (91%/85% linked). No tuning to bridge shares.

## T12 — Join OWRV ↔ economy Lean empires — M1–M4 DONE in core Lean (Mathlib port open)

- **Status:** core join CLOSED 2026-12-25 in `Formula.lean`. M1
  correspondence Γ and robust Pre (2026-12-16); M2 joint actor-indexed
  Γ with per-actor constraints, five-stage T, endogenous rule update
  and exact settlement; T2b both directions (`joint_maintaining_iff`);
  T3 two-owner kernel witness and V* boundary outside the kernel; T4
  recursive-viability interface with the witness reached through it.
  `lean Formula.lean` exits 0: 138 audited declarations, 0 sorryAx, 0
  choice. See `M2_JOINT_GAMMA_SPEC.md` for the per-theorem map.
- **Not claimed:** optimisation (actors satisfy constraints, they do
  not maximise), calibration, the general converse of kernel
  unfolding, and anything empirical. T5 stays on hold with T11.
- **Open:** Mathlib port into `~/Desktop/cybernetics` (`closure-1060`
  only when idle, owner-lane rules) and the Nayebi↔OWRV bridge.

## T14 — Retest plan for the case-series claims — PLAN WRITTEN 2026-12-25

- **Status:** `RETEST_PLAN_2026-12-25.md` written before any new download.
  Runnable retests: filings 105 on unused quarters (about 900 numeric-change
  events, 12x the information, companies held out); the mortgage crossover
  nationwide with whole lenders held out (SE 0.0173 to 0.0052, about 280
  equal-sized lenders against 25); stress genes 103 in other species with the
  species as the held-out unit. Blocked: a memory design that separates
  dilution from elapsed time (needs lab access, margin to be stated).
  Closed: the court question as designed (about 800x the government group) and
  the farm claim (about 130 villages against 8). Nothing downloaded, nothing
  run, no new outcome seen.
- **Next:** report file names, sources and byte sizes, get the download
  approved, then register each retest with thresholds and grouping fixed.

## T13 — Gate data acquisition (Skin first) — PROTOCOL STAGE

- **Status:** Skin protocol **FROZEN 2026-12-17** by owner approval,
  SHA-256 `c1d1da18c44415cd089bb196c5eb2dbb441e837111521751918ea9edf3ffade0`
  (`PROTOCOL_SKIN_PROSPECTIVE.md`, read-only; lab run pending
  partner/access). Brake needs lab partner (Moore Dryad is
  login-walled, no recovery outcome); Watcher subset-retrack
  feasibility only. Biology lit notes landed 2026-12-16.

## T14 — Provenance & reproducibility — PACKAGE, ORIGINAL CODE AND DOI DONE

- **Status:** public replication package landed 2026-12-16
  (`replication/`: 37 scripts + 107 evidence files + workflows,
  secret-scan clean; formula repo previously had 0 code files).
  Original code and raw output for Studies 1 to 106 recovered
  2026-12-24 and added in `replication/studies-001-106/` (RC-001 is a
  different study, packaged separately; F8 is still described as a
  reconstruction). Permanent DOI published 2026-12-24:
  `10.5281/zenodo.25603800`. Version 1.1.0 published 2026-12-25:
  `10.5281/zenodo.25619455`. Open:
  OWRV counts 2,039 committed vs 3,473 working-copy — build/audit
  then commit or revert; STAGE_COMPILE_STATUS recount owner-side.

## T15 — Paper A: memory-timescale paper — DRAFT FROM EXISTING ASSETS

- **Status:** draft written 2026-12-16 (`PAPER_A_DRAFT.md`, numbers
  verified from evidence JSONs); positioning vs Lambert–Kussell/
  George/Moens included. Studies 108+112 + Julou/T3.
  Targets *PLOS Computational Biology* / *eLife* regular article
  (completed programme cannot be a Registered Report). Needs
  positioning vs Lambert–Kussell/George/Moens prior art.

## T16 — Paper B: specificity-falsification synthesis — DRAFT WRITTEN, AUTHOR REVIEW

- **Status:** first full draft written 2026-12-24, second draft
  2026-12-25. Not submitted. Plan set 2026-12-16 (W5). EOIR×2/HMDA/SEC/payment/
  source-switch synthesis for *PLOS Biology* Meta-Research Articles.
  Conditioned on T14 only, which is done (DOI
  `10.5281/zenodo.25603800`). No longer waits for T11 (changed
  2026-12-23): the post-remand question is reported as unresolved
  for lack of data.
  Theory/consciousness material goes in a separate theory paper (T12).

## T17 — Security + preservation (owner actions) — PARTLY DONE

- **Status:** set 2026-12-16 (`MASTER_PLAN.md` D). DONE: consciousness
  corpus copied off the intermittent backup volume to Desktop hub
  `sources/consciousness/` (775 files, while mounted). OPEN (owner):
  LLMSimulate git-history API keys — cleaned mirror prepared +
  verified 2026-12-17 (`/tmp/llmsimulate-clean`, 0 token-pattern
  hits; runbook `KEY_REVOCATION_RUNBOOK.md`); owner must revoke
  at provider consoles first, then force-push mirror. Never
  reproduce key values in docs/commits.

## T18 — Documentation & provenance hygiene — ONGOING

- **Status:** set 2026-12-16 (`MASTER_PLAN.md` D). OWRV count
  reconciliation rides on the T12 freeze (2,039 committed vs 3,473
  working copy; build/audit pending). STAGE_COMPILE_STATUS recount
  owner-side when `closure-1060` idles. Desktop hub
  (`~/Desktop/Full Formula Research/INDEX.md`) kept current for
  every new doc; `ON_DISK_INVENTORY.md` updated per sweep.
  Data-size guard: `real_yeast_pairs/data/` is 1.5 GB public SGA
  text — code/docs only in git, data excluded or LFS by decision.

## Master checklist (from `DETAILED_PLAN.md`, 2026-12-16)

- [ ] T12: OWRV build verdict → freeze commit/tag/push (baseline-2039 already tagged)
- [ ] T12: central theorems + foundational paper published with freeze
- [ ] T12: independent review commissioned; generality list executed in order
- [x] T12: M1–M5 join (correspondence Γ, robust Pre, endogenous economy, kernel, OWRV-in-economy) — core Lean done 2026-12-25 in `Formula.lean` (138 audited, 0 sorryAx, 0 choice); Mathlib port into `cybernetics` still open
- [ ] T11: post-remand coding draft frozen; run on next EOIR edition is ON HOLD (2026-12-23)
- [ ] T13: Skin protocol costed + partner search (owner go/no-go)
- [ ] T13: Watcher subset lineage-recovery feasibility test
- [ ] T13: Brake design only until lab partner exists
- [x] T14: DOI minted for replication package, `10.5281/zenodo.25603800`; version 1.1.0 is `10.5281/zenodo.25619455` (original code for Studies 1 to 106 recovered 2026-12-24)
- [ ] T15: Paper A (memory) draft → PLOS Comput Biol / eLife
- [ ] T16: Paper B (meta-research): first full draft written 2026-12-24; author review, then submission
- [ ] T17: LLMSimulate keys revoked + history filtered (owner); consciousness re-copy on remount
- [ ] T18: counts/docs synchronized after freeze; hub INDEX current

## Blocked — stop rules in force (reopen only on qualifying data)

- **Brake prediction:** needs gain+delay+adaptation **and**
  downstream recovery outcome, 2 mismatch strata, adaptation-speed
  variation, rich-to-rich + non-cognate controls, ≥3 biological
  replicates. Two acquisition attempts made; do not search again.
- **Skin:** needs ≥3 biological replicates/strain incl. tolC ≥3
  beside same-replicate WT. Stop rule triggered.
- **Watcher unit-level:** needs a deposit with stable cell lineage,
  replicate identity, pre-damage frames. Archive obtained lacks
  cross-frame lineage. Stop rule triggered.
- **Payment contingency (VDSA SAT):** closed failed (Holm
  p = 0.466). Do not rerun as rescue.
- **Contestability (EOIR):** Gate 1 and successor both falsified
  respondent-specificity. Further work needs a new registration on
  a new mechanism/data (e.g. predicting correction *direction*);
  no estimand variants on the same mechanism.

## Done (for reference)

Studies 1–106 plus Study 107 H1–H9 (LTEE calibration), Gate 1 +
successor, Memory calibration/validation/dwell, Mori/Granados
completions. See `STATUS.md` empirical update (16 Dec 2026) and the
`EMPIRICAL_RESULTS_*.md` files.
