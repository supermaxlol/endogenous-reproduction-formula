# Study 12 Pre-registration: Gradient Complexity Sweep

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 12 run. No tuning after run.
Simulation only. No real-system claim.

## Question
Earlier studies found sparse/merged architectures matching or
beating five separate capacities. Hypothesis registered here:
separate capacities pay only as gradient/environment complexity
rises (simultaneous disturbance, bias flips, delay, scarcity).
Test: does the full-five advantage over sparse and merged
architectures increase with complexity?

## Design
Five-capacity control model as in Studies 3/9 (redesigned memory
with forgetting, switchable upkeep, equal budget cap with unspent
banked), 800 paired seeds, horizon 250, fresh seed base 20270801.
Complexity c in {0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0} jointly scales
disturbance variance, shock rate, sensor-bias flip magnitude,
feedback delay (present from c >= 1.5), and scarcity (income falls
with c). Identical streams across architectures within (c, seed).
Architectures: full five; sparse Skin+Spotlight+Brake; merged
memory-watcher; generalist (all capacities 0.55); resource-only;
plus five leave-one-out removals from full.

## Primary confirmatory family (Bonferroni, family of 5, alpha 0.05)
P1 Manipulation: full-five survival declines with c (slope < 0).
P2 Slope of (full - sparse) survival against c is positive.
P3 Slope of (full - merged) survival against c is positive.
P4 Slope of Brake leave-one-out effect against c is positive.
P5 At highest complexity c = 3, full exceeds sparse.
Paired contrasts; slopes by paired differences per seed regressed
on c; per-test alpha 0.01.

## Secondary exploratory family (BH FDR q = 0.05)
Remaining leave-one-out slopes, per-complexity contrasts, regret,
upkeep.

## Falsification
- Non-positive P2/P3 slopes falsify "complexity makes separate
  capacities pay" in this model, however levels compare.
- Saturation (ceiling at low c, floor at high c) reported as
  defect limiting discrimination, not retuned.

## Non-claims
Simulation only. Complexity here is a registered composite, not a
measured property of any real gradient or environment.
