# Emergence: Complexity from Iteration

Emergence is what T does when iterated: structure appears at a level
where no rule mentions it.

## Canonical examples

- **Glider.** Four rules about live neighbours; nothing about moving.
  Five cells walk across the grid keeping their shape.
- **Flock.** Separation, alignment, cohesion; no bird knows the shape
  of the flock, yet the flock turns and splits as one body. Real
  starlings track only a handful of neighbours each.
- **Colony.** No ant is in charge; interaction rates alone produce
  foraging, building, defence.
- **Internal board.** A model trained only to predict the next move
  in a board game, from move lists alone, develops an internal
  representation of the board — stored from the player's perspective,
  mine versus theirs — that can be probed and edited; editing it
  changes the moves predicted. Nobody programmed a board. Predicting
  well required representing the world generating the moves.
- **Brain.** No neuron understands a sentence; tens of billions of
  them, wired together, do.

## Building blocks plus rules

Emergent systems have combinable building blocks and rules for their
interaction. Combinations explode: n bits give 2^n strings; words give
sentences never before spoken; cells give organs, organisms,
societies. Most combinations are uninteresting. Some are gliders.
The creative power of a system is mostly in its combinations, which
is why exhaustively pre-specifying outcomes is impossible and why
design must work at the level of rules.

Blocks made of blocks: atoms, chemicals, cells, organs, organisms,
institutions. Each layer is emergent from below and a building block
above. The formula S(t+1) = T(S(t), Γ(S(t))) applies at each layer
with different state components; that is the sense in which it is one
theory rather than an analogy.

## Regimes of behaviour

Iterated rule systems fall into broad regimes: homogeneous and static;
periodic and predictable; chaotic and structureless; and the
interesting fourth regime — a mix of order and randomness where stable
local structures (gliders, membranes, institutions) form and persist.
Phase transitions move systems between regimes suddenly: water at
99°C and at 100°C is the same substance in different complexity
classes. Viability boundaries are phase boundaries of this kind.

Complexity is not maximum entropy. Randomness is not organisation.
Emergent structures are often *simpler* than their parts: a baseball
is described by position, velocity, and spin, though its atoms are
countless. Organisation permits compression. That is the bridge to
intelligence as predictive compression (MEANING.md).

## Computational irreducibility

For many iterated systems there is no shortcut: the only way to know
the state after n steps is to run n steps. Sensitivity compounds the
problem — one cell different, eventually a different world. Two
consequences for method:

1. Proof, simulation, and experiment have distinct jobs. Proof
   establishes properties for all paths in a stated class. Simulation
   explores paths too large for closed form. Experiment decides
   whether the class describes reality. None substitutes for another.
2. Design by emergence: choose building blocks and rules, then
   discover consequences. You do not get to specify emergent
   behaviour directly — only the T that generates it. Hence buffers,
   monitoring, and contestability matter more than blueprints. This
   is upstream agency at system scale (AGENCY.md).

## The mirage warning

Apparent emergence can be manufactured by measurement. Score a
steadily improving system with an all-or-nothing rule and the curve
shows a cliff where the underlying skill climbed smoothly. Re-score
with partial credit and the cliff becomes a slope. The lesson
generalises: check the instrument before believing the phenomenon.
It is the same warning as a vacuous theorem (proved, but hypotheses
impossible) and a green ledger over a dying shelf. See
FAILURE_AND_REMEDY.md.

## What emergence does not prove

Emergence proves that simple recursive rules generate structure nobody
put in. It does not prove that any particular architecture — five
organs, a specific constitution, a specific market design — is
necessary. Necessity is established by ablation and comparison, not
by exhibiting a working instance. It does not prove consciousness,
and it does not prove that broad ownership or any other desirable
pattern emerges without design. Those are separate claims with
separate evidence requirements.
