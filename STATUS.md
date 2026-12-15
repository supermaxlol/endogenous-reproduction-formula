# Status: Proved, Partial, Open

Honest accounting as of 15 December 2026. Architecture mapped;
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
  to integrate once the base is green; stages 1317–1366 (closure
  programme), all drafted at full depth and held separate.
  Drafted is not verified, and verified is not integrated.
- **Continuous integration on the main development branch is not
  yet green.** Fix rounds rotate through files as earlier errors
  unblock downstream modules. A parallel test lane covering an
  earlier batch is green; that verdict covers only its batch.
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
- **Five-organ ablation**: the 32-configuration experiment and
  comparison against alternative architectures have not been run.
  Exactly five is not established; universal necessity is formally
  refuted in the companion library.
- **Consciousness**: hypothesis only (CONSCIOUSNESS.md).
- **Empirical contact**: calibration, identification, and one
  discriminating prediction tested against real data and beating
  simpler models. Barely begun; this is the longest pole.
- Citation metadata for the formal programme awaits a confirmed
  identifier from the author; none is invented here.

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
5. **Regime kernel comparison — OPEN.** No kernel comparison
   across interest-free, debt-based, and wage-based regimes has
   been proved. Existing negatives stand: ownership does not
   insure wage risk by itself, and there is no general ranking of
   ownership versus debt.
6. **OWRV instantiation and ablation — OPEN.** The companion
   library is not yet instantiated on the joint economy, and the
   five-organ ablation (32 configurations plus alternative
   architectures) has not been run. Exactly five is not
   established; universal necessity is formally refuted in the
   companion library.
7. **Empirical — BARELY BEGUN.** Calibration, identification, and
   one discriminating prediction tested against real data and
   beating simpler models are still ahead. This is the longest
   pole.
8. **Publication gates — NOT PASSED.** Continuous integration on
   the main development branch is not yet green. Stages
   1291–1316 are drafted and audited but not integrated. The
   closure programme is drafted separate, not integrated. Nothing
   new has been published as a release; the published main line
   remains v2.30.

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
