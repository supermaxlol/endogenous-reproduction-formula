# Detailed plan — addressing everything (plain language, 2026-12-16)

This plan puts every open issue from the reviews, audits and
literature sweep into one list of tasks with owners, triggers
and “done” tests. Task numbers match `TASKS.md` (T11–T18).
Companion docs: `ADDRESS_ALL_PLAN.md`, `PRIOR_ART_GAPS.md`,
`FALSIFICATION_AND_LITREVIEW_MAP.md`, `ON_DISK_INVENTORY.md`,
Desktop hub `~/Desktop/Full Formula Research/INDEX.md`.

**Ground rules (never break):** freeze predictions before
looking at outcomes; no rescue reruns; never print or commit
secret keys; do not edit the `closure-1060` Lean branch while
its owner lane is active; transcripts are intuition only.

---

## T11 — One decisive prospective test: EOIR post-remand study

*Why:* the programme has no win on untouched future data yet.
This is the cleanest chance to get one (or an honest loss).

- [ ] Draft registration with coding frozen *now*: within-3y
  BIA remands linked by case ID to a later proceeding ≤3y;
  decided-only favourable-vs-adverse outcome (successor sets);
  blank/other codes censored with a pre-declared sensitivity;
  respondent primary, government specificity arm.
- [ ] Power note from bridge counts (respondent linked ≤3y
  2,093) — thresholds from Gate-1-scale reasoning only.
- [ ] Wait for trigger: next EOIR edition released,
  downloadable, hash verified (server was down 2026-12-16).
- [ ] At trigger: hash script + registration *before* opening
  direction outcomes; run once; publish either way.
- [ ] Optional: submit as Registered Report Stage 1 *before*
  the run (journals decide); completed work cannot be
  retro-registered — this one still can.

Done = hashed registration + one-shot run + evidence committed.

## T12 — Join the mathematics (OWRV ↔ TEER ↔ Shehzad Equation)

*Why:* two Lean empires exist; nobody has joined them.

Steps in order (freeze first, no shortcuts):
1. [x] Tag frozen baseline `baseline-2039` → `adacdd4` (pushed).
2. [ ] Finish local build + audit of the expansion
   (`lake build` running 2026-12-16, IO-bound on the backup
   volume: ~9s CPU in 12 min — if stalled, rebuild in a clean
   clone with a real packages dir, CI-style).
3. [ ] Commit/push the expansion **as the owner** only if
   green; split commits: core docs+Lean, then `Upstream/`
   alone. Keep `real_yeast_pairs/data/` (1.5 GB) out of git.
4. [x] Central-theorem map written (`CENTRAL_THEOREMS.md`).
5. [ ] Push foundational paper (`paper/`, compiles clean,
   cross-refs verified) with the freeze commit; exclude
   LaTeX artifacts.
6. [ ] Independent mathematical review (assumptions, novelty).
7. [ ] Generality list: nonlinear convex upkeep with decay,
   continuous states, MIMO internal model, unbounded novelty.
8. [ ] The join (M1–M5): correspondence Γ + robust Pre in
   `Formula.lean`; one endogenous economy (derived Ω/R′/joint
   decisions); kernel nonempty via non-trivial trajectory +
   boundary; OWRV machinery inside the economic model;
   discriminating prediction handled by T11.
9. [ ] Nayebi↔OWRV bridge theorem (average-case ↔ pathwise).

Done = green CI on the pushed freeze + review returned +
join theorem proved or boundary published. Consciousness
stays a flagged hypothesis throughout.

## T13 — Three gates need real lab data

- **Skin first (cheapest).** Protocol: tolC vs WT paired
  accumulation, ≥3 biological replicates, membrane-integrity
  control, cell-size covariate, raw traces. Deliverable now:
  costed protocol + lab partner search. Owner go/no-go needed
  before any collection.
- **Brake.** Needs dose/delay strata + *measured* recovery
  outcome + rich-to-rich/non-cognate controls. Moore (2024)
  data exists but is login-walled with modelled benefit only.
  Design doc only until a microfluidics partner exists.
- **Watcher.** Scope a one-experiment subset re-tracking test
  (≥90% lineage recovery) on the 179 GB archive as go/no-go.
  No new registration on author tracks (W-R already did that).

Done per gate = frozen protocol (skin) / feasibility verdict
(watcher) / partner+design (brake). No more public-deposit
searches without a new candidate class.

## T14 — Reproducibility & provenance

- [x] Public replication package (`replication/`: 37 scripts,
  107 evidence files, secret-scan clean).
- [x] Permanent DOI (Zenodo) for the package, published
  2026-12-24: `10.5281/zenodo.25603800`. Version 1.1.0,
  published 2026-12-25: `10.5281/zenodo.25619455`.
- [x] Original code and raw output for Studies 1 to 106
  recovered 2026-12-24 and added in
  `replication/studies-001-106/`. (RC-001 is packaged
  separately and must not be conflated with Studies 28–100.)
- [ ] OWRV counts: never cite 3,473 as discoveries; report
  baseline 2,039 (tagged) + expansion scope separately.
- [ ] `STAGE_COMPILE_STATUS` recount when `closure-1060` idles.

## T15 — Paper A: memory-timescale article (draft now)

Studies 108+112 + Julou dwell + T3 kink → *PLOS Computational
Biology* / *eLife* regular article. Position honestly vs
Lambert–Kussell (2014), George (2023), Moens (2019, RL not
bacteria — corrected). Done = submission-ready draft using
the public package; no new runs needed.

## T16 — Paper B: meta-research synthesis (draft written 24 December 2026)

Specificity-falsification synthesis (EOIR×2, HMDA, SEC,
payment, source-switch×2) → *PLOS Biology* Meta-Research /
eLife Reviewed Preprint. No longer waits for T11; T14 is done.
Theory material goes in a separate later paper (with T12),
never mixed into A or B. LTEE cited as replication
(Wiser 2015), HMDA 104 as reconstruction — disclosed.

## T17 — Security & preservation (owner actions)

- [ ] **Revoke LLMSimulate git-history keys** at providers,
  then filter-repo history. (Its own P1, unresolved.) Never
  paste any key into chat/docs/commits.
- [x] Consciousness corpus copied off the fragile backup
  volume to Desktop hub `sources/consciousness/` (775 files).
- [ ] Re-copy/re-verify whenever the volume remounts; treat
  the hub copy as preservation master.

## T18 — Documentation hygiene (ongoing)

- [ ] Every new doc lands in BOTH the formula repo and the
  Desktop hub; update hub `INDEX.md` + `ON_DISK_INVENTORY.md`.
- [ ] After OWRV freeze: update counts everywhere (README,
  CORE_MAP, synthesis) in one pass — no stale numbers.
- [ ] Keep `FAILED_PREDICTIONS` / failure taxonomy current;
  new failures get rows within a day, not at publication time.

## Order of work

1. **Now:** T12 build verdict → freeze commit/tag/push;
   T14 DOI mint; T15 Paper A draft; T11 coding draft;
   T17a owner key revocation.
2. **On EOIR edition:** T11 run (on hold since 23 December 2026;
   T16 no longer waits for it).
3. **On lab partner:** T13 Skin collection.
4. **On owner-lane idle:** T12 port to `closure-1060`;
   STAGE_COMPILE_STATUS recount.

## What “done” looks like for the whole programme

One prospective win-or-loss published cleanly (T11), one
frozen and externally reviewed mathematical baseline with its
paper in the same release (T12), one lab-measured gate
mechanism (T13), and two papers (T15/T16) whose code, data
links and claims all resolve publicly. Until then every claim
keeps its current label: proved-in-model, reproduced,
partial, failed, or hypothesis — nothing upgrades itself.
