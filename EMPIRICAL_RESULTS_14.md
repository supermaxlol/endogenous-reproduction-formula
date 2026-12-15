# Empirical Results 14: Capture and Contestability Kernel Shrinkage

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Computation only. No real-economy claim.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`85d99220...`). Viability kernel by predecessor iteration
V_{n+1} = V_n intersect Pre(V_n), 60 iterations, grid capital
[4, 20] x buffer [0, 8] (41 x 41), worst-case output, gatekeeper
capture tau in {0, 0.15, 0.30, 0.45} of retained surplus,
contestability q in {0, 0.5, 1} recovering 80% of extraction on
the contested share at appeal cost 0.04q. Stable and volatile
scenarios; 27 sensitivity cells. Primary family of 5, Bonferroni;
secondary BH FDR, exploratory. No tuning after run.

## Data
Mean kernel size over 27 cells (median in brackets):
- Stable tau=0 q=0: 0.999 [0.999]; tau=0.30 q=0: 0.964 [0.999];
  tau=0.45 q=0: 0.891 [0.999], q=1: 0.967 [0.999].
- Volatile tau=0 q=0: 0.225 [0.000], kernel non-empty in 12/27
  cells; tau=0.30 q=0: 0.137 [0.000], non-empty 7/27;
  tau=0.30 q=1: 0.149 [0.000], non-empty 8/27;
  tau=0.45 q=0: 0.122 [0.000], q=1: 0.145 [0.000].
- P1 not confirmed as registered: capture shrinks the volatile
  kernel in mean (0.225 to 0.137, sign test 12/12 non-tied cells,
  Bonferroni-adjusted p = 0.001) but median difference is 0.000
  because most cells have empty kernels in both arms. Floor
  saturation defect, reported not retuned.
- P2 not confirmed: contestability at tau=0.30 raises mean kernel
  0.137 to 0.149 (5/7 non-tied cells positive, adjusted p = 1.0).
  Direction as predicted, evidence weak at this saturation.
- P3 not confirmed as registered: contested capture kernel remains
  below no-capture in mean (0.149 vs 0.225, 12/12 non-tied,
  adjusted p = 0.001) but median difference 0.000.
- P4 not confirmed: shrinkage larger volatile than stable in mean
  (0.088 vs 0.035) but only 12/22 non-tied cells, adjusted p = 1.0.
- P5 not confirmed: minimum buffer at K=10 is 0.0 wherever the
  kernel exists in both arms (3 cells); capture empties kernels
  rather than raising the buffer boundary in this grid.

## Verdict
Capture shrinks and can empty the viability kernel, and
contestability moves it back partway, in mean and in cell counts.
But the volatile design saturates at the floor (median kernel
0.000 in every volatile arm) and stable at the ceiling (0.999),
so no primary prediction is confirmed as registered and kernel
magnitudes are not credible quantities. Ordering only, inside
the model.

## Interpretation
Institutional power as extraction is a kernel property in the
same way obligation rigidity was in Study 13: what the gatekeeper
takes in the bad state decides which states can reproduce, and a
contested channel restores part of that set at a cost. A
non-saturating parameter region is needed before shrinkage can
be measured rather than signed.
