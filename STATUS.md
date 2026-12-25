# Status: Proved, Partial, Open

Honest accounting as of 15 December 2026, evening Dhaka. Architecture mapped;
derivation incomplete; evidence thin. Read this before citing
anything else in the repository. Empirical section updated
16 December 2026 (Gate 1 holdout, Memory, completions — see
“Empirical update: 16 December 2026” below; the formal-programme
CI snapshot in this file is the 15 December evening state and the
`closure-1060` branch has continued to move since).

## Formal programme

- Main Lean programme (interest-free productive-ownership economies,
  extending into ESC finance, stochastic and governance extensions,
  compute ownership): **1,136 modules pushed** on the development
  branch, stages to 1290. The published main line is an earlier
  release (v2.30, 961 modules, stages to 1119).
- Labelling across 680 labelled stages, taken from the formal work
  itself: **505 PROVED, 153 PARTIAL, 22 NEGATIVE**, zero
  undetermined. PARTIAL means theorems are proved but a key object
  is supplied or restricted rather than derived. Upgrading PARTIAL
  stages means deriving the supplied objects; much of the historical
  PARTIAL count is expected to close by citation of later stages,
  the rest is live mathematics.
- Companion library (open-world recursive viability): **2,039
  audited theorems**, continuous integration green at its current
  head, five-capacity architecture framed as testable, not axiomatic.
  Its pre-registered real-system predictions were mostly falsified;
  the falsifications are kept on record, and one replication claim
  was withdrawn. A long stochastic run is excluded from its routine
  integration checks.
- Drafts held separate, **not integrated**: stages 1291–1316
  (ownership versus debt, lock-in, calibration), audited and ready
  to integrate once the base is green. Stages **1317–1416 are now
  all drafted at full depth**, held separate and labelled PARTIAL
  (1391–1416 completed 15 December); **none of 1317 onwards is
  integrated**. Drafted is not verified, and verified is not
  integrated.
- **Continuous integration on the main development branch
  (`closure-1060`) is not yet green.** The error surface keeps
  rotating downstream as upstream files clear: head `c3b171c`
  failed with 53 errors across 4 files, head `16e3b1e` with 54
  across 5, and head `d754b78` (run 49526647366, 15 December)
  with 31 formal error lines across 4 files —
  MarkovGovernance (23), EndogenousIncomeExpenditureSaving (5),
  FiniteHorizonComputeEquilibriumExistence (2),
  ConstitutionalSafeguards (1). All four files were then fixed,
  including the MarkovGovernance application mismatch, audit
  passed with 0 hard failures, and the round was pushed as head
  `179a140` with 14 test lanes resynced. Rotation is not
  regression: each round's blockers are downstream modules the
  previous failures were hiding. Statements found false as
  stated during these rounds were restated and recorded for
  the release notes, including an iff-precedence leg in
  ComputeBudgetWalrasConsistency, a retained-distribution
  split needing a non-negativity hypothesis, and a
  MarkovGovernance boundary leg needing its probability pinned
  to the unit interval. Visible errors are a floor, not a
  total: modules downstream of failing files cannot be counted
  until those files compile.
  The integration verdict on `179a140` is pending; it is not
  counted as green here, and modules downstream of the four
  fixed files remain unmeasured until they compile.
- **Stage compile snapshot** (STAGE_COMPILE_STATUS.md, all 270
  stages 1147-1416, evidence from fetched lane logs 15 December
  with lane, head and time named per row): **139 verified
  clean, 14 failing with own-module errors, 62 blocked behind
  a failing dependency, 2 blocked by an import duplicate
  (1325, 1371), 51 with no lane verdict, 1 whose current file
  changed after its clean verdict (1369), 1 documentation-only
  (1315).** By range: 1147-1290 integrated = 108 clean,
  4 failing (1244, 1249, 1269, 1287 — the four fixed in
  `179a140`, verdict pending), 32 blocked; 1291-1316 = 25
  unknown plus 1 documentation-only, audited on paper, no
  dedicated lane yet; 1317-1366 closure drafts = 15 clean,
  4 failing, 31 blocked; 1367-1416 = 17 clean, 6 failing,
  1 blocked, 26 unknown (1391-1416 have no lane yet).
  Blocked means a dependency failed first and the stage's own
  code was never reached: it is evidence neither for nor
  against that stage. No stage is called clean without an
  explicit clean verdict at a named head.
- **Draft-CI lanes a–h are catching draft errors before
  integration.** Round 1 fixed 413 of the drafts' own errors.
  In the latest fetched lane logs, 60 draft modules were
  reported: 5 clean, 36 dependency-blocked by landed-base
  failures, 19 failing with audited declarations; 38
  deduplicated own-draft errors were logged, 33 of which have
  candidate fixes in the draft tree that no fetched log
  verifies yet, and the remaining 5 (stage 1369) were fixed
  after that check. Stages 1371–1376, 1383–1386 and
  1387–1416 have no lane verdict yet; lanes for 1397–1416 do
  not exist yet. Draft completeness, stages 1291–1416: 126
  notes, 125 modules (1315 doc-only), every module carrying
  NEGATIVE material and a witness, 3,665 qualified axiom-audit
  lines, no sorry or admit outside audit prose. A
  SetValuedGND duplicate deduplication is prepared at
  `9325a70` but **not pushed**, and it also carries the
  KnifeGeneral fix.
- **Nothing new has been published as a release.** Publication gate:
  green full build, axiom audit, release check, manifest and
  documentation synchronisation — then publish. Milestones are not
  called closed before independent review returns and a release is
  out; review is currently paused.

## What is established, in restricted forms

- Canonical economic state assembled in draft (stage 1317).
- Viability kernel construction in draft: kernel equals union of
  good sets equals greatest fixed point; whole-domain successor
  closure is false; kernel is a strict subset of the domain, with
  explicit counterexample (stage 1324).
- Ownership dynamics: share map, equal-patience freeze,
  unequal-patience concentration including tied maxima, zero-capital
  exit, levy and inheritance bounds, concentration bounds.
- Governance in finite form: menus, voting rules, backward
  induction, cycles, endogenous access, safeguards; stochastic and
  amendment dynamics in restricted forms.
- ESC recognition, claims, settlement machinery in parts, with
  interface hypotheses between parts.
- Negative results preserved throughout, including: ownership does
  not insure wage risk by itself; no general ranking of ownership
  versus debt; a vacuous existence theorem caught by audit and
  corrected; several statements found false as stated during fix
  rounds and restated, with strengthenings recorded.

## What is open

- **Endogenous rules R**: rules still enter largely as parameters;
  their own transition inside the joint system is not derived.
- **Rights-bundle Ω**: ownership is still scalar shares in the
  formal work, not bundles of use, control, income, transfer, and
  liability rights.
- **Joint Γ**: household, firm, supplier, and governance actions are
  derived in pieces, not yet jointly on one shared canonical state.
- **Kernel non-emptiness** for that joint system, with boundary
  characterised (P8 in full).
- **Five-organ ablation**: simulation studies 1-100 have been run
  (below). Necessity of five separate capacities was falsified;
  a merged/sparse architecture beats five separate organs;
  memory benefit and reflexive positive-feedback benefit are
  withdrawn in the integrated context; Brake is conditional.
  Exactly five is not established; universal necessity is
  formally refuted in the companion library. Real-system
  ablation with directly measured capacities has not been run;
  measurement validation on real systems is next.
- **Consciousness**: hypothesis only (CONSCIOUSNESS.md).
- **Empirical contact**: simulation studies run (below);
  calibration, identification, and one discriminating prediction
  tested against real data and beating simpler models remain
  ahead. This is the longest pole.
- Citation metadata for the formal programme awaits a confirmed
  identifier from the author; none is invented here.

## Empirical studies run

Design first (EMPIRICAL.md): theorem, bridge, and prediction
claims separated; capacities measured directly rather than
hand-mapped; switchable upkeep; forced-mapping tests; simpler
models stated first. The earlier real-system tests failed largely
through hand-mapped capacities and a fixed-upkeep assumption the
data refuted. Simulation Studies 1-100 have now been run under
that discipline, each pre-registered and hashed before running,
with multiplicity correction and falsifications kept at the same
prominence as confirmations.

- **Studies 1-16**: 32-configuration ablation and mechanism
  isolation. Brake and Skin load-bearing; Memory harmful except
  in constant or regime-identity form; merged/sparse beats five
  separate; switchable upkeep supported; forced-mapping battery
  4/5 against hand-mapped 0/5 in simulation; capture shrinks the
  kernel; upstream redesign beats downstream willpower; audit
  repairs representation detachment. Necessity of five separate
  capacities falsified at simulation level.
- **Studies 17-26**: functional-thinking operationalisation,
  nested recursive layers, and the information-geometry
  signature — flat reporting wins local signals, nested wins
  global, sparse, or divided signals, crossover measured in the
  tested task family. Ownership-versus-debt slope widening under
  common shocks supported; crossover falsified three times for
  diagnosed measurement reasons, no general ranking claimed.
- **Real-data test**: the registered dwell-by-memory prediction
  on public fund prices was falsified as registered, with the
  shuffled control exceeding the true assignment. The memory
  claim in that domain is withdrawn to simulation-only. The
  audit-lag secondary prediction was not tested and cannot
  rescue it; it is registered as primary in its own family in
  REAL_MEASUREMENT_VALIDATION.md.
- **Study 27, integrated model**: all retained mechanisms
  assembled in one nested radCAD system; 6 of 6 primaries
  confirmed. Memory again did not pay once nested reporting
  carried the signal.
- **Studies 28-100**: 73 integrated variations, 58 confirmed.
  Audit 7/7, contestability 6/6, ownership form 6/6, nested
  global 6/6, switchable upkeep 6/6, Skin 6/6, Spotlight 6/6,
  upstream 6/6, sparse architecture 6/6. Brake conditional,
  3/6, paying only at higher mismatch cost.
- **Withdrawn in the integrated context**: memory benefit
  (0/6 integrated variations) and reflexive positive price
  feedback benefit (0/6, harm growing with feedback strength).
  Neither is carried forward as a programme benefit. See
  INTEGRATED_MODEL.md and FIVE_ORGANS.md for the exact scope of
  each withdrawal; history-dependence of state and the existence
  of price feedback are different claims and are not withdrawn.
- Simulation only throughout, except the one falsified real-data
  test. Magnitudes are calibration properties where ceiling or
  floor saturation applies; ordering and sign are the supported
  content. No real-economy, life, or consciousness result is
  claimed.
- **Next**: real measurement validation, not further tuning.
  Design in REAL_MEASUREMENT_VALIDATION.md — direct bridges,
  forced-mapping predictions, simpler models registered first,
  holdout evaluated once per family, programme-level withdrawal
  term if forced mapping fails at the hand-mapped rate.
  Data pinning and first bridge round are done
  (REAL_MEASUREMENT_DATA_PINNING.md,
  REAL_MEASUREMENT_BRIDGE_RESULTS.md,
  REAL_MEASUREMENT_PREREGISTRATION.md), and the bridge
  computations have been rerun and verified value-by-value:
  Keio selective impairment passes replicate (median r 0.940)
  and Time0-control checks; SEC filing lag is measurable
  form-conditioned (median 42 days); the in-quarter correction
  flag fails (1 of 7,009), so correction was linked across
  quarters in Study 101.
- **Study 101, SEC cross-quarter correction linkage**
  (EMPIRICAL_RESULTS_101.md): 12,391 original filings,
  amendments linked by registrant and period over 730 days.
  Linkage bridge passes (2.82 percent amended against 1.662
  percent shuffled; correction latency median 97 days).
  Primary narrow pass: audit lag improves held-out correction
  prediction by +0.0221 AUC, clearing the registered 0.02
  failure term, though the lag coefficient itself does not
  survive multiplicity correction. Defects headline: 46.3
  percent of amendments change no matched numeric value, so
  amendment is not numeric correction at short latency; the
  share-changed operationalisation is the registered next
  step on fresh quarters. Watcher latency is measurable;
  gap size is not yet measured by the registered measure.
- **Study 102, nested reporting geometry on real mortgage
  records** (EMPIRICAL_RESULTS_102.md): partial. The
  registered crossover contrast passed (+0.0326 AUC,
  Holm-adjusted p = 0.0023): nested reporting wins where
  signal is global, flat wins where local — first real-data
  support for the geometry signature, ranking only. The
  global nested advantage and the shuffled-grouping contrast
  did not pass their registered terms, one because the
  permutation count set a p-value floor above the family
  threshold — a registration design error, owned in the
  report; nested calibration was worse. Retest needs a fresh
  year or states, at least 1,000 permutations, and a
  registered calibration term.
- **Study 103, organ quantities and selective-impairment
  holdout** (EMPIRICAL_RESULTS_103.md): unit-level datasets
  pinned for Spotlight allocation and memory priming; no
  downloadable dataset met the registered standard for Skin
  influx, Brake gain and delay, or Watcher latency at that
  point (better-data round below later found direct Skin,
  Spotlight, Watcher and Memory assays; Brake remains
  pinned but unmeasured). Stress selective impairment passed
  above the registered size (+0.303 correlation improvement);
  source-switch selective impairment failed its term (+0.034
  against a 0.05 floor). No fitness variable has been
  renamed as an organ, and nothing in Studies 101-103
  rescues the withdrawn memory or reflexive benefit claims
  or the falsified dwell-by-memory result.
  Payment contingency has a bridge-level dataset with
  fixed-rent, share and own-cultivation arms and realised
  output (one region passes the bridge, another fails it; no
  pooling), observational only. Contestability has a
  unit-level proceedings source with a by-rule no-appeal
  control, but capture is a proxy contrast, not observed,
  and no prediction result is claimed.
- **Better-data gates, 15 December evening.** Bridge results
  and the prediction-stage preregistration are in
  REAL_MEASUREMENT_BETTER_DATA.md and
  REAL_MEASUREMENT_BETTER_DATA_PREREGISTRATION.md (Holm
  correction within family at alpha 0.01, holdout evaluated
  once, no outcome run before its family gate passes).
  Contestability: the primary EOIR archive route returned
  HTTP 401/403 from the working machine on re-attempt, so
  primary re-pull and row-count reconciliation against the
  mirror extract are not yet done and that family does not
  run; representation is present in the mirror schema
  (representatives table, case-level join, attorney type and
  level, E-27/E-28 dates) and is to be extracted with
  charges and applications once reconciliation passes.
  Payment contingency: the cultivation input module merges
  onto 99.9 percent of semi-arid-tropics units and 100
  percent of leased-in units (2,057 of 2,057); village is
  known for 95.6 percent of units, the unmatched share
  concentrated in 2009; same-subplot switching is thin
  (64 household-plots ever under both fixed-rent and share,
  60 fixed-to-share or share-to-fixed transitions), so plot
  fixed effects are not the identification route. East India
  remains excluded in advance. Brake: Edinburgh DataShare
  bitstream and REST routes still close without response or
  return 404, and the Dryad chemotaxis archive (CC0) returns
  403 on its public file-stream route and requires a bearer
  token on its API download route, so Brake gain and delay
  remain pinned but unmeasured; no number is claimed and no
  access control was bypassed. Skin, Spotlight, Watcher and
  Memory bridges stand as reported. No holdout outcome in
  any family is reported in this status.

## Empirical update: 16 December 2026 (Gate 1, Memory, completions)

Supersedes the “next” items above where they conflict. Full records:
`EMPIRICAL_RESULTS_GATE1_HOLDOUT.md`, `EMPIRICAL_RESULTS_MEMORY_DWELL.md`,
`EMPIRICAL_RESULTS_COMPLETIONS.md` (this repo); evidence and scripts in
`supermaxlol/eoir-data`.

- **Gate 1 contestability: tested once, falsified in domain.**
  Hybrid (a)+(b) gate decision recorded outcome-blind
  (`REAL_MEASUREMENT_GATE1_DECISION.json`): primary October archive
  obtained via host-accepted US-runner route (whole hash
  `e43dd93f…`, bridge drift vs September +36 proceedings / +146 appeals)
  plus September archived-original exact reconciliation.
  Holdout reconstructed from the fixed specification, frozen and
  hashed pre-outcome (`REAL_MEASUREMENT_GATE1_HOLDOUT_RECONSTRUCTION.md`
  incl. Amendment 1), run once (49622340979): respondent improvement
  +0.000248 log-loss (Holm p = 0.107, fails 0.01; exceeds its
  permutation 95th percentile 0.000134), government specificity arm
  +0.002864 (larger, same direction). Support requires all terms;
  Holm and specificity fail ⇒ falsified in domain.
  Contestability-as-registered does not predict correction beyond
  custody/presence/representation here; claim bounded to simulation.
  Next step per registration: new registration on new data, not
  re-analysis of this holdout. No rescue by secondary.
  Successor update (16 Dec): proposal v0.2 drafted
  (`REAL_MEASUREMENT_GATE1_SUCCESSOR_PROPOSAL.md`, D1–D5 defaults
  proposed, not yet frozen) and November-archive bridge run
  (`REAL_MEASUREMENT_GATE1_SUCCESSOR_BRIDGE.md`): Nov 2026 file
  hashed (`e584ba1f…`), 103 members; respondent decided shares
  for 2020–2024 completions are only 32–57% at snapshot (vs ~100%
  for Gate 1’s 2015–17 cohorts), triggering the proposal’s D3
  censoring flag — successor freeze awaits a recorded choice among
  decided-only + censoring sensitivities / later mature snapshot /
  uniform follow-up window. No successor outcome computed.
  **Successor outcome (16 Dec, after the above was written):**
  decision-maker approved C primary + A sensitivity; registration
  v1.0 frozen and run once (49659315007) on 2020–2022 completions:
  respondent timely-correction improvement −0.000054 (Holm p = 0.781),
  government +0.005417 — **falsified in domain again**
  (`EMPIRICAL_RESULTS_GATE1_SUCCESSOR.md`). Study 107 (LTEE
  calibration, H2 citrate potentiation) registered v1.0 in
  `REAL_MEASUREMENT_LTEE_REGISTRATION.md`; H1 fitness deferred
  pending dataset pin.
- **Memory: calibration closed, bridge measured (dwell replication).**
  Calibration from the article’s own code (Kaiser-2018:
  `gfp = (fluo − 422.8·length_um)·0.1444`; scale verified on deposited
  amplitudes) — `REAL_MEASUREMENT_MEMORY_CALIBRATION.md`.
  Ported lag_200 pipeline validated against the published
  first-exposure distribution (core port n=1,725 vs 1,633,
  short share 0.270 vs ≈0.30, bimodal; touch-exit semantics
  unresolved on deposited coordinates, documented) —
  `REAL_MEASUREMENT_MEMORY_VALIDATION.md`. Successor dwell run
  (frozen + structural Amendment 2 for 20180206 prefix protocol):
  primed short-lag share 0.97 (6h) → 0.98 (8h) → 0.93–0.95 (12h) →
  0.756 (16h) → 0.39 (20h) / 0.42 (24h) vs never-primed control
  0.267; Spearman dwell-vs-median-lag ρ = 0.963, exact permutation
  p = 0.0048 (7 experiments; frozen 6-experiment run ρ = 0.939,
  p = 0.0167); primed–control short-share difference +0.504
  (descriptive, single control experiment). Bridge measured;
  withdrawn memory-benefit claim unchanged.
- **Completions (Study 106 §6(3)):** Mori EV2/EV3 labels applied —
  EV9 named classes strongly structured (within-L1 median 0.177 vs
  between 0.418; label-permutation p = 0/2000; EQ353 replicates
  tightest at 0.114); EV8 replicated-class pairs among the closest
  distances in file. Granados replicates file obtained
  (ds/2214 `fig2_stress_type_replicates.json`): publisher
  nucLocNorm median peaks rep1 14.68 / rep2 15.08 (consistent;
  n = 2 replicates, descriptive), and Study 106’s derived peak
  reproduced exactly (1.6122 vs 1.612). `EMPIRICAL_RESULTS_COMPLETIONS.md`.
- **Study 107 LTEE calibration (H2 citrate, run once):** step-vs-constant
  BIC mixed at 17 total mutants (Exp1 +1.2, Exp2 −5.7, Exp3 +10.5;
  all mutants from ≥20,000-generation clones, zero before breakpoints)
  — directionally consistent with potentiation, not decisive under
  penalisation (`EMPIRICAL_RESULTS_LTEE_CITRATE.md`). H1 fitness
  trajectory (Dryad pin obtained via API token, file committed to
  execution repo): power-law out-of-sample RMSE 0.0475 vs exponential
  saturation 0.1418 on grand mean (fit ≤20k generations, validated
  >20k) — primary criterion met; per-population split 6 power / 5 exp
  (`EMPIRICAL_RESULTS_LTEE_FITNESS.md`). H3 convergence (genome
  diffs @ pinned Barrick commit, latest clones/population):
  S = 7,754 vs length-weighted null p95 = 7,049, p = 0/10,000
  (*nadR/iclR/pykF* hit in 12/12 populations) —
  `EMPIRICAL_RESULTS_LTEE_CONVERGENCE.md`. H4 mutator dynamics:
  repair-gene hits in 6/6 Mutator.Ever populations, pooled
  accumulation ratio post/pre onset 5.73× —
  `EMPIRICAL_RESULTS_LTEE_MUTATOR.md`. H5 AllHands extension
  (2016 common-competitor assays): power-law ratio RMSE 0.027 vs
  saturation 0.039 for 40→60k growth (fit ≤20k) —
  `EMPIRICAL_RESULTS_LTEE_ALLHANDS.md`. H6 mutator epoch slopes:
  pooled mutator accumulation peaks E2 (0.036/gen) then declines
  (E4 0.027) vs non-mutator ~0.0015–0.0025; Ara−2 collapses to
  baseline by 40–50k, late-onset Ara−1/Ara−3 still rising —
  `EMPIRICAL_RESULTS_LTEE_MUTATOR_SLOPES.md`. H7 allele tracking:
  first-hit mutator alleles fixed in Ara+3/Ara−2/Ara−4 despite slope
  declines (within-lineage compensation signature), lost/replaced
  in Ara+6/Ara−1, late *mutS* sweep in Ara−3 —
  `EMPIRICAL_RESULTS_LTEE_MUTATOR_ALLELES.md`. H8 population
  trajectories (Good et al. 2017): drivers sweep/fix with dated
  crossings (*mutS* Ara+3 by 3,000; *dnaQ* Ara+6 at 21,000;
  *mutS* Ara−3 at 35,000), Ara−1 stays polymorphic, Ara−2 row
  collapses after ~41k (encoding-discordant with clones, flagged)
  — `EMPIRICAL_RESULTS_LTEE_MUTATOR_TRAJECTORIES.md`. H9
  population-level convergence (Good et al. trajectories, ≥50%
  gene sets): S=13,817 vs length-weighted null p95=12,752,
  p=0/10,000; *pykF/nadR/iclR* again in 12/12 —
  `EMPIRICAL_RESULTS_LTEE_POP_CONVERGENCE.md`. Study 108 (T1)
  memory-timescale sweep (simulation): registered inverted-U
  **passes** — hidden-arm memory benefit −0.180 (D=2) rising to
  +0.213 (D=1000), zero between D=10–25; observable arm ≤0
  throughout — `EMPIRICAL_RESULTS_MEMORY_TIMESCALE.md`
  (preregistration `PREREGISTRATION_MEMORY_TIMESCALE.md`). LTEE H10
  (T2) antimutator candidates: primary **not supported** — recurrent
  post-peak acquisition S=337 vs null mean 375.9 (p=0.9931) in
  Ara+3/Ara−2/Ara−4; no loci nominated —
  `EMPIRICAL_RESULTS_LTEE_ANTIMUTATOR_CANDIDATES.md`. T3 dwell-kink
  derivation: dilution predictor (pre-switch frames only, train-fit)
  held-out AUC 0.831 vs hours-only 0.829 (C2 margin +0.003, reported
  as a tie), MAE 0.092, \(N_{50}\approx1.3\) molecules —
  `EMPIRICAL_RESULTS_MEMORY_KINK.md`
  (preregistration `PREREGISTRATION_MEMORY_KINK.md`).
- **Still blocked, unchanged:** Brake prediction (needs recovery-outcome
  dataset; stop rule after two attempts), Skin (tolC ≥3 replicates),
  Watcher unit-level (needs lineage-structured deposit; archive
  obtained, structure fails). Payment remains closed-failed in-domain.
- Study 109 (T6) two-timescale memory extension: **verdict FAIL as
  registered** — frozen dual-rate EMA loses to single EMA at D=50/100
  (net and gross); stale-tail/redundancy controls pass —
  `EMPIRICAL_RESULTS_MEMORY_TWORATE.md`. Study 110 (T7) adaptive-weight
  dual: **verdict FAIL** — expert weighting loses to single at
  D=100/250 (and to fixeddual there); fixed-environment dual-rate line
  closed after 109–110 — `EMPIRICAL_RESULTS_MEMORY_ADAPTIVE.md`.
  Study 111 (T8) mixed-timescale: **verdict FAIL** — adaptdual trails
  single/fixeddual even in mixed fast/slow episodes (block wins/losses
  cancel); dual-EMA line closed after 109–111 —
  `EMPIRICAL_RESULTS_MEMORY_MIXED.md`.
- **Failure investigation:** `DIAGNOSTIC_ALL_FAILURES.md` — all
  twelve registered failures root-caused (wrong-level attribution,
  redundancy/timescale mismatch, uncounted costs, power floors,
  one registration-arithmetic error), with `DIAGNOSTIC_DUAL_FAILURE.md`
  for the Studies 109–111 decomposition. Exploratory; no verdicts changed.
- **Batch-12 root-cause follow-ups done:** `EMPIRICAL_RESULTS_BATCH12.md`
  — F1 PASS (degeneracy), F10 PASS (citrate permutation p=0.0017),
  F11 PASS (sweep timing p=0.0001); F2/F3/F4/F12 registered fails with
  refined root causes; F5/F6/F7 designs frozen, runs deferred
  pending data triggers (F8/F9 since run — see F9 bullet below).
  Registration `PREREGISTRATION_BATCH12.md`.
- **EOIR direction Tier-B bridge done:** 2023 cohort corrected-within-3y
  counts respondent 971 / government 1,059 (`REAL_MEASUREMENT_GATE1_DIRECTION_BRIDGE.md`,
  run 49678410265) — underpowered standalone at Gate-1 scales;
  confirmatory direction deferred to multi-cohort next-edition
  registration; Tier A exploratory direction is the recommended
  effect-sizing step. No direction outcomes computed.
- **Direction Tier-A exploratory done:** remand-vs-sustain coding is
  degenerate (respondent corrected: 2,339 remand-type vs 3 sustain;
  government 1,542 vs 67) — `REAL_MEASUREMENT_GATE1_DIRECTION_EXPLORATORY.md`.
  Multi-cohort confirmatory direction registration must not reuse this
  coding; needs new dictionary work (e.g. post-remand relief linkage)
  before touching next-edition outcomes. Labelled exploratory; no
  confirmatory claim.
- **Post-remand linkage bridge done:** IDNCASE linkage feasible —
  respondent remands 2,124/2,339 linked (median 103d; subsequent
  adverse 903 / favourable 634 / other-pending 587), government
  1,314/1,542 (226d; favourable 906). Counts only, no model
  (`REAL_MEASUREMENT_POSTREMAND_BRIDGE.md`, run 49687612046).
  Future confirmatory direction registration needs frozen
  censoring rule for blank/other subsequent codes; coding must
  not be tuned to bridge shares.
- **F8 HMDA replication done — PARTIAL, strong form not supported:**
  NH/ID 2024→2025, 5,000 shuffles, run 49683532309. Crossover
  +0.0129 (Holm 0.0013, below 0.02 floor; 104 was +0.0528), global
  +0.0082 (Holm 0.025, below 0.01 floor), calibration ≈0 (fail),
  local + shuffled-grouping pass. Direction replicates at ~¼ size;
  reconstruction caveat declared. `EMPIRICAL_RESULTS_HMDA_F8.md`.
  Added 25 December 2026: with whole lenders and counties redrawn,
  the drop from 104 cannot be told from chance. `replication/mortgage-grouped-check/RESULTS.md`.
- **Blocked gates reopened at Tier-R (owner decision 2026-12-16,
  option 3 = relax):** original checklists unchanged for
  confirmatory claims; new registrations measure named adjacent
  quantities on partial deposits (`PREREGISTRATION_RELAXED_GATES.md`,
  amendment in `MECHANISM_EXPANSION.md` §3). Substrates verified:
  Watcher-R — Jaramillo-Riveri 2022 GitLab matrices (commit
  `53b99e6…`, author BACMMAN lineages; 179 GB raw images not used);
  Skin-R — Holden 2023 Fig. 3 relative-accumulation ratios
  (bridge-gated on tolC point + double digitization); Brake-R —
  Clausznitzer 2010 Fig. 1 FRET amplitudes (bridge-gated double
  digitization). Tier-R = reproduction bridges only; original
  prediction gates stay closed.
- **W-R Tier-R done — reproduction PASS** (run 49690855405):
  deposited SOS matrices reproduce growth-ordered switching rates
  (α Gluaa 0.0300 > Glu 0.0209 > Gly 0.0145 /h, CI-separated; WT
  ~10× lower; sweep 10–20 holds) — `EMPIRICAL_RESULTS_TIER_R.md`.
  **S-R bridge FAILURE** (run 49692977320): red-channel double
  extraction disagreed 0.82–1.51 vs ±0.02 tolerance — no verdict
  licensed, no rescue rerun on Fig. S2; corrected protocol only
  via fresh S-R2 on Wang-Kan Fig. S3. **S-R2 PASS** (run
  49695463644, after 3 disclosed error-only dispatches):
  ΔacrB fold 0.4696 vs >0.25 floor (published ≈0.47), WT ≈0,
  agreements ≤0.020 — `EMPIRICAL_RESULTS_TIER_R.md`. **B-R2 FAIL**
  (run 49698774815: tracks 4/4, agreement pass, but median ratio
  1.348 on n=2 pairs vs <1 criterion) — B-R line closed per
  one-rerun amendment. Tier-R complete: W-R/S-R2 pass,
  S-R/B-R bridge failures, B-R2 reproduction failure; original
  gates stay closed.
- **Omni archive 21 + Part XVII:** three pasted essays (three-body
  reflexivity levels; Aharonov–Bohm gauge; geometric tensor
  pricing) extracted to `sources/omni/` with unverified-claims
  flags, mapped intuition-only in Part XVII of the canonical
  Full Formula doc (§§38–40: coupled/reflexive/recursive levels,
  representation-vs-invariant, pricing monotones vs viability
  predecessor). Playwright data hunt (2026-12-16) confirmed:
  F5 still no panel; F6/F7 next edition not yet released
  (fileshare 520); Brake raw FRET deposit exists (Moore 2024
  Dryad, login-walled, no recovery outcome — checklist still
  fails); Skin no paired-trace deposit; Watcher no new SOS
  lineage deposit.
- **Mechanism expansion:** `MECHANISM_EXPANSION.md` — EOIR direction
  can use older data in tiers (2023 cohort Tier B confirmatory-
  eligible after counts bridge; 2020–22 Tier A exploratory only);
  non-EMA memory menu (Bayesian filter first); blocked-gate dataset
  checklists expanded. Data search: F9 proteome FOUND (PRIDE
  PXD000498), F8 HMDA bucket located (keys pending), F5 no new
  panel. Omni transcripts archived (18) in
  `five-organ-theory/sources/omni/` with reread-at-compaction index.
- **F9 proteome replication done — FAIL at registered size:**
  Schmidt 2016 (PXD000498) Table S6, 2,057 proteins × 11 carbon
  units, run 49684766237. Delta +0.0020 [+0.0009, +0.0030],
  permutation p = 0.0005 (floor) vs 0.034 floor: real, ~17× too
  small; competitor r ≈ 0.97 leaves no headroom (ceiling artefact
  of correlation-difference scale). `EMPIRICAL_RESULTS_F9.md`;
  no re-flooring on this substrate.
- **Study 112 Bayes bound done:** exact HMM filter vs fixed EMA,
  run 49685815056 — B1 true / B2 false (gap +0.0045 gross at D=100
  < 0.010 floor; ≤+0.012 at all D≥50). Non-EMA filter search closed
  (menu items 1–3); single EMA unbeaten where memory pays.
  `PREREGISTRATION_MEMORY_BAYES.md`, synthesis §2.7.
- **Synthesis drafted:** `EMPIRICAL_SYNTHESIS.md` — consolidated
  scorecard (Studies 1–108), failure-mode taxonomy, non-claims,
  provenance. No new analysis.
- **Task queue set up:** `TASKS.md` — T1 memory-timescale simulation
  DONE (inverted-U pass, see above), T2 LTEE antimutator candidates
  DONE (primary not supported, see above), T3 dwell-kink DONE
  (pass, C2 margin +0.003, see above)
  derivation, T4 Lean recount/README fix (gated on lane idle), T5
  synthesis manuscript; blocked items carry their reopen conditions.

## Shehzad Equation completion plan: honest status

Step by step, as of 15 December 2026. No step is closed.

1. **State, rights-bundle, endogenous rules — PARTIAL / OPEN.**
   Canonical state assembled in draft (stage 1317). Ownership is
   still scalar shares, not a rights-bundle of use, control,
   income, transfer, and liability. Rules R still enter largely as
   parameters; their transition is not derived.
2. **Joint Γ — OPEN.** Household, firm, supplier, and governance
   actions are derived in pieces, not jointly on one shared
   canonical state.
3. **Transition T, assembled ESC — PARTIAL.** ESC recognition,
   claims, and settlement machinery exist in parts, with interface
   hypotheses between parts. T is not yet one assembled map on
   the joint state.
4. **Kernel non-empty, boundary characterised (1331) — PARTIAL.**
   Kernel construction in draft: kernel equals union of good sets
   equals greatest fixed point; whole-domain successor closure is
   false and the kernel is a strict subset of the domain, with an
   explicit counterexample (stage 1324). Non-emptiness for the
   joint system, with boundary characterised in full, is open.
   Stage 1331 is drafted separate, not integrated, not released.
5. **Regime kernel comparison — PARTIAL.** An economic
   instantiation draft, compiled clean standalone, proves a
   kernel regime-inclusion comparison and a contestability
   instance on the abstract skeleton, with bridge hypotheses
   supplied. No kernel comparison across interest-free,
   debt-based, and wage-based regimes on the joint economy has
   been proved. Existing negatives stand: ownership does not
   insure wage risk by itself, and there is no general ranking of
   ownership versus debt.
6. **OWRV instantiation and ablation — PARTIAL.** An
   instantiation draft, compiled clean standalone, maps the five
   organs onto state, actions, transition, and viability legs
   and proves conditional ablation kernel shrinkage across all
   32 configurations, with the unconditional claim refuted. The
   companion library is not yet instantiated on the joint
   economy. Simulation studies 1–16 are run (above) and
   falsified five-separate necessity; merged/sparse beats five
   separate. Exactly five is not established; universal
   necessity is formally refuted in the companion library.
7. **Empirical — SIMULATION RUN, REAL MEASUREMENT UNDER WAY.**
   Studies 1-100 run and reported with falsifications; integrated
   memory-benefit and reflexive-benefit claims withdrawn; Brake
   conditional. The first registered real-data prediction
   (dwell-by-memory) was falsified as registered. Real
   measurement validation is designed in
   REAL_MEASUREMENT_VALIDATION.md; bridge round verified,
   Study 101 narrow pass with defects, Study 102 partial,
   Study 103 mixed, better-data bridges in place with gates
   before any holdout outcome (primary-source reconciliation
   for contestability, Brake download). This remains the
   longest pole. *(16 Dec update above supersedes the gate
   status: Gate 1 holdout run once and falsified in domain;
   Memory bridge measured incl. dwell; Brake/Skin/Watcher
   prediction gates remain blocked as recorded there.)*
8. **Publication gates — NOT PASSED.** Continuous integration on
   `closure-1060` is not yet green (head `179a140` fixing the
   four downstream files 1244, 1249, 1269, 1287; verdict
   pending; 139 of 270 stages verified clean in the stage
   compile snapshot).
   Stages 1291–1316 are drafted, audited, and ready but not
   integrated. Stages 1317–1416 are all drafted full-depth,
   separate, PARTIAL, none integrated. Draft-CI lanes a–h are
   still catching errors (413 own errors fixed in round 1,
   residual round 2 fixed, several lanes still failing or
   base-blocked). Nothing new has been published as a release;
   the published main line remains v2.30. Citation metadata
   (CITATION DOI choice) remains pending the author's
   confirmation; none is invented here.

## Coordination: single-owner working

A supervisor check on 15 December 2026 found the main risk was
duplication, not looping: several full-programme work lanes were
running at once, risking concurrent edits, duplicate pushes and
status documents overwriting each other. The correction, now in
force: one owner for the formal programme (integration verdict,
fix only the exposed layer, audit before push, resync lanes,
then unknown stages), one owner for real-measurement gates and
holdouts, no new studies from superseded lanes, and one status
writer at a time with the remote version checked before any
documentation push. The earlier local loop at stage 1242 is
cleared; recent error movement is rotation downstream as each
layer unblocks the next. Detailed status is reported at each
verdict with clean, failing, blocked and unknown counts, and
rotation is distinguished from looping on evidence, not asserted.

## Distance to goal, plainly

Architecture roughly seventy percent mapped. Formal core roughly
half closed. Empirical validation in single digits. The formula is
visible; proving it jointly and testing it against reality is most
of what remains.

## The Shehzad Equation in Lean

[Formula.lean](Formula.lean) in this repository formalises the
Shehzad Equation — the whole formula together as one standalone core-Lean file: kernel theory,
counterexample, NEGATIVE and witness included, compiled and
axiom-audited. It is the abstract formula, PARTIAL as labelled in its
header; it does not close the joint economic model listed above.
