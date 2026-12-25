/-
Author: Shehzad Ahmed

# Maximising choice derived from a shared state (items 69-71 remainder)

`Formula.lean` (main, 2026-12-25) already has one shared `JointState`,
the joint correspondence `jointGamma` assembled from four actors on that
state, endogenous rules, a rights bundle, a robust-kernel witness
(`twoOwnerState_kernel`) and a kernel boundary
(`joint_boundary_not_kernel`). Its header states the remaining gap
plainly: the actors satisfy constraints; they do not maximise
objectives, so that layer is feasibility and participation, not
equilibrium.

This file adds exactly that missing layer, at the abstract level, in
core Lean with no imports and no choice: over any non-empty finite list
of actions admissible at a shared state, some admissible action
maximises any stated objective. Finiteness is load-bearing: the
NEGATIVE shows that over an infinite admissible set with an unbounded
objective no maximiser need exist, so a maximising Gamma cannot be
asserted for the joint correspondence until its admissible set is shown
finite (or compact with a continuous objective, which is not done here).

Status: PARTIAL. The objective is supplied, not derived from household
preferences or welfare; the admissible list is supplied, not proved
equal to `jointGamma s` for the joint state; no equilibrium, clearing
or welfare claim is made. M5 (a discriminating prediction) remains
open and is not touched here.
-/

namespace JointGammaMaximising

/-- A finite list of actions contains a maximiser of any objective. -/
theorem exists_maximiser_of_list {A : Type} (f : A -> Nat) :
    forall l : List A, l ≠ [] ->
      exists a, a ∈ l ∧ forall b, b ∈ l -> f b <= f a := by
  intro l
  induction l with
  | nil => intro h; exact absurd rfl h
  | cons x xs ih =>
    intro _
    cases xs with
    | nil =>
      refine ⟨x, List.mem_cons_self, ?_⟩
      intro b hb
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hb
      rw [hb]
      exact Nat.le_refl _
    | cons y ys =>
      obtain ⟨a, ha, hmax⟩ := ih (by simp)
      by_cases h : f x <= f a
      · refine ⟨a, List.mem_cons_of_mem x ha, ?_⟩
        intro b hb
        cases List.mem_cons.mp hb with
        | inl hb => rw [hb]; exact h
        | inr hb => exact hmax b hb
      · refine ⟨x, List.mem_cons_self, ?_⟩
        intro b hb
        cases List.mem_cons.mp hb with
        | inl hb => rw [hb]; exact Nat.le_refl _
        | inr hb =>
          have := hmax b hb
          omega

/-- Maximising choice derived from a shared state: if the actions
admissible at state `s` under correspondence `Gamma` include a
non-empty finite list, some admissible action maximises the objective
over that list. The state enters only through `Gamma s`; the same
theorem serves every actor whose constraint is a leg of `Gamma`. -/
theorem exists_admissible_maximiser {S A : Type}
    (Gamma : S -> A -> Prop) (f : A -> Nat) (s : S)
    (l : List A) (hne : l ≠ [])
    (hadm : forall a, a ∈ l -> Gamma s a) :
    exists a, Gamma s a ∧ forall b, b ∈ l -> f b <= f a := by
  obtain ⟨a, ha, hmax⟩ := exists_maximiser_of_list f l hne
  exact ⟨a, hadm a ha, hmax⟩

/-- NEGATIVE: without finiteness there may be no maximiser at all.
Every natural action is admissible and the objective is the identity,
yet no admissible action maximises it. Dropping the finite-list
hypothesis of `exists_admissible_maximiser` makes the claim false. -/
theorem no_maximiser_without_finiteness_NEGATIVE :
    ¬ exists a : Nat, (fun _ : Nat => True) a ∧
        forall b : Nat, b <= a := by
  rintro ⟨a, -, hmax⟩
  have := hmax (a + 1)
  omega

/-- Non-vacuity witness: at a stated state with admissible actions
`[1, 4, 2]` and objective the identity, the maximiser exists and the
theorem applies; `4` is such a maximiser. -/
theorem witness_concrete :
    exists a : Nat, (fun _ : Nat => True) a ∧
      forall b, b ∈ [1, 4, 2] -> b <= a := by
  exact exists_admissible_maximiser (fun _ _ => True) id () [1, 4, 2]
    (by simp) (fun _ _ => trivial)

#print axioms exists_maximiser_of_list
#print axioms exists_admissible_maximiser
#print axioms no_maximiser_without_finiteness_NEGATIVE
#print axioms witness_concrete

end JointGammaMaximising
