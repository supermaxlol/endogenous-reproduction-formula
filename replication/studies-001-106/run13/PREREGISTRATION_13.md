# Study 13 Pre-registration: Economic Regime Kernel Comparison

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 13 run. No tuning after run.
Simulation/computation only. No real-economy claim.

## Question
For the same reproducing unit, how does the viability kernel
(states from which reproduction can continue under worst-case
output) compare across claim regimes: state-contingent ownership,
fixed-obligation debt, and wage dependence? Registered expectation
from the theory: no general ranking; ordering flips with regime
conditions (volatility, automation, stability).

## Design
Grid state (capital K, buffer B), K in 41 points on [2, 20],
B in 41 points on [0, 10]. Output Y = A * 2.2 * sqrt(K), A in
{low, high} worst case. Consumption floor c = 1.2. Each period the
unit chooses investment i from a fixed grid of retained surplus;
K' = 0.92 K + i, B' = B + retained - i (capped), viability requires
B' >= 0 and K' >= 2 under both A values. Kernel approximated by
iterating V_{n+1} = V_n intersect Pre(V_n) for 60 iterations from
the admissible domain; kernel size = fraction of grid in V_60.
Regimes, calibrated so retained surplus at baseline (A = 1,
K = 10) is equal across regimes:
- ownership: distribution alpha * max(Y - c, 0), alpha = 0.45;
  retained = (Y - c) - distribution, losses borne in full.
- debt: fixed service D set to baseline ownership distribution;
  retained = Y - c - D regardless of A.
- wage: income w * A_wage with w set so baseline retained equals
  the others; capital reproduced only from saved wage surplus at
  half effectiveness (no ownership of the productive asset).
Scenarios: stable (A in {0.92, 1.08}), volatile (A in {0.45, 1.55}),
automation (volatile, wage multiplier 0.55), high maintenance
(volatile, depreciation 0.14 instead of 0.08).
Sensitivity: alpha in {0.3, 0.45, 0.6}, c in {1.0, 1.2, 1.4},
depreciation in {0.06, 0.08, 0.10} (27 parameter cells per
scenario); ordering proportions reported with sign tests.

## Primary confirmatory family (Bonferroni, family of 5, alpha 0.05)
P1 Volatile: ownership kernel larger than debt kernel
   (median over sensitivity cells; sign test).
P2 Automation: ownership kernel larger than wage kernel.
P3 Stable: debt kernel at least ownership kernel (no general
   ranking; ordering flips or ties when output is stable).
P4 Volatile: minimum buffer for kernel membership at K = 10 is
   lower under ownership than debt.
P5 Manipulation: high-maintenance kernels smaller than volatile
   kernels in every regime.
Per-test alpha 0.01 where a test applies; P5 exact grid comparison.

## Secondary exploratory family (BH FDR q = 0.05)
Remaining pairwise kernel contrasts per scenario, boundary
buffers at other K, kernel sizes by parameter cell.

## Falsification
- P1 or P2 failing: state-contingency kernel advantage not
  supported in this model.
- P3 failing (ownership also wins stable): no-ranking claim
  weakened; reported as such.
- Empty kernels reported as empty, not rescued by parameter change.

## Non-claims
Stylised computation only. Regimes are obligation-rigidity
archetypes, not legal forms; no welfare, distribution, or
real-economy conclusion follows.
