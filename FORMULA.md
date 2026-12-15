# The Shehzad Equation, Term by Term

The Shehzad Equation is the recursion
S(t+1) = T(S(t), Γ(S(t))), with derived actions and viability
judged by membership in the kernel V∞.
Status PARTIAL as an economic model: the abstract recursion is
formalised; joint derivation of Γ and T remains open (STATUS.md).

```
S(t+1) = T(S(t), Γ(S(t)))

Viability:  S(0) ∈ V∞ = ⋂ₙ Vₙ
            V(0)   = V* = V_P ∩ V_F ∩ V_I ∩ V_C
            V(n+1) = V(n) ∩ Pre(V(n))
            Pre(B) = { S : some derived action path takes S into B }
```

## Why a state, and why it keeps growing

S(t) is a sufficient statistic for the future: given S(t) and the
actions it generates, nothing else about history should matter. That
requirement is falsifiable, and it has been falsified repeatedly.
Each falsification added a component:

- Capital alone cannot distinguish an economy that maintains its
  factories from one that lets them decay, because maintenance depends
  on recognised payment rights. Recognition and claims entered S.
- Aggregate capital cannot distinguish broad ownership from
  concentration, and the two diverge: a worker with no capital and no
  issuance right stays without capital. Ownership distribution
  entered S.
- Fixed rules cannot express capture: concentration changes who
  writes the rules. Rules and power must enter S, and their own
  transition is still an open piece (see STATUS.md).

The state is therefore a fossil record of negative results. A theory
whose state never grows is a theory that has not yet met its
counterexamples.

### Economic state

```
S(t) = (K, Z, Ω, C, E, R, M)
K  productive capacity: assets, inventories, infrastructure
Z  technology, knowledge, productive capability
Ω  ownership and control rights over assets
C  contractual claims, obligations, entitlements
E  recorded and institutionally recognised events
R  institutional rules, governance, enforcement
M  monetary and financial stocks, assets, liabilities
```

### Biological and personal states

Cell: membrane integrity, internal chemistry, energy reserves,
receptor state. Person: body, fast and slow memory, habits,
attention, buffer (savings, health, relationships), commitments,
self-model. The components differ; the role is identical — whatever
tomorrow depends on must be recorded today.

## Γ: actions derived, not supplied

Γ is the decision architecture that turns a state into behaviour:
households saving and spending given budgets and expectations; firms
investing given prices and finance; suppliers maintaining or refusing
given payment rights; voters amending or entrenching given ownership
and power; a bacterium tumbling or running given chemical gradients;
a person acting given habits, valuation, and deliberation.

Deriving Γ means proving that actors pursuing their own ends inside
S(t) choose actions that are jointly feasible: budgets balance,
markets clear or ration by a stated rule, contracts are honoured or
default by a stated rule, votes aggregate by a stated rule.

Every *supplied interface* is a place where Γ was replaced by an
assumption: supplied labour, a supplied set of "good" states, a
supplied constitution, supplied participation. Supplied interfaces
are legitimate as named hypotheses. They are not closure. The
programme's central bookkeeping discipline is a supplied-versus-derived
table for every result, so the reader can see exactly which part of Γ
has been earned and which part is still being handed in.

Γ is not one mechanism. Prices, contracts, voting, protocols, and
habits are different Γ designs. The theory does not pick one in
advance; it asks which designs keep the path inside the viability
kernel, for which states, and at whose expense.

## T: the transition, and where power lives

T converts actions into tomorrow's state. In an economy it decomposes
into layers:

```
production → events → evidence → recognition → rights → claims
→ finance → allocation → transfer → settlement → rule revision
```

Each layer decides what passes to the next period. Control of any
layer is a form of power, because each layer can starve or feed the
others regardless of who owns the physical assets. This is developed
as proposition P9 in ECONOMY.md.

In a cell, T is chemistry plus membrane transport. In a person, T is
physiology plus environment plus the consequences of action returning
as new experience. In every case T is partly chosen (upstream agency)
and partly suffered.

## Viability: kernel, gap, buffer

Feasibility today is four conditions:

- V_P physical: resources, energy, maintenance suffice.
- V_F financial: claims can be honoured from real flows.
- V_I institutional: recognition, enforcement, governance function.
- V_C coordinational: derived actions are jointly compatible.

V* = V_P ∩ V_F ∩ V_I ∩ V_C is where the system can operate at all.
But operating today is not reproducing tomorrow. The kernel

```
V∞ = ⋂ₙ Vₙ,   Vₙ₊₁ = Vₙ ∩ Pre(Vₙ)
```

is the set of starting states from which a viable path exists
forever. Formally, V∞ is the greatest fixed point of the predecessor
construction: the union of all "good" sets closed under successors.
A central negative result: whole-domain successor closure is false.
The kernel is a strict subset of the domain; some states that look
fine cannot reproduce. The feasibility gap

```
G = V_P \ V∞
```

contains states that are productive now and doomed later,
indistinguishable by output alone. Crises incubate in G.

**Buffer** is distance to the kernel boundary, in whatever currency
the system uses: cash reserves, spare capacity, redundant suppliers,
health, savings, appeal routes, time. Two systems with identical
flows and different buffers face the same shock in different
positions: one can refuse, wait, and learn; the other must liquidate.

## Fixed points are not enough

A stationary equilibrium S* = T(S*, Γ(S*)) is one point. Viability
is a region and a path property. A system can sit at a fixed point
that is fragile — arbitrarily small shocks exit the kernel — and a
system can be viable without ever settling. The theory therefore
asks kernel questions first (non-emptiness, boundary, buffer,
capture) and equilibrium questions second.

## What the formula does not claim

- It does not claim the pieces are yet one object. T is still
  assembled from parts with interface hypotheses between them.
- It does not claim rules R evolve endogenously in the formal work;
  that derivation is open.
- It does not claim ownership Ω is yet formalised as rights bundles;
  scalar shares are the current formal object.
- It does not claim any real economy has been shown to sit inside
  its kernel. That is empirical work, barely begun.

The formula is both summary and research programme: every term names
work done and work remaining.
