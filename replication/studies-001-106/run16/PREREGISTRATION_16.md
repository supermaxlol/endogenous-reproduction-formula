# Study 16 Pre-registration: Representation Detachment and Audit Remedy

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 16 run. No tuning after run.
Simulation only. No real-system claim.

## Question
Failure mode: recorded representation (ledger) detaches from physical
reality (stock) through drift/fraud; decisions made on the record
over-commit. Does forced reconciliation (audit) with slack repair it,
and when does audit cost outweigh benefit?

## Design
800 paired seeds, horizon 250. Physical stock X0=20, recorded L0=20.
Each step: inflow 0.35, planned outflow = 0.30 * (L/20) capped,
actual outflow min(planned, X); if planned > X + 0.5 a stockout
penalty 1.5 and viability damage. Detachment: each step with prob f
fraud/drift inflates L by 0.6 without changing X; also slow drift
L += 0.01. Death if X <= 2 (absorbing). Arms:
- no_audit: never reconcile.
- periodic_audit: every 25 steps pay 0.4, set L=X (full reconcile).
- continuous_audit: every step pay 0.05, L moves 50% toward X.
- slack_only: no audit, outflow planned at 70% of formula (buffer).
- audit_plus_slack: periodic audit + 70% outflow.
- excessive_audit: every 5 steps pay 0.4, L=X.
Environments: low fraud f=0.02, high fraud f=0.15, shock (f=0.15
plus physical loss 4 at step 125 unrecorded).
Outcomes survival, mean |L-X| gap, stockouts, total audit cost,
final X net of audit costs.

## Primary family (Bonferroni, 5 tests, alpha 0.05, paired)
P1 High fraud: no_audit mean gap > periodic_audit gap.
P2 High fraud: periodic_audit survival > no_audit.
P3 High fraud: slack_only survival > no_audit but gap not smaller
   than periodic_audit (slack delays, does not reconcile).
P4 Shock: audit_plus_slack survival >= each single remedy, and
   strictly greater than no_audit.
P5 Low fraud: excessive_audit net final X < periodic_audit
   (over-auditing costs more than it saves).

## Secondary (BH FDR q=0.05, exploratory)
All other arm contrasts per environment.

## Falsification
P1/P2 failing: audit remedy unsupported here. Saturation reported,
not retuned.

## Non-claims
Stylised simulation; ledger is an archetype, no accounting claim.
