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
- **T2b (joint feasibility):** Γ(s) nonempty iff budget +
  participation + recognition constraints mutually satisfiable
  (state the condition; prove both directions where possible).
- **T3 (kernel):** explicit non-trivial reproducing trajectory
  (two-sector/two-owner sprint with numbers) in kernelR;
  boundary: exhibit a V* state outside kernelR (proper subset,
  generalising `negative_vstar_not_subset_kernel`).
- **T4 (OWRV instantiation):** map (state→OWRV agent state,
  Γ→policy correspondence, upkeep→capability cost) and prove
  OWRV kernel lemmas apply — shared theorems, not vocabulary.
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
