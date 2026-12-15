# Narrow Real-Data Prediction: Design

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Design only. No results claimed. This document fixes, in advance,
one narrow discriminating prediction to test on real data, against
a simpler baseline, so the framework can fail in public.

## Why narrow
The formula S(t+1) = T(S(t), Gamma(S(t))) with a viability kernel
fits cells, markets, persons and civilisations. A skeleton that
accommodates every outcome explains none. It earns its keep only
where it forbids something specific. Simulations (Studies 1-17)
validate design logic and measurement; they are not evidence about
real systems. One real-data pass against a plain baseline would
matter more than another simulation.

## Primary prediction (registered in advance)
Regime-dependent memory beats fixed memory only when the regime
dwell time is long, and harms when dwell is short.

Formally: let a forecasting/allocation system carry a memory
parameter (decay rate on past observations). Compare three
variants on identical data and identical everything else:
(a) fixed fast decay, (b) fixed slow decay, (c) decay adapted to
estimated regime dwell time (slow when dwell is long, fast with
forgetting when dwell is short).
Prediction: (c) beats the better of (a) and (b) out-of-sample in
long-dwell periods, and (b) underperforms (a) in short-dwell
periods. The interaction (dwell x memory) is the claim, not a
main effect of memory.

This is the real-data version of Studies 5-7, where memory harmed
at every finite dwell in simulation and paid only in a constant
regime. If real data show no interaction, or slow memory winning
uniformly, the framework's memory claim is wrong in the domain
that matters.

## Secondary prediction (one only)
Audit lag predicts detachment failure: systems/periods where the
recorded state is reconciled to physical/settled state less
frequently show larger subsequent correction shocks (write-downs,
restatements, forced liquidations), controlling for size and
volatility. This is the real-data version of Study 16. It is
secondary and does not rescue a failed primary.

## Data
First choice: the operator's own live trading/allocation systems
with their full decision logs, if access is granted, because
memory parameters, audit/reconciliation times, and outcomes are
directly recorded rather than inferred. Fallback: public market
data with a fully specified strategy whose only free component is
the memory decay rule. No hand-mapped capacities: every variable
is measured from logs or prices, with units stated. If neither
data source is available, the test is not run and no claim is
made; simulation is not a substitute.

## Protocol
1. Freeze this design and hash it before touching outcome data.
2. Split data chronologically: first 60% for estimating dwell
   regimes and the adaptation rule, final 40% untouched holdout.
   No tuning on holdout; one evaluation.
3. Baseline is the better of fixed-fast and fixed-slow on the
   training split, chosen before holdout is opened. The adaptive
   variant must beat that baseline, not a straw man.
4. Primary family: two tests (adaptive vs baseline in long
   dwell; slow vs fast in short dwell), Bonferroni alpha 0.05.
   Secondary audit-lag test reported separately, exploratory
   unless it survives its own correction. All other contrasts
   BH FDR q=0.05 and labelled exploratory.
5. Report effect sizes with confidence intervals, not only
   p-values. Report ceiling/floor/saturation defects rather than
   retuning. Report transaction costs and capacity constraints;
   a gross-of-cost win that dies net of costs is a failure.
6. Negative controls: shuffled regime labels (dwell estimates
   permuted) must destroy the adaptive advantage; if it survives
   shuffling, the advantage is an artefact.

## Falsification
- No dwell x memory interaction on holdout: memory claim
  withdrawn to simulation-only.
- Adaptive variant wins everywhere including short dwell:
  the specific regime story is wrong even if adaptation helps;
  report as falsified as registered.
- Advantage survives shuffled controls: artefact; withdraw.
- Win gross but not net of costs: failure for practical purposes.
Any of these is published in the same place a success would be.

## What a pass would and would not show
A pass would show one framework-derived, pre-registered,
interaction-shaped prediction beating a simpler baseline on real
data once. It would not show the formula is true in general, that
five organs are necessary, that markets think, or anything about
consciousness. A fail would narrow the programme honestly, which
is the point of registering it.
