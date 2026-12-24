# Study 15 Pre-registration: Upstream Agency vs Willpower

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 15 run. No tuning after run.
Simulation only. No claim about real persons.

## Question
Upstream agency: redesign conditions for the future self (remove
temptation, defaults, commitment) vs downstream willpower (resist
each exposure, depleting). Which preserves viability, at what cost,
and when is redesign not worth it?

## Design
800 paired seeds, horizon 250. Buffer/health H0=10, income 0.06/step,
temptation events Poisson rate r, loss 0.9 if yielded, resist cost
0.05 and willpower W depletes 0.08 per resist, recovers 0.02/step,
resist success prob logistic in W. Death H<=0 (absorbing, H floored).
Arms, equalised where applicable:
- neither: no resist effort, no redesign.
- willpower: resist each event.
- upstream: pay 1.5 upfront, temptation rate x0.25, no resist effort.
- upstream+willpower: pay 1.5, rate x0.25, resist remaining.
- upstream_decay: pay 1.5, rate multiplier drifts 0.25 back to 1
  linearly over horizon (environment reverts), resist remaining.
- upstream_maintained: pay 1.5 + 0.008/step maintenance, rate x0.25
  held, resist remaining.
Environments: low temptation r=0.05, high r=0.35, drift r=0.35 with
rate rising x1.5 over horizon. Outcomes survival, final H among all
(dead=0), total cost (upfront+maintenance+resist costs), yields.

## Primary family (Bonferroni, 5 tests, alpha 0.05, paired)
P1 High temptation: upstream+willpower survival > willpower.
P2 High temptation: willpower-only yield rate rises over time
   (second half > first half, paired).
P3 Upstream advantage (upstream+willpower minus willpower survival)
   larger in high than low temptation.
P4 Low temptation: upstream+willpower net final H (H minus costs)
   not greater than willpower (redesign not worth it when rare).
P5 Drift/high: upstream_maintained survival > upstream_decay.

## Secondary (BH FDR q=0.05, exploratory)
All other arm contrasts per environment, costs, yields.

## Falsification
P1 failing: upstream redesign does not beat willpower here.
P4 failing (upstream still net-better low): cost claim weakened.
Ceiling/floor saturation reported, not retuned.

## Non-claims
Stylised simulation of a mechanism, not psychology evidence.
