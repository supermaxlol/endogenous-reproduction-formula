# Empirical Results 16: Representation Detachment and Audit Remedy

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`961211a4...`). 800 paired seeds, horizon 250, shared fraud
streams. Physical stock X, recorded ledger L; fraud/drift
inflates L, outflow planned from L. Arms: no audit, periodic
audit (every 25 steps, cost 0.4, L=X), continuous audit,
slack only (70% outflow), audit+slack, excessive audit (every
5 steps). Low fraud, high fraud, and shock environments.
Primary family of 5, Bonferroni; secondary BH FDR, exploratory.
Disclosures: stockout penalties never triggered (0 in every
arm); death came from outflow draining X, not the penalty.
Net X subtracts audit costs already deducted from X, so net
figures double-count; P5 also holds on raw final X
(22.14 periodic vs 18.24 excessive, low fraud).

## Data
High fraud: no-audit survival 0.839, mean |L-X| gap 12.31;
periodic audit survival 1.000, gap 1.21; slack only survival
1.000, gap 12.57; audit+slack survival 1.000, gap 1.21.
Shock: no-audit survival 0.325; every remedy arm 1.000.
Low fraud: all arms survive 1.000 (ceiling).
- P1 confirmed: high-fraud gap no-audit exceeds periodic by
  11.10, 95% CI [11.00, 11.20], Bonferroni-adjusted p < 0.001.
- P2 confirmed: periodic survival exceeds no-audit by 0.161,
  CI [0.136, 0.187], adjusted p < 0.001.
- P3 confirmed: slack-only survival exceeds no-audit by 0.161
  while its gap exceeds periodic audit's by 11.36. Slack
  protects without reconciling.
- P4 confirmed as registered: shock audit+slack survival 1.000,
  equal to each single remedy and 0.675 above no-audit,
  CI [0.643, 0.707], adjusted p < 0.001. Equality, not
  superiority over single remedies: survival saturates.
- P5 confirmed: low-fraud periodic net X exceeds excessive
  audit by 19.90 (double-counted net; raw final X difference
  3.90, same direction), adjusted p < 0.001.
- Secondary: 0/45 survival contrasts pass BH FDR, exploratory.

## Verdict
Detachment is lethal through decisions made on the record, not
through the gap itself: slack alone saves survival while the
ledger stays false, audit alone saves it by forcing the record
back to reality, and excessive audit destroys value when fraud
is rare. Survival saturates at 1.000 for all remedies, so
remedy ranking beyond no-audit is not established here.

## Interpretation
Forced reconciliation with slack is the remedy the theory
names, and both halves do different work: audit repairs
representation, slack buys time for repair to happen. Neither
half alone is the whole remedy, and audit frequency is itself
a budget decision.
