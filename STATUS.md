# Status: Proved, Partial, Open

Honest accounting as of 15 December 2026, 16:30 Dhaka. Architecture mapped;
derivation incomplete; evidence thin. Read this before citing
anything else in the repository.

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
  (`closure-1060`) is not yet green.** Head `49b4c97` failed with
  21 errors across 2 files — ComputeMarketClearingMap (6) and
  VotingRulesOnMenu (14); Governance has cleared. That is down
  from 43 errors at `efcbcaf`. A fix is in progress in another
  lane. Fix rounds rotate through files as earlier errors
  unblock downstream modules.
- **Draft-CI lanes a–h are catching draft errors before
  integration.** Round 1 fixed 413 of the drafts' own errors;
  the residual round-2 errors are also fixed. The lanes have
  been resynced across 19 heads. Several lanes are still failing
  or base-blocked: a SetValuedGND duplicate deduplication is
  prepared at `9325a70` but **not pushed**, and it also carries
  the KnifeGeneral fix. The batch-d / test-4 main lane has been
  green at times; that verdict covers only its batch.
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
- **Five-organ ablation**: simulation studies 1–16 have been run
  (below). Necessity of five separate capacities was falsified;
  a merged/sparse architecture beats five separate organs.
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
claims separated; capacities to be measured directly rather than
hand-mapped; switchable upkeep; forced-mapping tests; simpler
models stated first. The earlier real-system tests failed largely
through hand-mapped capacities and a fixed-upkeep assumption the
data refuted.

- **Study 1** (EMPIRICAL_RESULTS.md): pre-registered
  32-configuration ablation, 8 environments, 400 paired seeds,
  alternative architectures, switchable versus fixed upkeep.
  Full five survival 0.983. Leave-one-out: Brake, Skin, and
  Spotlight positive; Watcher carried regret, not survival;
  removing Memory helped under delay. A merged memory-watcher
  beat the full five. Necessity of five separate capacities
  falsified at simulation level; ceiling effects reported, no
  retuning after the run.
- **Study 2** (EMPIRICAL_RESULTS_2.md): harder hostile
  composites, tighter budget, 600 paired seeds. Full five
  survival 0.152, with the budget overshot into the floor in
  five of six composites, reported as a design defect. Best cell
  was Skin plus Brake only. Switchable upkeep strongly
  supported. Necessity of five separate capacities falsified
  again; necessity is regime-relative, universality not claimed.
- **Studies 3–16**: run since, simulation only, completing the
  first sixteen studies. Verdicts across studies 1–16: Brake
  and Skin are load-bearing; Memory is harmful except in
  constant/identity form; a merged/sparse architecture beats
  five separate organs; switchable upkeep is supported;
  forced-mapping tests pass 4/5 against hand-mapped 0/5;
  capture shrinks the viability kernel; upstream redesign
  beats downstream willpower; audit repairs detachment.
- Simulation only. No real-system results are claimed from any
  of studies 1–16. Next: measurement validation on real
  systems, with directly measured capacities.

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
7. **Empirical — SIMULATION RUN, REAL DATA AHEAD.** Studies 1–16
   run and reported with falsifications, simulation only.
   Measurement validation on real systems is next; calibration,
   identification, and one discriminating prediction tested
   against real data and beating simpler models are still ahead.
   This is the longest pole.
8. **Publication gates — NOT PASSED.** Continuous integration on
   `closure-1060` is not yet green (head `49b4c97`, 21 errors
   across 2 files, down from 43 at `efcbcaf`; fix in progress).
   Stages 1291–1316 are drafted, audited, and ready but not
   integrated. Stages 1317–1416 are all drafted full-depth,
   separate, PARTIAL, none integrated. Draft-CI lanes a–h are
   still catching errors (413 own errors fixed in round 1,
   residual round 2 fixed, several lanes still failing or
   base-blocked). Nothing new has been published as a release;
   the published main line remains v2.30. Citation metadata
   (CITATION DOI choice) remains pending the author's
   confirmation; none is invented here.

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
