# Empirical Results 15: Upstream Agency vs Willpower

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No claim about real persons.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`a522a19e...`). 800 paired seeds, horizon 250, shared temptation
and resist streams across arms. Arms: neither, willpower
(resist each exposure, depleting), upstream (pay 1.5, temptation
rate x0.25), upstream+willpower, upstream_decay (redesign reverts
over horizon), upstream_maintained (maintenance cost holds it).
Low (r=0.05), high (r=0.35) and drift environments. Primary
family of 5, Bonferroni; secondary BH FDR, exploratory.
Disclosure: net H subtracts costs already deducted from H during
the run, so net figures double-count cost; P4 also holds on raw
final H (23.76 willpower vs 23.24 upstream+willpower, low).

## Data
Survival: low temptation all arms 0.999-1.000 (ceiling). High:
neither 0.000, willpower 0.028, upstream 0.781,
upstream+willpower 1.000, upstream_decay 0.980,
upstream_maintained 1.000. Drift: willpower 0.000, upstream
0.359, upstream+willpower 1.000, upstream_decay 0.428,
upstream_maintained 1.000.
- P1 confirmed: high temptation upstream+willpower survival
  exceeds willpower by 0.973, 95% CI [0.961, 0.984],
  Bonferroni-adjusted p < 0.001.
- P2 falsified as registered: willpower-only yields are lower in
  the second half than the first (mean difference -11.75),
  because most willpower agents die in the first half and dead
  agents cannot yield. Depletion is not measurable this way
  under absorbing death; defect reported, not retuned.
- P3 confirmed: upstream advantage 0.973 high vs 0.000 low
  temptation, adjusted p < 0.001.
- P4 confirmed: low temptation willpower net H exceeds
  upstream+willpower by 1.55, CI [1.48, 1.62], adjusted
  p < 0.001. Redesign is not worth its cost when exposure is rare.
- P5 confirmed: drift upstream_maintained survival exceeds
  upstream_decay by 0.573, CI [0.538, 0.607], adjusted p < 0.001.
- Secondary: 2/45 survival contrasts pass BH FDR, exploratory.

## Verdict
Redesigning conditions beats resisting exposures when exposure is
frequent, is wasted cost when exposure is rare, and must be
maintained when the environment reverts. Magnitudes saturate
(survival pinned at 0 or 1 in most high/drift arms), so this
supports ordering and the cost crossover, not effect sizes.

## Interpretation
Upstream agency is choosing T rather than fighting Gamma at each
step: the same budget spent once on conditions outperforms the
same effort spent repeatedly on resistance, exactly where
temptation is dense. Willpower is the remedy of last resort,
not the design.
