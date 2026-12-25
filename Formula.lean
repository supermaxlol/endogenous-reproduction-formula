/-
Author: Shehzad Ahmed

# The Shehzad Equation: Endogenous Reproduction

The Shehzad Equation, the whole formula in one standalone file, core Lean 4 only, no imports:

    S(t+1) = T(S(t), Gamma(S(t)))

with viability kernel

    Vinf = intersection over n of V(n),
    V(0) = Vstar = V_P /\ V_F /\ V_I /\ V_C,
    V(n+1) = V(n) /\ Pre(V(n)),  Pre(B) = { s | B (step s) }.

Results
- State with capital, technology, ownership, claims, recognised events,
  rules and financial stocks as separate components.
- Gamma: actions derived from state. T: transition. step, path.
- Kernel is contained in Vstar, is invariant under step, is a fixed point
  of one-step unfolding, and is the greatest invariant subset of Vstar.
- Kernel states stay in Vstar along the whole path.
- Buffer as a margin predicate, monotone in the required margin.
- Upstream agency: choosing T determines the successor for any Gamma;
  if T ignores the action, downstream choice cannot change the successor.
- Relational meaning: meaning is a function of information, state and
  valuation, and the same information can mean different things in
  different states.
- Counterexample: two economies with the same initial capital 100 and
  different recognition/rules diverge. The recognised economy maintains
  capital 100. The unrecognised economy decays as 100 * (9/10)^t,
  represented exactly as the numerator/denominator pair
  (100 * 9^t) / (10^t) so the file needs no library arithmetic.
- NEGATIVE: whole-domain closure is false. A state can lie in Vstar
  while its successor leaves Vstar, so Vstar is not contained in the
  kernel in general; the kernel can be a proper subset.
- Non-vacuity witness: an explicit identity system where kernel,
  buffer, path and Vstar hypotheses all hold at once.
- Joint correspondence (M2, 2026-12-25): Gamma assembled from four
  actors on one shared state. A household budget that must cover the
  worst-case maintenance bill and the cost of enforcement, a firm
  feasibility bound, supplier participation (maintain only where the
  claim is recognised), and a government constraint. Admissible means
  every actor's constraint holds at the same state.
- T2b: doing nothing is always admissible, so non-emptiness alone is
  cheap; the correspondence contains a MAINTAINING action exactly when
  3 <= K + F and 1 <= K (both directions proved). Settlement is exact:
  funds after, plus consumption, maintenance and enforcement, equal
  funds before plus output.
- Endogenous rules: R' = R or recognise, proved to persist once in
  force and to be adopted by recognition. Claims accumulate one per
  period. Unmaintained capital falls by one unit a period.
- T3: the two-owner sprint (K = 3, two holders of the withdrawal
  right, recognition and rule in force) lies in the robust kernel
  against every disturbance; and a boundary state with K = 1 lies in
  Vstar but outside the kernel, because no admissible action can
  cover the worst draw. The kernel is a proper subset here too.
- T4: an open-world recursive-viability interface in core Lean, with
  any correspondence system as an instance; a recursively safe set is
  inside the robust kernel, and the joint invariant is such a set.
  One-step unfolding of the robust kernel holds in the sufficient
  direction, and in both directions where the correspondence admits
  at most one action per state.
- Ownership as a rights bundle: each owner holds every right except
  alienation, and that bundle is consistent.

Emergence note. Nothing in step mentions the path, the kernel, or any
higher-level pattern. Iterating one local transition generates the
whole trajectory (path_add: trajectories compose), and iterating the
predecessor operator generates the kernel. Structure at the higher
level is produced by recursion at the lower level, not inserted by
hand. This file proves the recursion facts; it does not claim that
emergence proves consciousness or any particular organ architecture.

Built on
- The accompanying documents in this repository: FORMULA.md,
  EMERGENCE.md, MEANING.md, AGENCY.md, ECONOMY.md,
  FAILURE_AND_REMEDY.md, STATUS.md.

Status: PARTIAL. The abstract formula, its kernel theory, one
counterexample and one witness, and now a joint correspondence built
from four actors on one shared state, with endogenous rules, a rights
bundle, a kernel witness and a kernel boundary.

What is still not done, stated plainly. The actors satisfy
constraints; they do not maximise objectives, so this is feasibility
and participation, not equilibrium. The numbers in the joint model are
small integers chosen to make the arithmetic exact, not calibrated
quantities. The coordinational leg asks for two holders of the
withdrawal right, which is a modelling choice written down as such and
not a derived fact. The general converse of one-step kernel unfolding
needs a compactness argument and is not claimed. No empirical claim is
made here: the empirical record is in the EMPIRICAL files, and the
test that would discriminate the recognition leg (T11) is on hold.

Not claimed
- That the kernel is non-empty for any real economy.
- That any particular Gamma or T is the right one.
- Consciousness, five-organ necessity, or broad ownership emerging
  without design.
- That the joint actors optimise, or that the joint kernel witness
  describes any real economy.
-/
namespace EndogenousReproduction

/-- The state S. Every component is a separate field: capital alone
does not determine the future, so ownership, claims, recognised
events, rules and financial stocks are recorded explicitly. -/
structure EconomicState
    (Capital : Type)
    (Technology : Type)
    (Ownership : Type)
    (Claims : Type)
    (Recognised : Type)
    (Rules : Type)
    (Financial : Type) where
  capital : Capital
  technology : Technology
  ownership : Ownership
  claims : Claims
  recognised : Recognised
  rules : Rules
  financial : Financial

/-- A system: Gamma derives actions from state, T is the transition.
Actions are produced inside the system, not supplied to it. -/
structure System (S : Type) (A : Type) where
  gamma : S -> A
  transition : S -> A -> S

/-- One step of the formula: S(t+1) = T(S(t), Gamma(S(t))). -/
def step {S : Type} {A : Type} (sys : System S A) (s : S) : S :=
  sys.transition s (sys.gamma s)

/-- The trajectory generated by iterating step. -/
def path {S : Type} {A : Type} (sys : System S A) (s : S) : Nat -> S
  | 0 => s
  | t + 1 => step sys (path sys s t)

theorem path_zero {S : Type} {A : Type} (sys : System S A) (s : S) :
    path sys s 0 = s :=
  rfl

theorem path_succ {S : Type} {A : Type} (sys : System S A) (s : S) (t : Nat) :
    path sys s (t + 1) = step sys (path sys s t) :=
  rfl

/-- Starting one step later is the same trajectory shifted by one. -/
theorem path_step_succ {S : Type} {A : Type} (sys : System S A) :
    forall (t : Nat) (s : S), path sys (step sys s) t = path sys s (t + 1)
  | 0, _ => rfl
  | t + 1, s => by
      show step sys (path sys (step sys s) t) = step sys (path sys s (t + 1))
      rw [path_step_succ sys t s]

/-- Emergence in miniature: trajectories compose. The whole path is
generated by iterating one local rule; no rule mentions the path. -/
theorem path_add {S : Type} {A : Type} (sys : System S A) :
    forall (m n : Nat) (s : S),
      path sys (path sys s m) n = path sys s (m + n)
  | 0, n, s => by simp [path]
  | m + 1, n, s => by
      have h1 : path sys s (m + 1) = path sys (step sys s) m :=
        (path_step_succ sys m s).symm
      rw [h1, path_add sys m n (step sys s), path_step_succ sys (m + n) s]
      congr 1
      omega

/-- The four viability legs: physical, financial, institutional,
coordinational. Predicates play the role of sets. -/
structure Viability (S : Type) where
  physical : S -> Prop
  financial : S -> Prop
  institutional : S -> Prop
  coordinational : S -> Prop

/-- Vstar = V_P /\ V_F /\ V_I /\ V_C. -/
def vstar {S : Type} (v : Viability S) (s : S) : Prop :=
  v.physical s /\ v.financial s /\ v.institutional s /\ v.coordinational s

/-- Predecessor operator: Pre(B) = { s | B (step s) }. -/
def pre {S : Type} {A : Type} (sys : System S A) (B : S -> Prop) (s : S) : Prop :=
  B (step sys s)

/-- Viability iterates: V(0) = Vstar, V(n+1) = V(n) /\ Pre(V(n)). -/
def viabilityIter {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) : Nat -> S -> Prop
  | 0 => vstar v
  | n + 1 => fun s => viabilityIter sys v n s /\ pre sys (viabilityIter sys v n) s

/-- The viability kernel Vinf: states in every iterate, equivalently
states from which an infinite viable path exists under step. -/
def kernel {S : Type} {A : Type} (sys : System S A) (v : Viability S) (s : S) : Prop :=
  forall n : Nat, viabilityIter sys v n s

theorem kernel_subset_vstar {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (s : S)
    (h : kernel sys v s) : vstar v s :=
  h 0

/-- The kernel is invariant: the successor of a kernel state is again
in the kernel. -/
theorem kernel_invariant {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (s : S)
    (h : kernel sys v s) : kernel sys v (step sys s) :=
  fun n => (h (n + 1)).2

/-- One-step unfolding: kernel iff in Vstar and successor in kernel. -/
theorem kernel_iff {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (s : S) :
    kernel sys v s <-> vstar v s /\ kernel sys v (step sys s) := by
  constructor
  · intro h
    exact ⟨kernel_subset_vstar sys v s h, kernel_invariant sys v s h⟩
  · intro h n
    induction n with
    | zero => exact h.1
    | succ n ih => exact ⟨ih, h.2 n⟩

/-- Greatest fixed point characterisation: any invariant subset of
Vstar is contained in the kernel. -/
theorem kernel_greatest {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (B : S -> Prop)
    (hsub : forall s : S, B s -> vstar v s)
    (hinv : forall s : S, B s -> B (step sys s))
    (s : S) (hs : B s) : kernel sys v s := by
  intro n
  induction n generalizing s with
  | zero => exact hsub s hs
  | succ n ih => exact ⟨ih s hs, ih (step sys s) (hinv s hs)⟩

/-- Every point on the path from a kernel state is in the kernel. -/
theorem kernel_path_kernel {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (s : S)
    (h : kernel sys v s) (t : Nat) : kernel sys v (path sys s t) := by
  induction t with
  | zero => exact h
  | succ t ih => exact kernel_invariant sys v (path sys s t) ih

/-- A kernel state stays viable forever along its path. -/
theorem kernel_path_vstar {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (s : S)
    (h : kernel sys v s) (t : Nat) : vstar v (path sys s t) :=
  kernel_subset_vstar sys v (path sys s t) (kernel_path_kernel sys v s h t)

/-- Buffer: margin at least b. Margin is distance to the boundary in
whatever units the application supplies; buffer is the slack that
lets reconciliation with reality happen without being fatal. -/
def HasBuffer {S : Type} (margin : S -> Nat) (b : Nat) (s : S) : Prop :=
  b <= margin s

theorem hasBuffer_zero {S : Type} (margin : S -> Nat) (s : S) :
    HasBuffer margin 0 s :=
  Nat.zero_le _

theorem hasBuffer_mono {S : Type} (margin : S -> Nat)
    (b b' : Nat) (s : S) (hle : b' <= b) (h : HasBuffer margin b s) :
    HasBuffer margin b' s :=
  Nat.le_trans hle h

/-- A buffered kernel state: viable forever, with slack. -/
def BufferedKernel {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (margin : S -> Nat)
    (b : Nat) (s : S) : Prop :=
  kernel sys v s /\ HasBuffer margin b s

theorem bufferedKernel_kernel {S : Type} {A : Type}
    (sys : System S A) (v : Viability S) (margin : S -> Nat)
    (b : Nat) (s : S) (h : BufferedKernel sys v margin b s) :
    kernel sys v s :=
  h.1

/-- Upstream agency: choosing the transition T determines the
successor, whatever Gamma derives. Designing T is designing the
system tomorrow's actions will emerge from. -/
theorem upstream_choosing_transition {S : Type} {A : Type}
    (gamma : S -> A) (f : S -> S) :
    exists T : S -> A -> S, forall s : S, T s (gamma s) = f s :=
  ⟨fun s _ => f s, fun _ => rfl⟩

/-- Downstream limit: if T ignores the action, no choice of Gamma
changes the successor. Fighting the action cannot beat the design. -/
theorem downstream_irrelevant_if_transition_ignores_action
    {S : Type} {A : Type} (T : S -> A -> S)
    (hT : forall (s : S) (a a' : A), T s a = T s a')
    (gamma gamma' : S -> A) (s : S) :
    step ⟨gamma, T⟩ s = step ⟨gamma', T⟩ s :=
  hT s (gamma s) (gamma' s)

/-- Relational meaning: significance is a function of the information,
the receiver's state, and its valuation. Meaning is not inside the
information alone. -/
def Meaning (Info : Type) (State : Type) (Valuation : Type)
    (Significance : Type) : Type :=
  Info -> State -> Valuation -> Significance

/-- The same information, same valuation, different state, different
meaning. Interpretations differ; they are still constrained by the
state and valuation they are functions of. -/
theorem meaning_relational :
    exists (m : Meaning Unit Bool Unit Bool) (info : Unit) (v : Unit)
      (s1 s2 : Bool), m info s1 v != m info s2 v :=
  ⟨fun _ s _ => s, (), (), true, false, by decide⟩

/-- Exact capital account: value is numerator / denominator. Decay by
9/10 each period is multiplication of the numerator by 9 and the
denominator by 10, exact at every horizon. -/
structure CapitalAccount where
  numerator : Nat
  denominator : Nat

/-- Concrete state for the counterexample: capital account, and
recognition/rules as the institutional components that differ. -/
def ExampleState : Type :=
  EconomicState CapitalAccount Nat Nat Nat Bool Bool Nat

/-- Two economies, same initial capital 100, differing only in
recognition and rules. -/
def exampleEconomy (recognised : Bool) : ExampleState where
  capital := ⟨100, 1⟩
  technology := 1
  ownership := 1
  claims := 0
  recognised := recognised
  rules := recognised
  financial := 0

/-- Recognised payment covers maintenance: capital is maintained.
Unrecognised: capital decays by a factor 9/10 each period. -/
def exampleTransition (s : ExampleState) (_ : Unit) : ExampleState :=
  { s with
    capital :=
      if s.recognised then s.capital
      else ⟨s.capital.numerator * 9, s.capital.denominator * 10⟩ }

def exampleSystem : System ExampleState Unit where
  gamma := fun _ => ()
  transition := exampleTransition

theorem same_initial_capital :
    (exampleEconomy true).capital = (exampleEconomy false).capital :=
  rfl

theorem different_recognition :
    (exampleEconomy true).recognised != (exampleEconomy false).recognised := by
  decide

/-- The recognised economy maintains K = 100 forever. -/
theorem maintained_capital (t : Nat) :
    (path exampleSystem (exampleEconomy true) t).capital = ⟨100, 1⟩ /\
    (path exampleSystem (exampleEconomy true) t).recognised = true := by
  induction t with
  | zero => exact ⟨rfl, rfl⟩
  | succ t ih =>
      constructor
      · show (exampleTransition (path exampleSystem (exampleEconomy true) t) ()).capital
            = ⟨100, 1⟩
        unfold exampleTransition
        rw [ih.2]
        exact ih.1
      · show (exampleTransition (path exampleSystem (exampleEconomy true) t) ()).recognised
            = true
        unfold exampleTransition
        exact ih.2

/-- The unrecognised economy decays: capital at time t is exactly
100 * (9/10)^t, as the pair (100 * 9^t) / (10^t). -/
theorem decaying_capital (t : Nat) :
    (path exampleSystem (exampleEconomy false) t).capital
      = ⟨100 * 9 ^ t, 10 ^ t⟩ /\
    (path exampleSystem (exampleEconomy false) t).recognised = false := by
  induction t with
  | zero => exact ⟨rfl, rfl⟩
  | succ t ih =>
      constructor
      · show (exampleTransition (path exampleSystem (exampleEconomy false) t) ()).capital
            = ⟨100 * 9 ^ (t + 1), 10 ^ (t + 1)⟩
        unfold exampleTransition
        rw [ih.2, ih.1]
        show (⟨(100 * 9 ^ t) * 9, 10 ^ t * 10⟩ : CapitalAccount)
            = ⟨100 * 9 ^ (t + 1), 10 ^ (t + 1)⟩
        rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
      · show (exampleTransition (path exampleSystem (exampleEconomy false) t) ()).recognised
            = false
        unfold exampleTransition
        exact ih.2

/-- Same K today, different futures: after one period the decaying
economy's capital value is strictly below the maintained 100.
Cross-multiplied: 900 * 1 < 100 * 10. -/
theorem economies_diverge :
    (path exampleSystem (exampleEconomy false) 1).capital.numerator *
        (path exampleSystem (exampleEconomy true) 1).capital.denominator
      < (path exampleSystem (exampleEconomy true) 1).capital.numerator *
        (path exampleSystem (exampleEconomy false) 1).capital.denominator := by
  rw [(decaying_capital 1).1, (maintained_capital 1).1]
  decide

/-- NEGATIVE witness system: successor always moves on. -/
def negativeSystem : System Nat Unit where
  gamma := fun _ => ()
  transition := fun n _ => n + 1

/-- NEGATIVE witness viability: only 0 is physically viable. -/
def negativeViability : Viability Nat where
  physical := fun n => n = 0
  financial := fun _ => True
  institutional := fun _ => True
  coordinational := fun _ => True

/-- NEGATIVE: whole-domain closure is false. State 0 lies in Vstar,
its successor leaves Vstar, and 0 is not in the kernel. Looking
viable today does not imply reproducing forever. -/
theorem negative_whole_domain_closure_false :
    vstar negativeViability 0 /\ ¬ kernel negativeSystem negativeViability 0 := by
  constructor
  · exact ⟨rfl, trivial, trivial, trivial⟩
  · intro h
    have h1 := (h 1).2
    exact Nat.succ_ne_zero 0 h1.1

/-- NEGATIVE, quantified: Vstar is not contained in the kernel in
general; the kernel can be a proper subset. -/
theorem negative_vstar_not_subset_kernel :
    ¬ forall (sys : System Nat Unit) (v : Viability Nat) (s : Nat),
        vstar v s -> kernel sys v s := by
  intro h
  exact negative_whole_domain_closure_false.2
    (h negativeSystem negativeViability 0
      negative_whole_domain_closure_false.1)

/-- Non-vacuity witness system: identity transition. -/
def witnessSystem : System Nat Unit where
  gamma := fun _ => ()
  transition := fun n _ => n

def witnessViability : Viability Nat where
  physical := fun _ => True
  financial := fun _ => True
  institutional := fun _ => True
  coordinational := fun _ => True

/-- Non-vacuity witness: kernel, buffer, constant path and Vstar all
hold at one explicit instance, so the hypotheses above are jointly
satisfiable and the theorems are not vacuous. -/
theorem witness_package :
    kernel witnessSystem witnessViability 0 /\
    BufferedKernel witnessSystem witnessViability (fun _ => 5) 5 0 /\
    (forall t : Nat, path witnessSystem 0 t = 0) /\
    vstar witnessViability 0 := by
  have hkernel : kernel witnessSystem witnessViability 0 := by
    intro n
    induction n with
    | zero => exact ⟨trivial, trivial, trivial, trivial⟩
    | succ n ih => exact ⟨ih, ih⟩
  have hpath : forall t : Nat, path witnessSystem 0 t = 0 := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => exact ih
  exact ⟨hkernel, ⟨hkernel, Nat.le_refl 5⟩, hpath,
    ⟨trivial, trivial, trivial, trivial⟩⟩

/-- M1 (2026-12-16): correspondence form. `Gamma` is a predicate
(actions s a = a is an admissible action at s), and the transition
also consumes a disturbance `xi`. This is the interface the joint
economic model needs: many admissible actions per state, outcomes
robust to every disturbance. -/
structure CorrSystem (S A Xi : Type) where
  actions : S -> A -> Prop
  transition : S -> A -> Xi -> S

/-- Robust predecessor: `s` can choose an admissible action after
which every disturbance lands back in `B`. -/
def robustPre {S A Xi : Type} (sys : CorrSystem S A Xi) (B : S -> Prop)
    (s : S) : Prop :=
  ∃ a, sys.actions s a ∧ ∀ xi, B (sys.transition s a xi)

/-- Viability iterates for the correspondence system. -/
def viabilityIterR {S A Xi : Type} (sys : CorrSystem S A Xi)
    (v : Viability S) : Nat -> S -> Prop
  | 0 => vstar v
  | n + 1 => fun s => viabilityIterR sys v n s ∧
      robustPre sys (viabilityIterR sys v n) s

/-- Robust viability kernel: in every iterate. -/
def kernelR {S A Xi : Type} (sys : CorrSystem S A Xi) (v : Viability S)
    (s : S) : Prop :=
  ∀ n : Nat, viabilityIterR sys v n s

theorem kernelR_subset_vstar {S A Xi : Type} (sys : CorrSystem S A Xi)
    (v : Viability S) (s : S) (h : kernelR sys v s) : vstar v s :=
  h 0

/-- Any robust-invariant subset of Vstar is contained in the kernel:
from `B` one can always pick an admissible action keeping every
disturbance inside `B`, hence inside every iterate. -/
theorem kernelR_greatest {S A Xi : Type} (sys : CorrSystem S A Xi)
    (v : Viability S) (B : S -> Prop)
    (hsub : ∀ s : S, B s -> vstar v s)
    (hinv : ∀ s : S, B s -> robustPre sys B s)
    (s : S) (hs : B s) : kernelR sys v s := by
  intro n
  induction n generalizing s with
  | zero => exact hsub s hs
  | succ n ih =>
    refine ⟨ih s hs, ?_⟩
    obtain ⟨a, ha, hnext⟩ := hinv s hs
    exact ⟨a, ha, fun xi => ih _ (hnext xi)⟩

/-- Finite-horizon robust choice from a kernel state: for each
horizon there is an admissible action keeping every disturbance
inside that iterate. (Uniform infinite-horizon choice needs
compactness/finiteness hypotheses and is not claimed here.) -/
theorem kernelR_finite_robust {S A Xi : Type} (sys : CorrSystem S A Xi)
    (v : Viability S) (s : S) (h : kernelR sys v s) (n : Nat) :
    ∃ a, sys.actions s a ∧
      ∀ xi, viabilityIterR sys v n (sys.transition s a xi) :=
  (h (n + 1)).2

/-- The deterministic `System` embeds into `CorrSystem`: the
correspondence is the singleton {Gamma(s)} and the disturbance
type is Unit. -/
def embedSystem {S A : Type} (sys : System S A) : CorrSystem S A Unit where
  actions := fun s a => a = sys.gamma s
  transition := fun s a _ => sys.transition s a

theorem embed_viabilityIter {S A : Type} (sys : System S A)
    (v : Viability S) :
    ∀ (n : Nat) (s : S),
      viabilityIterR (embedSystem sys) v n s <-> viabilityIter sys v n s
  | 0, _ => Iff.rfl
  | n + 1, s => by
    have ih : ∀ t : S,
        viabilityIterR (embedSystem sys) v n t <-> viabilityIter sys v n t :=
      fun t => embed_viabilityIter sys v n t
    constructor
    · intro h
      refine ⟨(ih s).1 h.1, ?_⟩
      obtain ⟨a, rfl, hall⟩ := h.2
      exact (ih _).1 (hall ())
    · intro h
      refine ⟨(ih s).2 h.1, sys.gamma s, rfl, fun _ => ?_⟩
      exact (ih _).2 h.2

/-- Embedding theorem: the deterministic kernel is exactly the
robust correspondence kernel of the embedded system. -/
theorem embed_kernel_iff {S A : Type} (sys : System S A) (v : Viability S)
    (s : S) : kernelR (embedSystem sys) v s <-> kernel sys v s :=
  forall_congr' fun n => embed_viabilityIter sys v n s

/-- M2 (2026-12-16): rights bundles. Ownership as a bundle of
rights (Schlager-Ostrom): access, withdrawal, management,
exclusion, alienation. A bundle is a predicate over
(asset, agent, right). -/
inductive BundleRight where
  | access
  | withdrawal
  | management
  | exclusion
  | alienation
  deriving DecidableEq

def RightsBundle (Agent Asset : Type) : Type :=
  Asset -> Agent -> BundleRight -> Prop

/-- Consistency: alienation implies exclusion (one cannot
alienate what one cannot exclude others from). -/
def BundleConsistent {Agent Asset : Type} (B : RightsBundle Agent Asset) : Prop :=
  ∀ (a : Agent) (x : Asset),
    B x a BundleRight.alienation -> B x a BundleRight.exclusion

theorem bundleConsistent_of_subset {Agent Asset : Type}
    (B : RightsBundle Agent Asset)
    (h : ∀ (a : Agent) (x : Asset),
      B x a BundleRight.alienation -> B x a BundleRight.exclusion) :
    BundleConsistent B :=
  h

/-- The full bundle (all rights to all) is consistent. -/
theorem fullBundle_consistent {Agent Asset : Type} :
    BundleConsistent
      (fun _ _ _ => True : RightsBundle Agent Asset) :=
  fun _ _ _ => trivial

/-- Supplier participation, derived rather than assumed:
the supplier maintains iff recognised payment covers cost.
Payment is 10 when the payment right is recognised, else 0;
maintenance cost is 5. -/
def supplierPayment (s : ExampleState) : Nat :=
  if s.recognised then 10 else 0

def supplierCost : Nat := 5

def supplierMaintains (s : ExampleState) : Prop :=
  supplierCost <= supplierPayment s

instance (s : ExampleState) : Decidable (supplierMaintains s) :=
  Nat.decLe _ _

def supplierAction (s : ExampleState) : Bool :=
  decide (supplierMaintains s)

theorem supplierMaintains_iff_recognised (s : ExampleState) :
    supplierMaintains s <-> s.recognised = true := by
  cases h : s.recognised <;>
    simp [supplierMaintains, supplierPayment, supplierCost, h]

theorem supplierAction_eq_true_iff (s : ExampleState) :
    supplierAction s = true <-> s.recognised = true := by
  unfold supplierAction
  rw [decide_eq_true_eq]
  exact supplierMaintains_iff_recognised s

/-- Derived transition: the supplier's participation decision
(driven by the recognised-payment inequality) determines
maintenance; unrecognised payment decays capital by 9/10.
Unlike `exampleTransition`, the branch is on the derived
action, not directly on the recognition flag. -/
def derivedTransition (s : ExampleState) (_ : Unit) : ExampleState :=
  { s with
    capital :=
      if supplierAction s then s.capital
      else ⟨s.capital.numerator * 9, s.capital.denominator * 10⟩ }

def derivedSystem : System ExampleState Unit where
  gamma := fun _ => ()
  transition := derivedTransition

/-- Derivation reproduces maintenance under recognition. -/
theorem derived_maintained_capital (t : Nat) :
    (path derivedSystem (exampleEconomy true) t).capital = ⟨100, 1⟩ /\
    (path derivedSystem (exampleEconomy true) t).recognised = true := by
  induction t with
  | zero => exact ⟨rfl, rfl⟩
  | succ t ih =>
      constructor
      · show (derivedTransition (path derivedSystem (exampleEconomy true) t) ()).capital
            = ⟨100, 1⟩
        unfold derivedTransition
        have hact : supplierAction (path derivedSystem (exampleEconomy true) t)
            = true :=
          (supplierAction_eq_true_iff _).2 ih.2
        rw [if_pos hact]
        exact ih.1
      · show (derivedTransition (path derivedSystem (exampleEconomy true) t) ()).recognised
            = true
        unfold derivedTransition
        exact ih.2

/-- Derivation reproduces decay without recognition:
100 * (9/10)^t exactly, as a numerator/denominator pair. -/
theorem derived_decaying_capital (t : Nat) :
    (path derivedSystem (exampleEconomy false) t).capital
      = ⟨100 * 9 ^ t, 10 ^ t⟩ /\
    (path derivedSystem (exampleEconomy false) t).recognised = false := by
  induction t with
  | zero => exact ⟨rfl, rfl⟩
  | succ t ih =>
      constructor
      · show (derivedTransition (path derivedSystem (exampleEconomy false) t) ()).capital
            = ⟨100 * 9 ^ (t + 1), 10 ^ (t + 1)⟩
        unfold derivedTransition
        have hact : ¬ (supplierAction (path derivedSystem (exampleEconomy false) t)
            = true) := by
          rw [supplierAction_eq_true_iff]
          exact fun h => by rw [h] at ih; exact absurd ih.2 (by decide)
        rw [if_neg hact, ih.2, ih.1]
        show (⟨(100 * 9 ^ t) * 9, 10 ^ t * 10⟩ : CapitalAccount)
            = ⟨100 * 9 ^ (t + 1), 10 ^ (t + 1)⟩
        rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc]
      · show (derivedTransition (path derivedSystem (exampleEconomy false) t) ()).recognised
            = false
        unfold derivedTransition
        exact ih.2

/-- The derived divergence: same K(0)=100, different futures,
now generated by the participation inequality rather than by
branching on recognition directly. -/
theorem derived_economies_diverge :
    (path derivedSystem (exampleEconomy false) 1).capital.numerator *
        (path derivedSystem (exampleEconomy true) 1).capital.denominator
      < (path derivedSystem (exampleEconomy true) 1).capital.numerator *
        (path derivedSystem (exampleEconomy false) 1).capital.denominator := by
  rw [(derived_decaying_capital 1).1, (derived_maintained_capital 1).1]
  decide

/-- M2 step 4 (2026-12-16): ESC transition composition.
Production creates a claim; recognition copies rules into the
recognised flag; settlement is the derived supplier transition;
rule update is endogenous (`rules := rules || recognised`). -/
def produceStep (s : ExampleState) : ExampleState :=
  { s with claims := s.claims + 1 }

def recogniseStep (s : ExampleState) : ExampleState :=
  { s with recognised := s.rules }

def settleStep (s : ExampleState) : ExampleState :=
  derivedTransition s ()

def ruleUpdate (s : ExampleState) : ExampleState :=
  { s with rules := s.rules || s.recognised }

theorem ruleUpdate_keeps_true (s : ExampleState) (h : s.rules = true) :
    (ruleUpdate s).rules = true := by
  unfold ruleUpdate
  rw [h]
  rfl

theorem ruleUpdate_adopts_recognised (s : ExampleState)
    (h : s.recognised = true) : (ruleUpdate s).rules = true := by
  unfold ruleUpdate
  simp [h]

def escTransition (s : ExampleState) (_ : Unit) : ExampleState :=
  ruleUpdate (settleStep (recogniseStep (produceStep s)))

def escSystem : System ExampleState Unit where
  gamma := fun _ => ()
  transition := escTransition

theorem escTransition_claims (s : ExampleState) :
    (escTransition s ()).claims = s.claims + 1 :=
  rfl

/-- Claims accumulate one per ESC step, whatever else happens. -/
theorem esc_claims (s : ExampleState) :
    ∀ t : Nat, (path escSystem s t).claims = s.claims + t
  | 0 => by simp [path]
  | t + 1 => by
    have ih := esc_claims s t
    show (escTransition (path escSystem s t) ()).claims = s.claims + (t + 1)
    rw [escTransition_claims, ih]
    omega

/-- ESC viability: physical leg is the maintained-capital
condition itself; institutional leg requires rules in force. -/
def escViability : Viability ExampleState where
  physical := fun s => s.capital = ⟨100, 1⟩
  financial := fun _ => True
  institutional := fun s => s.rules = true
  coordinational := fun _ => True

/-- Invariant candidate for the recognised economy. -/
def escInvariant (s : ExampleState) : Prop :=
  s.capital = ⟨100, 1⟩ ∧ s.rules = true ∧ s.recognised = true

/-- M2 step 5 witness: the recognised economy lies in its
deterministic kernel via the greatest-invariant characterisation.
This is a non-trivial reproducing trajectory (claims accumulate,
capital maintained by the derived participation decision), not
an identity-transition witness. -/
theorem esc_recognised_kernel :
    kernel escSystem escViability (exampleEconomy true) := by
  apply kernel_greatest escSystem escViability escInvariant
  · intro s hs
    exact ⟨hs.1, trivial, hs.2.1, trivial⟩
  · intro s hs
    have hrec : (recogniseStep (produceStep s)).recognised = true := by
      unfold recogniseStep produceStep
      exact hs.2.1
    have hact : supplierAction (recogniseStep (produceStep s)) = true :=
      (supplierAction_eq_true_iff _).2 hrec
    refine ⟨?_, ?_, ?_⟩
    · show (escTransition s ()).capital = ⟨100, 1⟩
      unfold escTransition settleStep derivedTransition
      rw [if_pos hact]
      exact hs.1
    · show (escTransition s ()).rules = true
      unfold escTransition
      exact ruleUpdate_keeps_true _ hs.2.1
    · show (escTransition s ()).recognised = true
      unfold escTransition settleStep derivedTransition
      exact hrec
  · exact ⟨rfl, rfl, rfl⟩

/-- Correspondence boundary witness: with the always-True
correspondence and successor-always-moves transition, state 0
is viable today but outside the robust kernel — the same
proper-subset phenomenon as the deterministic negative system,
now under disturbances. -/
def corrNegative : CorrSystem Nat Unit Unit where
  actions := fun _ _ => True
  transition := fun n _ _ => n + 1

theorem corr_negative_not_kernel :
    vstar negativeViability 0 ∧ ¬ kernelR corrNegative negativeViability 0 := by
  constructor
  · exact ⟨rfl, trivial, trivial, trivial⟩
  · intro h
    obtain ⟨a, -, hall⟩ := (h 1).2
    have h1 := hall ()
    exact Nat.succ_ne_zero 0 h1.1

/-- Correspondence non-vacuity: identity transition, all actions
admissible, no disturbance effect — every state is in the
robust kernel under the all-True viability. -/
def corrWitness : CorrSystem Nat Unit Unit where
  actions := fun _ _ => True
  transition := fun n _ _ => n

def trivialViability : Viability Nat where
  physical := fun _ => True
  financial := fun _ => True
  institutional := fun _ => True
  coordinational := fun _ => True

theorem corrWitness_kernel (s : Nat) :
    kernelR corrWitness trivialViability s := by
  intro n
  induction n generalizing s with
  | zero => exact ⟨trivial, trivial, trivial, trivial⟩
  | succ n ih =>
    refine ⟨ih s, () , trivial, fun _ => ih s⟩

/-- M2 step 6 (2026-12-25): the actor-indexed joint correspondence.
Until here Gamma was a parameter. Here it is assembled from four
actors moving on one shared state: a household that consumes, a
firm that produces, a supplier that decides whether to maintain,
and a government that decides whether to recognise claims. An
action is admissible exactly when every actor's own constraint
holds at the same state, so Gamma is derived from the state and
not supplied to it.

What is derived: feasibility, the budget, supplier participation
and the cost of enforcement. What is NOT derived: optimisation.
The actors satisfy constraints; they do not maximise objectives.
That step, and any welfare claim, remains open. -/
inductive Actor where
  | household
  | firm
  | supplier
  | government
  deriving DecidableEq

/-- One joint action, one component per actor. -/
structure JointAction where
  consume : Nat
  produce : Nat
  maintain : Bool
  recognise : Bool

/-- The shared state the four actors move on: capital, financial
stock, outstanding claims, the number of agents holding the
withdrawal right, whether claims are recognised, and the rule in
force. -/
structure JointState where
  capital : Nat
  funds : Nat
  claims : Nat
  owners : Nat
  recognised : Bool
  rules : Bool

/-- The maintenance bill actually paid: 1 in a good draw, 2 in a
bad one. The disturbance is the draw. -/
def maintenanceCost (a : JointAction) (xi : Bool) : Nat :=
  if a.maintain then (if xi then 2 else 1) else 0

/-- The bill the plan must cover: the worst draw, not the average
one. This is what makes the kernel robust rather than hopeful. -/
def worstMaintenance (a : JointAction) : Nat :=
  if a.maintain then 2 else 0

/-- Recognition is not free: enforcing a recognised claim costs
one unit. An institution that records nothing costs nothing and
also maintains nothing. -/
def enforcementCost (a : JointAction) : Nat :=
  if a.recognise then 1 else 0

theorem maintenanceCost_le_worst (a : JointAction) (xi : Bool) :
    maintenanceCost a xi <= worstMaintenance a := by
  unfold maintenanceCost worstMaintenance
  cases a.maintain <;> cases xi <;> simp

/-- Each actor's own constraint at a shared state. -/
def actorConstraint (s : JointState) (a : JointAction) : Actor -> Prop
  | Actor.household =>
      a.consume + worstMaintenance a + enforcementCost a <= s.capital + s.funds
  | Actor.firm => a.produce <= s.capital
  | Actor.supplier => a.maintain = true -> a.recognise = true
  | Actor.government => a.recognise = true -> 1 <= s.capital

/-- The joint correspondence: admissible iff every actor's
constraint holds at the same state. -/
def jointGamma (s : JointState) (a : JointAction) : Prop :=
  ∀ i : Actor, actorConstraint s a i

/-- Stage 1, produce: output equals capital and is added to the
financial stock; unmaintained capital falls by one unit. -/
def produceStage (s : JointState) (a : JointAction) : JointState :=
  { s with funds := s.funds + s.capital,
           capital := if a.maintain then s.capital else s.capital - 1 }

/-- Stage 2, recognise: the government's decision is recorded. -/
def recogniseStage (s : JointState) (a : JointAction) : JointState :=
  { s with recognised := a.recognise }

/-- Stage 3, rights: a claim is created each period and the
withdrawal right is not alienated. -/
def rightsStage (s : JointState) : JointState :=
  { s with claims := s.claims + 1 }

/-- Stage 4, finance: consumption, maintenance and enforcement are
paid out of the financial stock. -/
def financeStage (s : JointState) (a : JointAction) (xi : Bool) : JointState :=
  { s with funds := s.funds - a.consume - maintenanceCost a xi - enforcementCost a }

/-- Stage 5, settle: the rule update Psi. A rule in force stays in
force, and recognition adopts it. Rules are not a parameter of the
system; they are a component of the state the system writes to. -/
def settleStage (s : JointState) (a : JointAction) : JointState :=
  { s with rules := s.rules || a.recognise }

/-- T = settle . finance . rights . recognise . produce. -/
def jointTransition (s : JointState) (a : JointAction) (xi : Bool) : JointState :=
  settleStage (financeStage (rightsStage (recogniseStage (produceStage s a) a)) a xi) a

def jointSystem : CorrSystem JointState JointAction Bool where
  actions := jointGamma
  transition := jointTransition

/-- T2b, feasibility: from any state with at least three units of
capital the joint correspondence is non-empty. The witness pays
the worst-case maintenance bill and the enforcement cost, and
consumes the rest. -/
def jointWitnessAction (s : JointState) : JointAction where
  consume := s.capital - 3
  produce := s.capital
  maintain := true
  recognise := true

theorem jointGamma_nonempty (s : JointState) (h : 3 <= s.capital) :
    jointGamma s (jointWitnessAction s) := by
  intro i
  cases i <;>
    simp [actorConstraint, jointWitnessAction, worstMaintenance,
      enforcementCost] <;> omega

/-- Nonemptiness on its own is cheap: doing nothing is admissible
at every state. The content of T2b is therefore not that Gamma is
non-empty but which actions it contains. -/
def idleAction : JointAction where
  consume := 0
  produce := 0
  maintain := false
  recognise := false

theorem jointGamma_idle (s : JointState) : jointGamma s idleAction := by
  intro i
  cases i <;>
    simp [actorConstraint, idleAction, worstMaintenance, enforcementCost]

/-- The leanest maintaining action: consume nothing, maintain, and
recognise. -/
def maintainingAction : JointAction where
  consume := 0
  produce := 0
  maintain := true
  recognise := true

/-- T2b, both directions: the joint correspondence contains a
maintaining action exactly when the state can cover the worst-case
maintenance bill and the enforcement cost together, and has
something to enforce a claim over. Budget, participation and
recognition are jointly satisfiable precisely under that
condition. -/
theorem joint_maintaining_iff (s : JointState) :
    (∃ a, jointGamma s a ∧ a.maintain = true) <->
      (3 <= s.capital + s.funds ∧ 1 <= s.capital) := by
  constructor
  · rintro ⟨a, ha, hm⟩
    have hr := ha Actor.supplier hm
    have hg := ha Actor.government hr
    have hb := ha Actor.household
    simp only [actorConstraint, worstMaintenance, enforcementCost, hm, hr,
      ite_true] at hb
    exact ⟨by omega, hg⟩
  · rintro ⟨hc, hk⟩
    refine ⟨maintainingAction, ?_, rfl⟩
    intro i
    cases i <;>
      simp [actorConstraint, maintainingAction, worstMaintenance,
        enforcementCost] <;> omega

/-- T2b, conservation: for an admissible action nothing is settled
out of nothing. What the financial stock holds afterwards, plus
consumption, maintenance and enforcement, is exactly what it held
before plus this period's output. -/
theorem joint_settlement_exact (s : JointState) (a : JointAction)
    (h : jointGamma s a) (xi : Bool) :
    (jointTransition s a xi).funds + a.consume + maintenanceCost a xi
        + enforcementCost a
      = s.funds + s.capital := by
  have hb := h Actor.household
  have hm := maintenanceCost_le_worst a xi
  simp only [actorConstraint] at hb
  simp only [jointTransition, settleStage, financeStage, rightsStage,
    recogniseStage, produceStage]
  omega

/-- T2b, participation: the supplier maintains only where the
claim is recognised, so maintenance and recognition cannot come
apart. -/
theorem joint_participation (s : JointState) (a : JointAction)
    (h : jointGamma s a) (hm : a.maintain = true) (xi : Bool) :
    a.recognise = true ∧ (jointTransition s a xi).recognised = true := by
  have hr := h Actor.supplier hm
  refine ⟨hr, ?_⟩
  simp [jointTransition, settleStage, financeStage, rightsStage,
    recogniseStage, hr]

/-- Endogenous rule update: a rule in force stays in force. -/
theorem joint_rules_persist (s : JointState) (a : JointAction) (xi : Bool)
    (h : s.rules = true) : (jointTransition s a xi).rules = true := by
  simp [jointTransition, settleStage, financeStage, rightsStage,
    recogniseStage, produceStage, h]

/-- Endogenous rule update: recognition adopts the rule, whatever
was in force before. -/
theorem joint_rules_adopt (s : JointState) (a : JointAction) (xi : Bool)
    (h : a.recognise = true) : (jointTransition s a xi).rules = true := by
  simp [jointTransition, settleStage, financeStage, rightsStage,
    recogniseStage, produceStage, h]

/-- Claims accumulate one per period, whatever else happens. -/
theorem joint_claims_accumulate (s : JointState) (a : JointAction) (xi : Bool) :
    (jointTransition s a xi).claims = s.claims + 1 := by
  simp [jointTransition, settleStage, financeStage, rightsStage,
    recogniseStage, produceStage]

/-- Without maintenance, capital falls. -/
theorem joint_unmaintained_decays (s : JointState) (a : JointAction) (xi : Bool)
    (h : a.maintain = false) :
    (jointTransition s a xi).capital = s.capital - 1 := by
  simp [jointTransition, settleStage, financeStage, rightsStage,
    recogniseStage, produceStage, h]

/-- Viability for the joint state. The physical leg needs capital,
the financial leg needs something to pay with, the institutional
leg needs a rule in force, and the coordinational leg needs more
than one agent holding the withdrawal right. The last is a
modelling choice, written down as such: it encodes the claim that
reproduction cannot depend on a single agent's consent. It is not
derived here. -/
def jointViability : Viability JointState where
  physical := fun s => 1 <= s.capital
  financial := fun s => 1 <= s.funds + s.capital
  institutional := fun s => s.rules = true
  coordinational := fun s => 2 <= s.owners

/-- The candidate invariant: enough capital to pay the worst draw
and the enforcement cost, recognition in force, the rule in force,
and at least two owners. -/
def jointInvariant (s : JointState) : Prop :=
  3 <= s.capital ∧ s.recognised = true ∧ s.rules = true ∧ 2 <= s.owners

theorem jointInvariant_vstar (s : JointState) (h : jointInvariant s) :
    vstar jointViability s := by
  obtain ⟨hk, -, hr, ho⟩ := h
  refine ⟨?_, ?_, hr, ho⟩
  · show 1 <= s.capital
    omega
  · show 1 <= s.funds + s.capital
    omega

/-- The invariant is robust: the witness action keeps every
disturbance inside it. -/
theorem jointInvariant_robustPre (s : JointState) (h : jointInvariant s) :
    robustPre jointSystem jointInvariant s := by
  obtain ⟨hk, -, hr, ho⟩ := h
  refine ⟨jointWitnessAction s, jointGamma_nonempty s hk, fun xi => ?_⟩
  show jointInvariant (jointTransition s (jointWitnessAction s) xi)
  have hc : (jointTransition s (jointWitnessAction s) xi).capital = s.capital := by
    simp [jointTransition, settleStage, financeStage, rightsStage,
      recogniseStage, produceStage, jointWitnessAction]
  have hw : (jointTransition s (jointWitnessAction s) xi).owners = s.owners := by
    simp [jointTransition, settleStage, financeStage, rightsStage,
      recogniseStage, produceStage, jointWitnessAction]
  have hrec : (jointTransition s (jointWitnessAction s) xi).recognised = true := by
    simp [jointTransition, settleStage, financeStage, rightsStage,
      recogniseStage, produceStage, jointWitnessAction]
  have hru : (jointTransition s (jointWitnessAction s) xi).rules = true := by
    simp [jointTransition, settleStage, financeStage, rightsStage,
      recogniseStage, produceStage, jointWitnessAction]
  exact ⟨by rw [hc]; exact hk, hrec, hru, by rw [hw]; exact ho⟩

/-- T3, the two-owner witness: any state with three units of
capital, recognition and the rule in force, and two owners, lies
in the robust viability kernel of the joint system. The economy
reproduces itself against every disturbance, period after period,
with no agent outside the model supplying anything. -/
theorem joint_two_owner_kernel (s : JointState) (h : jointInvariant s) :
    kernelR jointSystem jointViability s :=
  kernelR_greatest jointSystem jointViability jointInvariant
    jointInvariant_vstar jointInvariant_robustPre s h

/-- A concrete sprint: capital 3, no financial stock, one claim,
two owners, recognised, rule in force. -/
def twoOwnerState : JointState where
  capital := 3
  funds := 0
  claims := 1
  owners := 2
  recognised := true
  rules := true

theorem twoOwnerState_kernel :
    kernelR jointSystem jointViability twoOwnerState :=
  joint_two_owner_kernel twoOwnerState ⟨by decide, rfl, rfl, by decide⟩

/-- T3, the boundary: viable today, outside the kernel. With one
unit of capital and nothing in the financial stock, every
admissible action must skip maintenance, because the worst-case
bill plus enforcement cannot be covered. Capital then falls to
zero and the physical leg fails. The state satisfies Vstar and is
not in the kernel, so here too the kernel is a proper subset. -/
def boundaryState : JointState where
  capital := 1
  funds := 0
  claims := 0
  owners := 2
  recognised := true
  rules := true

theorem joint_boundary_not_kernel :
    vstar jointViability boundaryState ∧
      ¬ kernelR jointSystem jointViability boundaryState := by
  constructor
  · exact ⟨Nat.le_refl 1, Nat.le_refl 1, rfl, Nat.le_refl 2⟩
  · intro h
    obtain ⟨a, ha, hall⟩ := (h 1).2
    have hb := ha Actor.household
    simp only [actorConstraint, boundaryState] at hb
    have hnext := (hall true).1
    cases hm : a.maintain with
    | true =>
        simp only [worstMaintenance, hm, ite_true] at hb
        omega
    | false =>
        simp [jointSystem, jointTransition, settleStage, financeStage,
          rightsStage, recogniseStage, produceStage, boundaryState, hm,
          jointViability] at hnext

/-- A single-owner economy is outside Vstar by the coordinational
leg, so it is outside the kernel whatever its capital. -/
theorem joint_single_owner_not_vstar (s : JointState) (h : s.owners <= 1) :
    ¬ vstar jointViability s := by
  intro hv
  have := hv.2.2.2
  simp [jointViability] at this
  omega

/-- Ownership as a bundle: each of the first `n` agents holds every
right over the asset except alienation. Nobody can sell the
economy out from under its owners, which is what the
coordinational leg asks for. -/
def ownerBundle (n : Nat) : RightsBundle Nat Unit :=
  fun _ agent r => agent < n ∧ r ≠ BundleRight.alienation

theorem ownerBundle_consistent (n : Nat) : BundleConsistent (ownerBundle n) :=
  fun _ _ h => absurd rfl h.2

theorem ownerBundle_two_withdraw :
    ownerBundle 2 () 0 BundleRight.withdrawal ∧
      ownerBundle 2 () 1 BundleRight.withdrawal := by
  constructor <;> exact ⟨by decide, by decide⟩

/-- M3 / T4 (2026-12-25): the open-world recursive-viability
interface, stated here in core Lean so the joint system can be
read in its terms. A set is recursively safe when every state in
it is safe now and has an admissible action keeping every
disturbance inside the set. -/
structure OwrvSystem (S A Xi : Type) where
  safe : S -> Prop
  admissible : S -> A -> Prop
  next : S -> A -> Xi -> S

def OwrvRecursive {S A Xi : Type} (o : OwrvSystem S A Xi)
    (B : S -> Prop) : Prop :=
  ∀ s, B s -> o.safe s ∧ ∃ a, o.admissible s a ∧ ∀ xi, B (o.next s a xi)

/-- Any correspondence system with a viability requirement is such
an interface. -/
def ofCorr {S A Xi : Type} (sys : CorrSystem S A Xi) (v : Viability S) :
    OwrvSystem S A Xi where
  safe := vstar v
  admissible := sys.actions
  next := sys.transition

/-- T4: recursive safety instantiates to the robust kernel. Every
recursively safe set of the interface built from a correspondence
system lies inside that system's kernel, which is the greatest
such set. -/
theorem owrvRecursive_subset_kernelR {S A Xi : Type}
    (sys : CorrSystem S A Xi) (v : Viability S) (B : S -> Prop)
    (h : OwrvRecursive (ofCorr sys v) B) (s : S) (hs : B s) :
    kernelR sys v s :=
  kernelR_greatest sys v B (fun t ht => (h t ht).1)
    (fun t ht => (h t ht).2) s hs

/-- The joint invariant read as recursive safety. -/
theorem joint_invariant_recursive :
    OwrvRecursive (ofCorr jointSystem jointViability) jointInvariant :=
  fun s hs => ⟨jointInvariant_vstar s hs, jointInvariant_robustPre s hs⟩

/-- The two-owner witness again, this time through the interface,
which is what makes the instantiation more than a definition. -/
theorem joint_two_owner_kernel_via_owrv (s : JointState)
    (h : jointInvariant s) : kernelR jointSystem jointViability s :=
  owrvRecursive_subset_kernelR jointSystem jointViability jointInvariant
    joint_invariant_recursive s h

/-- One-step unfolding for the robust kernel, sufficient direction:
viable now, plus one admissible action whose every disturbance
lands in the kernel, puts the state in the kernel. -/
theorem kernelR_unfold_sufficient {S A Xi : Type} (sys : CorrSystem S A Xi)
    (v : Viability S) (s : S) (hv : vstar v s)
    (h : ∃ a, sys.actions s a ∧
      ∀ xi, kernelR sys v (sys.transition s a xi)) :
    kernelR sys v s := by
  intro n
  induction n with
  | zero => exact hv
  | succ n ih =>
    obtain ⟨a, ha, hall⟩ := h
    exact ⟨ih, a, ha, fun xi => hall xi n⟩

/-- The converse needs one action to work at every horizon at
once, which in general requires a compactness argument. Where the
correspondence admits at most one action per state it is
immediate, and that covers the embedded deterministic system. -/
theorem kernelR_unfold_of_unique {S A Xi : Type} (sys : CorrSystem S A Xi)
    (v : Viability S) (pick : S -> A)
    (huniq : ∀ (s : S) (a : A), sys.actions s a -> a = pick s)
    (s : S) (h : kernelR sys v s) :
    vstar v s ∧ sys.actions s (pick s) ∧
      ∀ xi, kernelR sys v (sys.transition s (pick s) xi) := by
  refine ⟨h 0, ?_, ?_⟩
  · obtain ⟨a, ha, -⟩ := (h 1).2
    have hp := huniq s a ha
    rw [← hp]
    exact ha
  · intro xi n
    obtain ⟨a, ha, hall⟩ := (h (n + 1)).2
    have hp := huniq s a ha
    rw [← hp]
    exact hall xi


/-! Maximising over the joint correspondence itself (shared-state
remainder). The abstract finite-list maximiser
(`JointGammaMaximising.lean`, branch
`closure-next47-maximising-gamma`) does not apply to `jointGamma`:
its admissible list is supplied, not proved equal to the
correspondence. This section closes that identification for one
stated objective, consumption, over the whole correspondence at a
shared state, and prices maintenance exactly.

Headline: a consumption-maximising admissible action exists at
every shared state, and every such maximiser skips maintenance and
recognition, so capital falls by one unit under every disturbance
(`joint_unmaintained_decays`, reused). Maximising consumption over
`jointGamma` alone therefore does not reproduce the economy: the
objective, not feasibility, is what must change. Among maintaining
admissible actions the best consumption is exactly three units
less -- the worst-case maintenance bill plus the enforcement cost
-- and that bound is attained whenever a maintaining action is
admissible at all (`joint_maintaining_iff`, reused for the
condition).

NEGATIVE: no consumption maximiser maintains, at any state; the
maintaining optimum is strictly below the unconstrained optimum
whenever both exist. Dropping the maintenance requirement is
exactly what buys the extra three units.

Non-vacuity: at `twoOwnerState` the maximiser consumes 3, does not
maintain, and capital falls to 2; the maintaining optimum consumes
0 there.

Status: PARTIAL. The objective (consumption) is supplied, not
derived from preferences or welfare; the other actors' objectives,
a maximiser for an arbitrary objective over `jointGamma`, any
equilibrium or clearing claim, and M5 remain open. -/

/-- Admissibility bounds consumption by the shared state's
resources: the household leg of `jointGamma`. -/
theorem consume_le_of_jointGamma (s : JointState) (a : JointAction)
    (h : jointGamma s a) : a.consume <= s.capital + s.funds := by
  have hb := h Actor.household
  simp only [actorConstraint] at hb
  omega

/-- The consumption-maximising action: consume everything, produce
at capacity, maintain nothing, recognise nothing. -/
def consumptionMaximiser (s : JointState) : JointAction where
  consume := s.capital + s.funds
  produce := s.capital
  maintain := false
  recognise := false

theorem consumptionMaximiser_admissible (s : JointState) :
    jointGamma s (consumptionMaximiser s) := by
  intro i
  cases i <;>
    simp [actorConstraint, consumptionMaximiser, worstMaintenance,
      enforcementCost]

/-- A consumption maximiser over the whole joint correspondence
exists at every shared state -- no supplied finite list. -/
theorem exists_consumption_maximiser (s : JointState) :
    ∃ a, jointGamma s a ∧
      ∀ b, jointGamma s b -> b.consume <= a.consume :=
  ⟨consumptionMaximiser s, consumptionMaximiser_admissible s,
    fun b hb => consume_le_of_jointGamma s b hb⟩

/-- NEGATIVE / conflict: every consumption-maximising admissible
action skips maintenance and recognition, and capital falls by one
unit under every disturbance. Consumption maximisation over
`jointGamma` alone does not reproduce the economy. -/
theorem consumption_maximiser_no_maintenance_NEGATIVE
    (s : JointState) (a : JointAction) (h : jointGamma s a)
    (hmax : ∀ b, jointGamma s b -> b.consume <= a.consume) :
    a.maintain = false ∧ a.recognise = false ∧
      ∀ xi, (jointTransition s a xi).capital = s.capital - 1 := by
  have hge := hmax (consumptionMaximiser s)
    (consumptionMaximiser_admissible s)
  have hle := consume_le_of_jointGamma s a h
  have hb := h Actor.household
  simp only [actorConstraint, consumptionMaximiser] at hb hge
  have hm : a.maintain = false := by
    cases hmv : a.maintain with
    | false => rfl
    | true =>
        simp [worstMaintenance, hmv] at hb
        omega
  have hr : a.recognise = false := by
    cases hrv : a.recognise with
    | false => rfl
    | true =>
        simp [enforcementCost, hrv] at hb
        omega
  exact ⟨hm, hr, fun xi => joint_unmaintained_decays s a xi hm⟩

/-- The maintaining optimum: consume everything left after the
worst-case maintenance bill and the enforcement cost. -/
def maintainingMaximiser (s : JointState) : JointAction where
  consume := s.capital + s.funds - 3
  produce := s.capital
  maintain := true
  recognise := true

/-- Maintenance costs exactly three units of consumption: whenever
a maintaining action is admissible at all, the maintaining optimum
is admissible, no maintaining admissible action consumes more, and
it consumes exactly three less than the unconstrained maximiser. -/
theorem maintaining_optimum_costs_three (s : JointState)
    (hc : 3 <= s.capital + s.funds) (hk : 1 <= s.capital) :
    jointGamma s (maintainingMaximiser s) ∧
    (∀ b, jointGamma s b -> b.maintain = true ->
      b.consume <= (maintainingMaximiser s).consume) ∧
    (consumptionMaximiser s).consume =
      (maintainingMaximiser s).consume + 3 := by
  refine ⟨?_, ?_, ?_⟩
  · intro i
    cases i <;>
      simp [actorConstraint, maintainingMaximiser, worstMaintenance,
        enforcementCost] <;> omega
  · intro b hb hbm
    have hbb := hb Actor.household
    have hr := hb Actor.supplier hbm
    simp only [actorConstraint, maintainingMaximiser, worstMaintenance,
      enforcementCost, hbm, hr, ite_true] at hbb ⊢
    omega
  · simp [consumptionMaximiser, maintainingMaximiser]
    omega

/-- Non-vacuity at the landed two-owner witness state: the
consumption maximiser consumes 3 and capital falls to 2, while the
maintaining optimum consumes 0 -- the three-unit price, concretely. -/
theorem maximiser_witness_twoOwnerState :
    (consumptionMaximiser twoOwnerState).consume = 3 ∧
    (maintainingMaximiser twoOwnerState).consume = 0 ∧
    ∀ xi, (jointTransition twoOwnerState
      (consumptionMaximiser twoOwnerState) xi).capital = 2 := by
  obtain ⟨-, -, hdecay⟩ :=
    consumption_maximiser_no_maintenance_NEGATIVE twoOwnerState
      (consumptionMaximiser twoOwnerState)
      (consumptionMaximiser_admissible twoOwnerState)
      (fun b hb => consume_le_of_jointGamma twoOwnerState b hb)
  refine ⟨rfl, rfl, fun xi => ?_⟩
  rw [hdecay xi]
  rfl


end EndogenousReproduction

#print axioms EndogenousReproduction.EconomicState
#print axioms EndogenousReproduction.System
#print axioms EndogenousReproduction.step
#print axioms EndogenousReproduction.path
#print axioms EndogenousReproduction.path_zero
#print axioms EndogenousReproduction.path_succ
#print axioms EndogenousReproduction.path_step_succ
#print axioms EndogenousReproduction.path_add
#print axioms EndogenousReproduction.Viability
#print axioms EndogenousReproduction.vstar
#print axioms EndogenousReproduction.pre
#print axioms EndogenousReproduction.viabilityIter
#print axioms EndogenousReproduction.kernel
#print axioms EndogenousReproduction.kernel_subset_vstar
#print axioms EndogenousReproduction.kernel_invariant
#print axioms EndogenousReproduction.kernel_iff
#print axioms EndogenousReproduction.kernel_greatest
#print axioms EndogenousReproduction.kernel_path_kernel
#print axioms EndogenousReproduction.kernel_path_vstar
#print axioms EndogenousReproduction.HasBuffer
#print axioms EndogenousReproduction.hasBuffer_zero
#print axioms EndogenousReproduction.hasBuffer_mono
#print axioms EndogenousReproduction.BufferedKernel
#print axioms EndogenousReproduction.bufferedKernel_kernel
#print axioms EndogenousReproduction.upstream_choosing_transition
#print axioms EndogenousReproduction.downstream_irrelevant_if_transition_ignores_action
#print axioms EndogenousReproduction.Meaning
#print axioms EndogenousReproduction.meaning_relational
#print axioms EndogenousReproduction.CapitalAccount
#print axioms EndogenousReproduction.ExampleState
#print axioms EndogenousReproduction.exampleEconomy
#print axioms EndogenousReproduction.exampleTransition
#print axioms EndogenousReproduction.exampleSystem
#print axioms EndogenousReproduction.same_initial_capital
#print axioms EndogenousReproduction.different_recognition
#print axioms EndogenousReproduction.maintained_capital
#print axioms EndogenousReproduction.decaying_capital
#print axioms EndogenousReproduction.economies_diverge
#print axioms EndogenousReproduction.negativeSystem
#print axioms EndogenousReproduction.negativeViability
#print axioms EndogenousReproduction.negative_whole_domain_closure_false
#print axioms EndogenousReproduction.negative_vstar_not_subset_kernel
#print axioms EndogenousReproduction.witnessSystem
#print axioms EndogenousReproduction.witnessViability
#print axioms EndogenousReproduction.witness_package
#print axioms EndogenousReproduction.CorrSystem
#print axioms EndogenousReproduction.robustPre
#print axioms EndogenousReproduction.viabilityIterR
#print axioms EndogenousReproduction.kernelR
#print axioms EndogenousReproduction.kernelR_subset_vstar
#print axioms EndogenousReproduction.kernelR_greatest
#print axioms EndogenousReproduction.kernelR_finite_robust
#print axioms EndogenousReproduction.embedSystem
#print axioms EndogenousReproduction.embed_viabilityIter
#print axioms EndogenousReproduction.embed_kernel_iff
#print axioms EndogenousReproduction.BundleRight
#print axioms EndogenousReproduction.RightsBundle
#print axioms EndogenousReproduction.BundleConsistent
#print axioms EndogenousReproduction.bundleConsistent_of_subset
#print axioms EndogenousReproduction.fullBundle_consistent
#print axioms EndogenousReproduction.supplierPayment
#print axioms EndogenousReproduction.supplierCost
#print axioms EndogenousReproduction.supplierMaintains
#print axioms EndogenousReproduction.supplierAction
#print axioms EndogenousReproduction.supplierMaintains_iff_recognised
#print axioms EndogenousReproduction.supplierAction_eq_true_iff
#print axioms EndogenousReproduction.derivedTransition
#print axioms EndogenousReproduction.derivedSystem
#print axioms EndogenousReproduction.derived_maintained_capital
#print axioms EndogenousReproduction.derived_decaying_capital
#print axioms EndogenousReproduction.derived_economies_diverge
#print axioms EndogenousReproduction.produceStep
#print axioms EndogenousReproduction.recogniseStep
#print axioms EndogenousReproduction.settleStep
#print axioms EndogenousReproduction.ruleUpdate
#print axioms EndogenousReproduction.ruleUpdate_keeps_true
#print axioms EndogenousReproduction.ruleUpdate_adopts_recognised
#print axioms EndogenousReproduction.escTransition
#print axioms EndogenousReproduction.escSystem
#print axioms EndogenousReproduction.escTransition_claims
#print axioms EndogenousReproduction.esc_claims
#print axioms EndogenousReproduction.escViability
#print axioms EndogenousReproduction.escInvariant
#print axioms EndogenousReproduction.esc_recognised_kernel
#print axioms EndogenousReproduction.corrNegative
#print axioms EndogenousReproduction.corr_negative_not_kernel
#print axioms EndogenousReproduction.corrWitness
#print axioms EndogenousReproduction.trivialViability
#print axioms EndogenousReproduction.corrWitness_kernel
#print axioms EndogenousReproduction.Actor
#print axioms EndogenousReproduction.JointAction
#print axioms EndogenousReproduction.JointState
#print axioms EndogenousReproduction.maintenanceCost
#print axioms EndogenousReproduction.worstMaintenance
#print axioms EndogenousReproduction.enforcementCost
#print axioms EndogenousReproduction.maintenanceCost_le_worst
#print axioms EndogenousReproduction.actorConstraint
#print axioms EndogenousReproduction.jointGamma
#print axioms EndogenousReproduction.produceStage
#print axioms EndogenousReproduction.recogniseStage
#print axioms EndogenousReproduction.rightsStage
#print axioms EndogenousReproduction.financeStage
#print axioms EndogenousReproduction.settleStage
#print axioms EndogenousReproduction.jointTransition
#print axioms EndogenousReproduction.jointSystem
#print axioms EndogenousReproduction.jointWitnessAction
#print axioms EndogenousReproduction.jointGamma_nonempty
#print axioms EndogenousReproduction.idleAction
#print axioms EndogenousReproduction.maintainingAction
#print axioms EndogenousReproduction.jointGamma_idle
#print axioms EndogenousReproduction.joint_maintaining_iff
#print axioms EndogenousReproduction.joint_settlement_exact
#print axioms EndogenousReproduction.joint_participation
#print axioms EndogenousReproduction.joint_rules_persist
#print axioms EndogenousReproduction.joint_rules_adopt
#print axioms EndogenousReproduction.joint_claims_accumulate
#print axioms EndogenousReproduction.joint_unmaintained_decays
#print axioms EndogenousReproduction.jointViability
#print axioms EndogenousReproduction.jointInvariant
#print axioms EndogenousReproduction.jointInvariant_vstar
#print axioms EndogenousReproduction.jointInvariant_robustPre
#print axioms EndogenousReproduction.joint_two_owner_kernel
#print axioms EndogenousReproduction.twoOwnerState
#print axioms EndogenousReproduction.twoOwnerState_kernel
#print axioms EndogenousReproduction.boundaryState
#print axioms EndogenousReproduction.joint_boundary_not_kernel
#print axioms EndogenousReproduction.joint_single_owner_not_vstar
#print axioms EndogenousReproduction.ownerBundle
#print axioms EndogenousReproduction.ownerBundle_consistent
#print axioms EndogenousReproduction.ownerBundle_two_withdraw
#print axioms EndogenousReproduction.OwrvSystem
#print axioms EndogenousReproduction.OwrvRecursive
#print axioms EndogenousReproduction.ofCorr
#print axioms EndogenousReproduction.owrvRecursive_subset_kernelR
#print axioms EndogenousReproduction.joint_invariant_recursive
#print axioms EndogenousReproduction.joint_two_owner_kernel_via_owrv
#print axioms EndogenousReproduction.kernelR_unfold_sufficient
#print axioms EndogenousReproduction.kernelR_unfold_of_unique
#print axioms EndogenousReproduction.consume_le_of_jointGamma
#print axioms EndogenousReproduction.consumptionMaximiser
#print axioms EndogenousReproduction.consumptionMaximiser_admissible
#print axioms EndogenousReproduction.exists_consumption_maximiser
#print axioms EndogenousReproduction.consumption_maximiser_no_maintenance_NEGATIVE
#print axioms EndogenousReproduction.maintainingMaximiser
#print axioms EndogenousReproduction.maintaining_optimum_costs_three
#print axioms EndogenousReproduction.maximiser_witness_twoOwnerState
