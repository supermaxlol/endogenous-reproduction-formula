# Mechanism expansion: EOIR direction, non-EMA memory, blocked-gate data specs

Date: 2026-12-15. Design document (exploration). Nothing here is
registered or run; each item states exactly what data/design would
be required to register it. Companion records:
`DIAGNOSTIC_ALL_FAILURES.md`, `PREREGISTRATION_BATCH12.md` (deferred
designs S-F5/F6/F7/F8/F9), `TASKS.md` blocked gates.

## 1. EOIR correction-direction (F6/F7 follow-up): can older data be used?

**Short answer: yes — in tiers, with different evidentiary status.**
The previously registered position (“await next edition”) is
conservative; the November 2026 archive (already hosted and pinnedclone-hash `e584ba1f…97f6a`, successor bridge run) contains
cohorts whose *direction* outcomes have never been computed. What
must never happen is re-running the *occurrence* estimands of
Gate 1/successor on seen data and calling it a holdout.

### Tier B (confirmatory-eligible, runnable now): 2023 completion cohort

- **Data:** November 2026 EOIR archive (already pinned/hosted).
  Successor used completions 2020–22 under C-primary (correction
  within ≤3y of filing). **2023 completions were bridge-counted
  only** (decided shares); no occurrence or direction model has
  been fitted on them.
- **Estimand (sketch, to freeze before any direction outcome is
  computed):** appeals filed on/before 2023-12-01 (≥3y potential
  follow-up at the 2026-12-01 snapshot), C-window outcome:
  corrected-within-3y vs decided-not-corrected-within-3y vs
  not-decided-by-3y (never coded as non-correction). Among
  corrected-within-3y, **direction** coded from the successor
  dictionary (remand/BCR-type vs sustain-type — exact code mapping
  to be frozen from `REAL_MEASUREMENT_GATE1_SUCCESSOR_REGISTRATION.md`
  dictionary before unblinding direction).
- **Model/criterion sketch:** extremity (Gate-1 construction,
  refit on train fold) predicting direction: respondent-arm
  log-loss/AUC improvement on hash-split test fold, government
  specificity arm, Holm across arms — same support logic as Gate 1
  (all terms must pass). Hash split primary; temporal sensitivity.
- **Bridge required first (counts only):** 2023 filing-cohort sizes,
  decided-within-3y shares, corrected-within-3y counts by arm →
  power check (direction subset size). If corrected-within-3y
  respondent n is too small (< ~2,000 test-fold), Tier B degrades
  to descriptive and Tier A/next-edition governs.
- **Contamination statement:** aggregate decided shares for 2023
  were published in our bridge (counts, not outcomes by
  covariates). Direction labels untouched. This tier is a genuine
  one-shot holdout for the direction estimand.

### Tier A (secondary/exploratory only): 2020–22 successor population

Direction was never computed there either, but **occurrence**
outcomes and arm aggregates (respondent null, government +0.0054)
were published from successor run 49659315007. A direction analysis
with a *new* hash split is legitimate as a labelled secondary
analysis whose design choices were made knowing occurrence
aggregates — it cannot carry confirmatory weight (design-choice
contamination), regardless of split hygiene. Value: cheap
feasibility/power check for Tier B/next-edition, and a direction
coding shakedown on synthetic labels. Must be labelled
exploratory in any record; never upgraded post hoc.

### September Gate-1 extract (2015–19): bridge/coding use only

Direction labels untouched, but occurrence outcomes were modelled
(hash train/test) and verdicts published. Use only for dictionary
validation and bridge counts. Not a confirmatory source.

### Next edition (2027+): the originally registered confirmatory path

Unchanged and still cleanest (fully untouched cohorts). Tier B is
an acceptable substitute *for the direction estimand specifically*
because its outcomes are untouched; if Tier B bridge shows
inadequate corrected-within-3y counts, wait for the next edition
rather than promoting Tier A.

**Dataset needs (Tier B):** none beyond the already-pinned November
archive + successor bridge/counts machinery — no new download
required. This corrects the earlier “awaits 2027+” framing: the
trigger is a bridge-counts check on 2023, runnable now.

## 2. Non-EMA memory classes (post-109–111 menu)

Studies 108–111 established: single EMA α=0.1 timescale-matching
passes; dual EMA stores (equal/expert weights, fixed and mixed
environments) fail via upkeep + transient drag
(`DIAGNOSTIC_DUAL_FAILURE.md`). Remaining memory classes, each
requiring its own registration (fresh seeds; no retuning on
108–111 grids):

1. **Bayesian regime filter (exact HMM forward inference).**
   Optimal filter for the binary geometric-switching task;
   provides the upper bound EMA variants chase. *Data:* none
   (simulation, same generator). *Why first:* quantifies the
   EMA suboptimality gap; if Bayes ≈ EMA here, memory-class search
   in this task is finished; if Bayes ≫ EMA, the gap localises
   where better filters could win.
2. **Hazard-adaptive α (single store, α from estimated switch
   rate).** Addresses F12's transient drag without a second store's
   upkeep. Estimator must be frozen (e.g. cue-flip-rate based with
   noise-baseline correction for q). *Data:* none (sim).
3. **Leaky integrator to baseline (decay toward 0.5, not cue
   average).** Different state semantics (evidence decay vs running
   average); may cross faster after switches. *Data:* none (sim).
4. **Population-frequency memory (clonal).** Memory carried by
   composition of a population under selection (immune-selection
   analogue), not by any agent's stored average. *Data:* multi-agent
   simulation (coupled-harness class); heavier lift, separate
   programme decision.
5. **External-record memory (trail/ledger).** Agent writes/reads an
   external store at a cost; tests forced-reconciliation value.
   *Data:* sim with explicit store-lookup cost; real-data analogue
   would need a system with externalised records (cf. SEC filing
   amendments — already measured as audit lag, Study 105).
6. **Biological substrates with existing deposits:** methylation
   state (chemotaxis — no proteome-scale open dataset identified);
   chromatin priming (plant stress-memory deposits exist but are
   heterogeneous; needs a pinning search + bridge); immune repertoire
   frequencies (VDJ corpora exist; estimand would be repertoire
   turnover vs challenge history — new bridge required). Each needs
   a dataset search + bridge pass before any registration.

**Recommendation:** (1) then (2) as simulations (cheap, decisive
bounds); (4)–(6) only on explicit go-ahead. No further EMA-weight
tuning on the 108–111 grids.

## 3. Blocked gates — expanded qualifying-dataset specifications

Stop rules remain in force. “Qualifying” now means *all* items in
the relevant checklist present in one obtained, hash-pinnable
deposit (or a prospectively collected equivalent). Partial deposits
do not reopen a gate.

**Amendment (2026-12-16, owner decision — option 3, relax):** the
owner elected to reopen the three gates at a relaxed *Tier-R*
standard under new registrations that honestly name the adjacent
quantity measured. Tier-R runs may use partial deposits (published
figures, author-processed tracks) and are labelled **reproduction/
bridge studies**: they verify that a deposit supports a named
adjacent quantity at published sizes. Tier-R results cannot
confirm the original gate predictions (Brake recovery prediction,
Skin paired-trace influx, Watcher lineage-recovered latency) —
those remain gated on the full checklists above or prospective
collection. The original checklists are unchanged; Tier-R is a
separate, weaker tier, frozen in `PREREGISTRATION_RELAXED_GATES.md`.

### Brake prediction gate
Required, per biological replicate (≥3 replicates/condition):
- Identified pathway readout with gain + delay + adaptation
  timecourses under ≥2 mismatch strata (e.g. ≥2 dose/delay combos
  crossing the predicted stability boundary);
- **Downstream recovery outcome** (fitness/survival/function after
  the perturbation, pre-registered estimand);
- Rich-to-rich transfer control **and** non-cognate control arms;
- Raw time series (not only summaries) with replicate/experiment
  IDs and condition mapping sufficient to refit gain/delay.
Acceptance test: bridge must refit published gain/delay within
tolerance_repeatability of Study 106 before any prediction run.

### Skin gate
Required:
- ≥3 biological replicates per strain, including efflux-deficient
  (tolC-class) **beside same-replicate WT** (paired, not pooled);
- Raw influx/efflux traces with replicate IDs, substrate and
  concentration metadata, and a membrane-integrity control arm;
- Cell-size/volume covariate per replicate (influx scales with
  surface area; unnormalised comparisons are disqualifying).

### Watcher unit-level gate
Required deposit:
- Stable per-cell lineage IDs across frames (division tree
  recoverable), replicate/channel IDs;
- Pre-damage baseline frames (≥5 frames/cell pre-event) and
  timestamped damage events;
- Unit-level outcome per cell (repair/rescue/failure) resolvable
  without aggregation;
- Both damaged and undamaged in-frame controls.
Archive obtained previously lacks cross-frame lineage — a new
deposit must pass a lineage-recovery bridge (≥90% of cells
traceable birth→outcome) before registration.

## 4. Deferred-data search results (2026-12-15)

- **F9 (proteome): FOUND.** Schmidt et al. 2016 E. coli proteome =
  PRIDE **PXD000498** (22 conditions, BW25113; raw MS files +
  paper supplements). F9 trigger is now bridge validation on the
  paper's supplementary tables (PMC), then freeze. (Note: the
  earlier internal note “PXD000458” was wrong — that accession is
  cryptococcal meningitis proteomics.)
- **F8 (HMDA fresh year): endpoint located, keys pending.** FFIEC/
  CFPB HMDA modified-LAR distribution exists (bucket
  `cfpb-hmda-public` identified; listing denied, file keys are
  portal-generated). Trigger becomes: obtain 2024 (or later)
  modified-LAR state files via the FFIEC portal, pin hashes, then
  freeze the ≥5,000-permutation replication.
- **F5 (payment panel): no new panel located.** ICRISAT Dataverse
  search returns the same SAT-series files already pinned for Gate 2
  (files 6590/8992 family); no newer VDSA panel was found via
  Dataverse/EuropePMC search. Trigger remains unmet; a prospective
  collection would be a field study, out of scope for this
  programme's data arm.
- **F6/F7 (EOIR):** see §1 — Tier B (2023 cohort, November archive)
  is runnable after a counts bridge; next-edition path unchanged.
