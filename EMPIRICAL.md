# Empirical Programme: Testing Without Hand-Mapping

Status: design, not results. Simulation Studies 1-100 have since
been run under this discipline and are reported in the
EMPIRICAL_RESULTS files and STUDIES_28_100_SUMMARY.md; the first
real-data test was falsified as registered
(REAL_DATA_RESULTS.md). The current design for the next step —
real measurement validation, with the integrated memory-benefit
and reflexive-benefit claims withdrawn — is
REAL_MEASUREMENT_VALIDATION.md, which supersedes the sequence
at the end of this document where they differ. Nothing in this document is evidence
yet. It exists because the first round of real-system tests in the
companion viability library mostly failed, and the failures were
instructive: capacities were hand-mapped onto genes, envelope
structures, and bank balance-sheet quantities by analogy, upkeep was
assumed to be a fixed cost whether a capacity was used or not, and
worst-case mathematical necessity was tested as if it were
average-case empirical necessity. Those tests were bound to fail
whether or not the underlying architecture is right, because they
tested a conjunction — theorem *and* guessed mapping *and* cost
assumption — and a failure could not be assigned to any one part.
This programme separates the parts and tests each where it can
actually be falsified.

## Three claims, tested separately

1. **Theorem.** In a stated model, a capacity is necessary or
   sufficient for viability in a stated environment class. Settled
   by proof, not by data.
2. **Bridge.** A measurable quantity in a real system *is* that
   capacity, in stated units, under a stated measurement procedure.
   Settled by measurement validation: dose-response, manipulation
   checks, and invariance across conditions.
3. **Prediction.** With the bridge fixed in advance, the system
   behaves as the theorem's model says, better than simpler models
   say. Settled by held-out data.

No empirical claim is made until its bridge has passed stage 2.
Analogy is not a bridge.

## Capacities measured directly, not hand-mapped

Each capacity is a continuous, measurable quantity with units and a
manipulation, never a label assigned to a gene, department, or
account after the fact.

| Capacity | Direct measurement | Manipulation | Manipulation check |
|---|---|---|---|
| Skin | Influx/leakage rate per unit external concentration; selective ratio between nutrient and threat channels | Membrane / transport perturbation at graded doses; in simulation, channel permeability | Tracer uptake changes; internal state otherwise matched |
| Two Memories | Impulse-response timescales: fit retention after a pulse with one vs two exponentials; fast and slow time constants and amplitudes | Pulse-chase nutrient or signal exposure; priming vs naive histories | Response to identical current input differs by history in the predicted direction |
| Spotlight | Allocation weights over input channels; sensitivity of action to each channel; effective bits per step | Competing signals at controlled ratios; relevance reversal | Allocation shifts before outcome changes |
| Brake | Feedback gain and delay from step response; damping ratio; overshoot under delayed feedback | Delayed or weakened feedback path at graded gain | Step response changes as specified, steady state held fixed |
| Watcher | Residual monitoring: detection latency and false-alarm rate for a planted model error; correction compliance | Sensor drift / stale model injection; monitor disabled vs enabled at equal budget | Detection statistics move; first-order control unchanged |

Rules: dose-response, not present/absent labels, wherever the real
system allows it; the manipulation check must be independent of the
outcome variable; a capacity score computed from the outcome it is
meant to predict is disqualified.

## Switchable upkeep

The fixed-cost assumption is replaced. Each capacity i has an
activation state u_i(t) in [0,1], upkeep cost c_i * u_i(t) drawn on
the reserve, a switching cost, and a reactivation lag. The old
fixed-cost model is the nested special case u_i = 1 always, so the
two can be compared on the same data instead of argued about.

Predictions that separate them:

- In sustained absence of demand, measured upkeep of an idle
  capacity decays toward zero after the switching lag, rather than
  persisting at c_i.
- Reactivation after idle periods carries a measurable lag and a
  transient cost; intermittently demanded capacities therefore show
  hysteresis that a fixed-cost model cannot produce.
- Under intermittent demand, switchable architectures out-survive
  fixed-cost architectures at equal total budget; under constant
  demand the advantage vanishes.

## Forced-mapping predictions

A prediction is forced when the operational definition leaves no
freedom in which mechanism counts as the capacity. The template is
the one earlier prediction that survived contact: regulation is
needed when a cell must switch carbon or nitrogen source — sensing
the change, switching expression, and resuming growth are the
measured mechanism, not an analogy for it.

The programme builds predictions of that type only:

- **Source switch.** Growth-resumption lag after a carbon/nitrogen
  switch increases with measured switching-pathway impairment, dose
  by dose, and is absent when the switch is to an equivalent source
  (negative control).
- **Priming.** A prior pulse shortens response lag to a second pulse
  by an amount predicted by the fitted slow-memory timescale, and
  not by the fast timescale alone.
- **Osmotic / exposure step.** Survival under a step change in
  external concentration tracks measured selective permeability,
  not total uptake.
- **Delayed feedback.** Overshoot and oscillation appear when
  measured feedback delay crosses the stability boundary computed
  from measured gain — a quantitative threshold, registered in
  advance, not a qualitative direction.
- **Planted sensor drift.** Systems with a measured residual monitor
  correct within the registered latency bound; disabling the monitor
  at equal budget removes correction without changing first-order
  response.

Each prediction names its negative control and its alternative
explanations before data are seen.

## The 32-configuration ablation, done properly

In simulation first, where capacities are exact: all 2^5 = 32
configurations, crossed with environment classes (benign, shock,
drift, delayed feedback, lying sensor, burst exposure, scarcity,
regime switch), replicated over seeds, at **equal total budget** —
energy, compute, and upkeep — so that "more capacities" is not
confounded with "more resources".

Alternative architectures are competitors, not afterthoughts: merged
functions, a single generalist controller, single-memory at equal
budget, distributed monitoring, robust control without a Watcher.
If a four-function or generalist architecture matches the
five-capacity system at equal budget in the same environments,
necessity is weakened and that result is published as such.

Outcomes: survival time, recovery time after disturbance, regret
against an oracle, upkeep paid, and a kernel proxy — the fraction
of sampled starting states from which viability is maintained for
the full horizon. Interaction effects (joint removal worse than the
sum of single removals) are estimated from the full factorial, not
asserted.

## Discriminating predictions against simpler models

The architecture earns its keep only where it disagrees with simpler
accounts: a resource-only model (survival is just reserves), a
single-timescale model, a purely reactive controller, standard
growth-law / saturation kinetics, and an optimal generalist. For
each test, the simpler model's prediction is written down first,
with the observation that would favour it. Tests where every model
predicts the same direction are dropped as non-discriminating,
however flattering.

## Data

Public bacterial growth, knockout, and knockdown resources are the
first empirical domain because dose, history, and environment can
be controlled and capacities measured rather than inferred:
single-gene deletion collections, CRISPR-interference knockdown
libraries, transposon-insertion fitness data, growth-curve
repositories, and transcriptomic archives for activation-state
measurement. Yeast deletion data serve as a cross-species holdout,
not a second chance to fit. Exact dataset versions, licences,
download dates, and file hashes are recorded in the protocol
before analysis; no result is quoted from a dataset whose version
is not pinned. Collective and economic systems are deferred until
the bridge methodology has survived in the bacterial domain —
hand-mapping bank or firm quantities onto capacities is precisely
the failure this programme replaces.

## Analysis and falsification

- Pre-registration with an external timestamp, frozen thresholds,
  frozen code and data hashes, and a deviations log. Local-only
  timestamps do not count.
- Holdout by species and by condition, not by random rows, so that
  leakage cannot manufacture generalisation.
- Measurement-error models for capacity estimates; uncertainty in
  the bridge propagates into the prediction instead of being
  hidden.
- Model comparison by held-out predictive performance against the
  named simpler models, with the decision rule registered in
  advance.
- Falsification criteria stated per prediction before data: the
  effect size, sign, or threshold whose absence counts as failure,
  including failure of the bridge itself. Negative results are
  published in the same place as positive ones.

## Sequence

0. Measurement validation for each capacity.
1. Simulation ablation: 32 configurations, equal budget,
   alternative architectures.
2. Bacterial forced-mapping tests, starting with source switch.
3. Cross-species and cross-condition holdout.
4. Only then, collective and economic instantiations — with
   capacities measured, not mapped by analogy.

The claim under test is narrow: five measured functions, switchable
upkeep, and viability as kernel membership predict survival and
adaptation better than simpler models, in stated environments.
Exactly five as a universal law is already refuted formally and is
not being re-claimed here.
