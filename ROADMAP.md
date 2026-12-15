# Roadmap

Sequence matters. No automatic extension: each block starts when the
previous gate passes, not when drafting gets ahead of verification.
Drafting ahead is allowed; integration and publication are gated.

## Now: stabilise and publish

1. Continuous integration to green on the development branch:
   fetch verdict, fix per file in parallel, audit before every push,
   resync parallel test lanes, repeat. Verify lane verdicts are real
   code errors, not infrastructure, before trusting them. As of
   15 December 2026, evening Dhaka: `closure-1060` head
   `179a140` fixes the four failing integrated stages 1244,
   1249, 1269 and 1287 (31 error lines at the previous head
   `d754b78`); its verdict is pending and it is not counted as
   green. Stage compile snapshot (STAGE_COMPILE_STATUS.md, 270
   stages 1147-1416): 139 verified clean, 14 failing with
   own-module errors, 62 blocked behind a dependency, 2 blocked
   by an import duplicate, 51 with no lane verdict, 1 changed
   after its clean verdict, 1 documentation-only. Fixing the
   four integrated stages is the highest-leverage step: it
   unblocks 32 integrated stages behind them. Draft-CI lanes
   a–h are catching draft errors before integration: 413 own
   errors fixed in round 1, residual round-2 errors fixed, lanes
   resynced across 19 heads, several lanes still failing or
   base-blocked (SetValuedGND duplicate deduplication prepared at
   `9325a70`, not pushed, carrying the KnifeGeneral fix). The
   batch-d / test-4 main lane has been green at times; that
   verdict covers only its batch.
2. Integrate stages 1291–1316 in order once the base is green
   (one stage is documentation only), compile, fix to error-free.
3. Publish: manifest and axiom-log synchronisation from a full build
   log, documentation refresh, release notes with every strengthened
   hypothesis and restated statement listed, release checks passing,
   then release. Tell readers only when it is actually out.

## Shehzad Equation completion plan

The equation is complete only when every step below is closed in
order, with its gate passed. Drafting ahead is allowed; a step is
not closed by a draft, and later steps do not substitute for
earlier ones.

1. **State, rights-bundle, endogenous rules.** One canonical state
   carrying ownership as a rights-bundle — use, control, income,
   transfer, and liability rights, not scalar shares — and rules
   R whose own transition is derived inside the system, not
   supplied as parameters. Gate: state, bundle, and rule transition
   defined on one shared object, with a non-vacuity witness and a
   negative result showing what the bundle excludes.
2. **Joint Γ.** Household, firm, supplier, and governance actions
   derived jointly on that canonical state, not in pieces with
   interface hypotheses between them. Gate: one joint action
   correspondence, with optimality and clearing binding on the
   same state.
3. **Transition T, assembled ESC.** The full transition assembled
   from the joint actions, with ESC recognition, claims, and
   settlement composed into T rather than proved as separate
   machinery. Gate: T is a single defined map on the canonical
   state; every ESC interface hypothesis is either discharged or
   listed as an explicit assumption.
4. **Kernel non-empty, boundary characterised (1331).** The
   viability kernel of the joint system proved non-empty, its
   boundary characterised, and the infinite reproducing economy
   closed at stage 1331, the primary target and release point.
   Gate: non-emptiness by an exhibited reproducing trajectory,
   boundary by explicit counterexamples outside it; whole-domain
   closure is already known false and is not claimed.
5. **Regime kernel comparison.** Kernels compared across regimes
   — interest-free productive ownership against debt-based and
   wage-based arrangements — on the same state and transition
   discipline. Gate: inclusions, separations, or incomparability
   proved as stated; no general ranking is claimed unless proved,
   and existing negative results on ownership versus debt stand
   until superseded by proof.
6. **OWRV instantiation and ablation.** The companion open-world
   recursive viability library instantiated on this economy, and
   the five-organ ablation run: 32 configurations plus alternative
   architectures. Gate: instantiation compiles against the joint
   model, ablation results reported whichever way they fall;
   exactly five organs is a hypothesis to test, not a premise.
7. **Empirical.** Calibration and identification limits stated as
   results, and one discriminating institutional prediction,
   stated before looking at the data, tested against real
   arrangements and compared with simpler models. Gate: the
   prediction is pre-registered in the repository, the test is
   reproducible, and failures are kept on record.
8. **Publication gates.** Continuous integration green on the
   development branch; stages 1291–1316 integrated in order and
   error-free; closure programme integrated in milestone order to
   1331 and beyond; manifest and axiom-log synchronisation from a
   full build log; release checks passing; then publish. Gate:
   nothing is announced as published before it is out, and no
   milestone is called closed before review and release.

## Closure programme 1317–1366

Drafted separate; integration only on the author's word, in
milestone order:

- 1317–1321 deterministic endogenous core: canonical state,
  household and firm optimality binding, factor-price clearing,
  deterministic equilibrium.
- 1322–1326 domain and existence: admissible domain, viability
  bounds, whole-domain successor closure (kernel), correspondence
  regularity, finite-horizon existence. Stopping point 1326.
- 1327–1331 infinite reproduction: uniform bounds, intertemporal
  budget and transversality, claim valuation, stationary
  convergence, infinite reproducing economy. **1331 is the primary
  target and release point.**
- 1332–1336 stochastic closure.
- 1337–1341 governance closure.
- 1342–1346 ESC closure. Stopping point 1346.
- 1347–1351 general productive network.
- 1352–1356 distribution and welfare.
- 1357–1361 robustness and empirical interface.
- 1362–1366 architecture and release. Stopping point 1366.

## Two-sector two-owner sprint

After stabilisation and the 1291–1316 publication: a small complete
model — two sectors, two owners — where state, derived actions,
transition, kernel, and capture can all be exhibited jointly with
numbers. The sprint is the discriminating test of whether the pieces
compose. Design exists; construction has not started.

## TEER programme 1467–1566

Recorded as planning baseline, not started. Milestones: ontology;
physical reproduction; ownership; ESC claims; coordination;
financial closure; institutional reproduction; viability and P8 as
the principal milestone; generality; validation and release. Gates
at 1476, 1496, 1516, 1536, 1546, 1566. Rules: reuse before
rebuilding; supplied-versus-derived tables; preserve negatives;
separate formal proof, simulation, and empirical work; every
milestone independently publishable.

Intermediate recorded roadmaps — general production, human economy,
monetary system, ownership finance, decentralised coordination,
macro and crises, public and ecological, international, empirical,
implementation (1367–1416); post-wage branch with primary stopping
point at its transition milestone (1417–1466) — are planning
baseline in the same sense. Drafting ahead of the sequence was
authorised on 15 December 2026, and as of 16:30 Dhaka that day
stages **1317–1416 are all drafted at full depth**, held separate
and labelled PARTIAL (1391–1416 completed that day), run through
draft-CI lanes a–h to catch errors; **none of 1317 onwards is
integrated**, and stages 1291–1316 remain audited, ready, and
separate until the base is green. Nothing new has been published;
the CITATION DOI choice remains pending. Drafting ahead changes
nothing about integration or publication gates.

## Empirical track, in parallel

- Design: EMPIRICAL.md — theorem, bridge, and prediction separated;
  capacities measured directly, not hand-mapped; switchable upkeep;
  forced-mapping tests; simpler models first.
- Done, simulation only: Studies 1-100. Mechanism isolation,
  nested-layer geometry with a measured flat-to-nested crossover
  in the tested task family, ownership-versus-debt slope under
  common shocks, and 73 integrated variations (58 confirmed).
  Retained: audit, boundary, spotlight, switchable upkeep, sparse
  architecture, upstream redesign, contestability, payment
  contingency interaction, nested reporting for global signals.
  Conditional: Brake, paying only at higher mismatch cost.
- Withdrawn in the integrated context: memory benefit (0/6) and
  reflexive positive price feedback benefit (0/6). Neither is
  carried forward. The first registered real-data prediction,
  dwell-by-memory on public fund prices, was falsified as
  registered and stands.
- Real measurement validation per
  REAL_MEASUREMENT_VALIDATION.md is under way — two tracks,
  controlled biological bridges and institutional records;
  direct measurement in stated units; forced-mapping
  predictions with negative and shuffled controls; simpler
  models registered first; holdout evaluated once per primary
  family; falsification and programme-level withdrawal terms
  stated before data. Further simulation tuning is not the
  next step.
- Studies 101-103 (real records, pre-registered, multiplicity
  controlled): Study 101 audit lag predicts later correction,
  narrow pass with defects (amendment is mostly non-numeric at
  short latency; share-changed gap measure registered next on
  fresh quarters). Study 102 nested-versus-flat reporting
  crossover on mortgage records, partial (crossover passed,
  global and shuffled terms did not; retest on fresh data with
  at least 1,000 permutations and a calibration term). Study
  103 stress selective impairment passed, source-switch failed
  its term, Spotlight and memory-priming datasets pinned.
- Better-data bridges (REAL_MEASUREMENT_BETTER_DATA.md):
  contestability unit proceedings with a by-rule no-appeal
  control, payment contingency with fixed-rent, share and own
  arms plus realised output, direct Skin, Spotlight, Watcher
  and Memory assays; Brake pinned but unmeasured. Gates before
  any holdout outcome: primary-source re-pull and reconciliation
  plus representation extraction for contestability, input
  merge and matched-mean estimand for payment contingency,
  Brake download and bridge pass. No family runs before its
  gate passes, and no outcome is reported before it is run.
- Calibration and identification limits stated as results, not
  footnotes: what the data cannot distinguish is part of the theory.

## Gates that do not move

Honest labels. Non-vacuity witness for every main result. Negative
result in every stage. Audit system run before every push. Publish
only after green build, axiom audit, and release check. Milestones
closed only after review and release. Single-owner coordination:
one owner per workstream, one status writer at a time, remote
version checked before documentation pushes, superseded lanes
stood down rather than left running — duplication, not looping,
was the supervisor finding of 15 December 2026.
