# M2 specification — joint Γ derivation on the canonical state (2026-12-17)

Goal (plan T12/M2): replace supplied coordination with derived
joint action. Everything below is a specification to implement
in Lean (core-first, extending `Formula.lean`'s `CorrSystem`),
not a claim already proved. M1 (correspondence + robust Pre +
embedding theorem) is done and compiles axiom-free.

## 1. Canonical state

`S = (K, Z, Ω, C, E, R, M, θ)` per `ECONOMY.md` (TEER):
capital K, technology Z, ownership Ω, claims C, recognised
events E, rules R, financial stocks M, policy parameters θ.
No actor type is privileged; labour is an optional input.

**Ω as rights bundle** (Schlager–Ostrom 1992, DOI
10.2307/3146375; theory notes): represent ownership not as a
scalar but as bundle predicates over (agent, asset, right):
access, withdrawal, management, exclusion, alienation — plus
income/return share and liability exposure. A state is
well-formed only if bundle assignments are consistent
(no alienation without exclusion right, etc.); consistency is
part of V* (institutional leg), not assumed globally.

## 2. Actors and action sets (joint Γ)

Actors: households H, firms F, suppliers U, governance G
(ids from finite index types; two-sector/two-owner sprint
first, ROADMAP). Joint action `a = (aH, aF, aU, aG)` with
admissible sets derived from state:

- Households: consumption/saving split of income (budget:
  c + s = income share from Ω returns).
- Firms: production plan + investment (input capacities from
  K, Z; output enters E only via recognition step below).
- Suppliers: maintenance effort m ∈ [0, mmax] at cost κ(m);
  participation constraint derived, not assumed:
  maintain iff recognised payment rights (from Ω/C) ≥ κ(m)
  — this replaces `Formula.lean`'s constant-γ example, where
  recognition switched transition directly, with the payoff
  inequality as the mechanism.
- Governance: recognition decisions + rule proposals
  (R transition proposals, subject to existing R amendment rules).

`Γ(s)` (correspondence) = tuples satisfying all participation
+ budget + feasibility constraints simultaneously. Equilibrium
selection: none assumed; Γ remains a correspondence (M1 form).

## 3. Transition components (T as composition)

`T = settle ∘ finance ∘ rights ∘ recognise ∘ produce`
(ESC pipeline, ECONOMY.md §ESC): production creates events E;
evidence/recognition (R-gated) converts events to recognised
states; rights update Ω/C; finance updates M; settlement
updates K (maintenance minus depreciation) and θ via Ψ.
Endogenous rules: `R' = ΨR(R, E, aG)` — rule change is a
transition component, not a parameter. Disturbance ξ enters
at production/settlement (physical shocks).

## 4. Viability (V*, kernel target)

V* = five reproductions as predicates (TEER): productive
capacity maintained (K′ ≥ (1−δ)Knet), ownership bundle
consistent, claims coverable (C ≤ feasible output value),
coordination compatible (joint action remained in Γ),
institutions legitimate (R′ reachable under R amendment rules).
Kernel = robust kernel over CorrSystem (M1), not the
deterministic one.

## 5. Theorem targets (in order)

- **T2a (supplier derivation):** in the two-owner example,
  maintenance choice from the participation inequality
  reproduces maintain/decay divergence (replaces constant γ).
- **T2b (joint feasibility): DONE 2026-12-25.** `jointGamma_idle`
  shows non-emptiness alone is cheap (doing nothing is always
  admissible), so the content is which actions Γ holds.
  `joint_maintaining_iff` proves both directions: Γ(s) contains a
  maintaining action iff `3 ≤ K + F` and `1 ≤ K`, that is iff the
  budget covers the worst-case maintenance bill plus enforcement and
  there is something to enforce a claim over. `joint_settlement_exact`
  proves settlement is exact: funds after, plus consumption,
  maintenance and enforcement, equal funds before plus output.
- **T3 (kernel): DONE 2026-12-25.** `twoOwnerState_kernel` puts the
  sprint (K = 3, F = 0, two holders of the withdrawal right,
  recognition and rule in force) in `kernelR jointSystem
  jointViability`, through `joint_two_owner_kernel` and
  `kernelR_greatest`. `joint_boundary_not_kernel` exhibits K = 1,
  F = 0 inside V* and outside the kernel, because no admissible action
  covers the worst draw. `joint_single_owner_not_vstar` records that a
  single-owner economy fails the coordinational leg by construction,
  which is a modelling choice, not a derived fact.
- **T4 (OWRV instantiation): DONE in core 2026-12-25.**
  `OwrvSystem` / `OwrvRecursive` state the recursive-viability
  interface in core Lean; `ofCorr` makes any correspondence system an
  instance; `owrvRecursive_subset_kernelR` proves a recursively safe
  set lies inside the robust kernel, and `joint_invariant_recursive`
  plus `joint_two_owner_kernel_via_owrv` reach the same witness
  through the interface, so the link is a shared theorem rather than
  shared vocabulary. `kernelR_unfold_sufficient` and
  `kernelR_unfold_of_unique` give the unfolding law that OWRV's
  `recursive_iff` has in the Mathlib library; the general converse
  needs compactness and is not claimed. The Mathlib port into
  `cybernetics` is still to do, by owner-lane rules.
- **T5 (empirical link):** T11 post-remand test is the
  discriminating prediction for the recognition/contestability
  leg; failure stays failure.

## 6. Lean implementation sequence

1. Extend `Formula.lean`: `BundleRight`, `RightsBundle`
   predicates on EconomicState; consistency predicate.
2. Actor-indexed actions + joint feasibility predicate;
   `jointGamma : S -> (joint action) -> Prop`.
3. Supplier participation lemma (T2a) in the example system.
4. ESC transition composition + `R'` update; kernelR instance.
5. Sprint witness (T3) with arithmetic trajectory; boundary
   counterexample. Each step compiles core-only first;
   Mathlib port only after core proofs close.

**Implementation status 2026-12-25.** Steps 1-5 are in
`Formula.lean`, core Lean 4.35.0, no Mathlib: `lean Formula.lean`
exits 0 with 138 audited declarations, no `sorryAx` and no choice.
What this does NOT give: the actors satisfy constraints and do not
maximise objectives, so there is no equilibrium or welfare claim; the
integers are chosen for exact arithmetic, not calibrated; the two-owner
requirement in the coordinational leg is a modelling choice; and T5
(the empirical link) stays on hold with T11.
