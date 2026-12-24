# Study 14 Pre-registration: Capture and Contestability Kernel Shrinkage

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 14 run. No tuning after run.
Simulation/computation only. No real-economy claim.

## Question
Institutional power (P9): a gatekeeper controlling recognition/access
extracts a share of surplus and can block reproduction. How much does
capture shrink the viability kernel, and how much does contestability
(appeal/alternative channel, at a cost) restore?

## Design
Grid capital K 41 points [4,20], buffer B 41 points [0,8]. Output
Y = A * 0.95 * sqrt(K), consumption floor c, ownership distribution
alpha of surplus. Capture tau in {0, 0.15, 0.30, 0.45}: gatekeeper
takes tau of retained surplus. Contestability q in {0, 0.5, 1}:
appeal recovers 80% of extraction on the contested share, at appeal
cost 0.04 * q per period; effective extraction tau*(1-0.8q).
Kernel by predecessor iteration V_{n+1}=V_n intersect Pre(V_n),
60 iterations, worst case over A. Scenarios stable A in {0.92,1.08},
volatile A in {0.55,1.45}. Sensitivity 27 cells: alpha {0.3,0.45,0.6},
c {1.0,1.2,1.4}, depreciation {0.06,0.08,0.10}. Investment chosen
from fractions {0,.25,.5,.75,1} of available worst-case resources;
successor must stay in grid domain under both A.

## Primary family (Bonferroni, 5 tests, alpha 0.05)
P1 Volatile, q=0: kernel at tau=0.30 smaller than tau=0 (sign test
   over 27 cells).
P2 Volatile, tau=0.30: kernel at q=1 larger than q=0.
P3 Volatile, tau=0.30, q=1: kernel still smaller than tau=0
   (contestability restores partly, appeal cost remains).
P4 Capture shrinkage (tau 0 to 0.30, q=0) larger volatile than stable.
P5 Volatile q=0: minimum buffer for kernel membership at K=10
   higher at tau=0.30 than tau=0 where both exist.

## Secondary (BH FDR q=0.05, exploratory)
All other tau/q/scenario pairwise kernel contrasts.

## Falsification
P1 failing: capture does not shrink kernel in this model.
P2 failing: contestability does not restore. Saturation (kernels
pinned 0/1) reported as defect, not retuned.

## Non-claims
Stylised computation. Gatekeeper is an extraction archetype, not a
legal/institutional form; no real-economy conclusion.
