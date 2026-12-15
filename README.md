# The Shehzad Equation: Endogenous Reproduction

The formula in this repository is called **the Shehzad Equation**:

**S(t+1) = T(S(t), Γ(S(t)))**

Viability: **S(0) ∈ V∞ = ⋂ₙ Vₙ**, where **Vₙ₊₁ = Vₙ ∩ Pre(Vₙ)**.

A general theory of how systems — cells, minds, households, economies,
civilisations — reproduce themselves or hollow out while appearing
healthy.

Author: Shehzad Ahmed, Dhaka.

## The Shehzad Equation

Tomorrow's system is a function of today's complete state and today's
actions — and the actions themselves are generated inside the system,
not handed to it from outside.

- **S(t) — state.** Everything about the system now that matters for
  its future. For an economy: productive capacity, technology,
  ownership, claims, recognised events, rules, financial stocks. For a
  cell: membrane, chemistry, reserves. For a person: body, memory,
  habits, buffer, relationships. The state grows a component whenever
  a negative result proves the future depends on something the state
  did not record.
- **Γ(S(t)) — derived actions.** The decision architecture inside the
  system: prices, contracts, voting, habits, deliberation, chemotaxis.
  The crucial word is *derived*. A supplied allocation assumes the
  coordination the theory is supposed to prove.
- **T — transition.** What happens to actions: production, recognition,
  finance, allocation, transfer, enforcement, rule revision. Power is
  control of these conversion layers. Contestability — an appeal route
  outside each layer — is the safeguard.
- **V∞ — viability kernel.** The set of starting states from which an
  infinite viable path exists. It is strictly smaller than the set of
  states that merely look feasible today. The gap is where crises
  incubate.
- **Buffer.** Distance to the kernel boundary: reserves, redundancy,
  slack, contestability. Buffer decides whether a shock is a lesson
  or a liquidation.
- **Upstream agency.** Choosing T and tomorrow's S rather than fighting
  today's action. Personal scale: environment design. Institutional
  scale: constitutional design. It compounds because T applies every
  period, while willpower must be re-spent every period.

## Three faces, one recursion

1. **Biological.** Autopoiesis, relational meaning, predictive
   compression, affective valuation, agency, reflexivity, self-model,
   and a proposed five-capacity architecture: Skin, Two Memories,
   Spotlight, Brake, Watcher. See [FIVE_ORGANS.md](FIVE_ORGANS.md)
   and [MEANING.md](MEANING.md).
2. **Economic.** The Theory of Endogenous Economic Reproduction
   (TEER): an economy must reproduce productive capacity, ownership,
   claims, coordination, and institutions through its own processes.
   Interest-free finance and post-wage income are regimes inside the
   theory, not destinations. See [ECONOMY.md](ECONOMY.md).
3. **Personal.** Upstream agency, buffer, externalised records, forced
   reconciliation with reality. See [AGENCY.md](AGENCY.md).

## Documents

| File | Contents |
|---|---|
| [FORMULA.md](FORMULA.md) | Full derivation of each term |
| [EMERGENCE.md](EMERGENCE.md) | How iteration creates complexity |
| [GRADIENT.md](GRADIENT.md) | Gradient as low-entropy loan; five organs as budget office |
| [MEANING.md](MEANING.md) | Relational meaning, intelligence, emotion |
| [AGENCY.md](AGENCY.md) | Upstream agency, free will, reflexivity |
| [FIVE_ORGANS.md](FIVE_ORGANS.md) | Five capacities, hypotheses, ablation |
| [ECONOMY.md](ECONOMY.md) | TEER, ESC, propositions P1–P9, kernel |
| [FAILURE_AND_REMEDY.md](FAILURE_AND_REMEDY.md) | Ledger detaching from shelf; checkability |
| [CONSCIOUSNESS.md](CONSCIOUSNESS.md) | Self-model, ego, open hypotheses |
| [EMPIRICAL.md](EMPIRICAL.md) | Empirical programme: direct measurement, switchable upkeep, forced-mapping tests |
| [STATUS.md](STATUS.md) | Honest status: proved, partial, open |
| [ROADMAP.md](ROADMAP.md) | Closure, two-sector model, TEER gates |
| [GLOSSARY.md](GLOSSARY.md) | Terms defined once |

## Honest status in one paragraph

The architecture is mapped. The derivation is incomplete and the
evidence is thin. Formal work: 1,136 Lean modules pushed in the main
programme (stages to 1290), labelled 505 PROVED / 153 PARTIAL /
22 NEGATIVE across 680 labelled stages; a companion library with
2,039 audited theorems; drafts for stages 1291–1366 held separate and
not integrated. Continuous integration is not yet green on the main
branch and nothing new has been published as a release. Open pieces:
endogenous rules, ownership as rights bundles, a joint derived action
map on one shared state, ablation evidence, and empirical contact.
See [STATUS.md](STATUS.md). Nothing in this repository should be read
as claiming more than that.

## Method

Derive, do not supply. Label honestly: PROVED only where proved,
PARTIAL where a key object is supplied or restricted, OPEN where not
established, NEGATIVE where a counterexample is the result. Every main
result ships with a non-vacuity witness: an explicit instance where
all hypotheses hold. Simulations are not proofs. Proofs are not
evidence that assumptions describe the world. Trust systems that catch
errors, not assurances.

## Lean code

[Formula.lean](Formula.lean) states the whole formula together in one
standalone Lean 4 file, core Lean only, no imports: state components,
derived actions Gamma, transition T, step and path, the four viability
legs and their intersection, the predecessor operator, the kernel as
intersection of iterates with invariance and greatest-fixed-point
characterisation, buffer, upstream agency, relational meaning, the
two-economies counterexample (K = 100 maintained against decay
100 * (9/10)^t), a NEGATIVE showing whole-domain closure is false, and
a non-vacuity witness. It compiles with `lean Formula.lean` and its
axiom audit uses only standard axioms. Status PARTIAL: Gamma and T are
parameters there, not yet derived jointly on one shared economic state.
