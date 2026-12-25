# Roadmap

Sequence matters. No automatic extension: each block starts when the
previous gate passes, not when drafting gets ahead of verification.
Drafting ahead is allowed; integration and publication are gated.

## Now

This file does not carry current counts. It does not carry current build state. Both change as work lands.

For current counts and build state, read the linked repository README files. The economics programme is [Lean-verified-equilibrium-existence-for-interest-free-ownership-economies](https://github.com/supermaxlol/Lean-verified-equilibrium-existence-for-interest-free-ownership-economies/blob/main/README.md). The viability programme is [cybernetics](https://github.com/supermaxlol/cybernetics/blob/main/README.md).

The economics repository proves its results within the stated model class. It does not prove that every real economy fits that class.

[Formula.lean](Formula.lean) takes Gamma and T as given. Its status is PARTIAL. Joint derivation on one shared economic state remains open.

Publish only after the gates pass. Tell readers only when a release is actually out.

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
8. **Publication gates.** Build green. Manifest and axiom log in sync. Release checks passing. Then publish. Current state lives in the linked repository README files. Nothing is announced as published before it is out. No milestone is called closed before review and release.

## Closure programme 1317–1366

Historical milestone order. Current integration state lives in the economics repository README.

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

A small complete model. Two sectors. Two owners. State, derived actions,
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

Intermediate recorded roadmaps are planning baseline. They are not current status. Current status lives in the linked repository README files and in [STATUS.md](STATUS.md).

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
