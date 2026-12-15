# Empirical Results 5: Slow-Environment Memory Test

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system claim is made from this study.
Pre-registration frozen and SHA-256 hashed before the run
(`c5a5bd4d...`); no tuning after the run.

## Why a timescale sweep

Studies 1-4 found Memory as implemented harmful, in fast-changing,
delayed, bias-flipping environments. The natural defence is
timescale: because the system and environment change slowly, memory
is important — past distinctions remain decision-relevant. Study 5
tested that defence directly. Same dynamics and intermediate budget
as Studies 3-4, 800 paired seeds, horizon 250, all 32
configurations, six alternatives, 2-step control delay throughout,
sensor bias zero to isolate Memory from Watcher. The environment
regime mean (+/-0.45) flips with dwell length L swept over
2, 5, 10, 20, 40, 80, 160, and effectively constant. Primary
outcome survival; Memory leave-one-out effect
E(L) = survival(full five) - survival(full five minus Memory),
paired by seed. Primary family of 4, Bonferroni correction;
secondary contrasts Benjamini-Hochberg FDR q = 0.05, exploratory.

## Data: Memory leave-one-out by timescale

| Dwell L | Full five | No Memory | E(L) | 95% CI |
|---|---|---|---|---|
| 2 | 0.820 | 0.983 | -0.163 | [-0.188, -0.137] |
| 5 | 0.000 | 0.000 | 0.000 | [0.000, 0.000] |
| 10 | 0.536 | 0.898 | -0.361 | [-0.395, -0.328] |
| 20 | 0.563 | 0.904 | -0.341 | [-0.375, -0.307] |
| 40 | 0.575 | 0.905 | -0.330 | [-0.364, -0.296] |
| 80 | 0.638 | 0.906 | -0.269 | [-0.300, -0.237] |
| 160 | 0.725 | 0.924 | -0.199 | [-0.228, -0.170] |
| constant | 0.838 | 0.941 | -0.104 | [-0.129, -0.079] |

Memory also raised regret at every timescale (regret
no-Memory minus full ranges -0.34 to -0.07; negative means
removing Memory reduced regret). Best cell at every non-floor
timescale was again sparse and Memory-free: Skin+Spotlight+Brake
("10110"). Pooled main effects: Brake +0.297, Skin +0.236,
Spotlight +0.099, Watcher ~0.000 (bias was zero by design),
Memory -0.057. Merged memory-watcher again beat full five pooled
(full minus merged -0.070); two-memory beat single-memory
(+0.164), so the second timescale helps relative to one, while
both lose to no Memory.

## Primary confirmatory family (Bonferroni, family of 4)

- P1 Trend, E(L) increasing in log dwell: **not confirmed**.
  Slope -0.002 per doubling, 98.75% CI [-0.006, +0.003],
  Bonferroni-adjusted p = 1.0.
- P2 Slow memory pays (dwell 160 + constant pooled > 0):
  **falsified**. Effect -0.151, CI [-0.175, -0.128]. Memory did
  not pay even when the environment regime was effectively
  constant for the whole horizon.
- P3 Fast memory hurts (dwell 2 + 5 pooled < 0): **confirmed**.
  Effect -0.081, CI [-0.098, -0.065], adjusted p < 0.001.
- P4 Crossover, slow minus fast > 0: **falsified as registered**.
  Effect -0.070, CI [-0.098, -0.042].

## Reading, with defects stated

Two registered defects distort the trend and crossover tests, and
are reported rather than retuned away. First, dwell 5 is a floor:
every configuration died (survival 0.000), a resonance between
the 5-step regime flip, the 2-step control delay, and the loop
dynamics, so E(5) = 0 carries no information about memory.
Second, dwell 2 flips so fast the regime mean nearly cancels,
so memory has little persistent signal to get wrong. Descriptively
(exploratory, not confirmatory), from dwell 10 to constant E(L)
rises monotonically, -0.361 to -0.104: slower environment, less
memory harm, in the direction the timescale hypothesis predicts —
but it never crosses zero. There is no crossover dwell in the
sweep.

The honest verdict is therefore two-part. Timescale-relativity
in sign is not supported: slow change did not make this Memory
pay. By the registered falsification rule, the implementation,
not only the regime, is indicted. A plausible mechanism, stated
as interpretation not result: the feedforward gain over-cancels.
Memory predicts the disturbance, but Skin already divides the
disturbance reaching the state, so a gain tuned to the raw
disturbance overshoots the effective one, and the prediction
also carries filtered noise and bursts through a 2-step delay.
A memory that pays in slow environments likely needs gain set by
the effective disturbance, uncertainty-weighted trust that falls
when prediction error rises, and separation of regime estimate
from noise — none of which this implementation has.

## Verdict

- Because the environment changes slowly, memory *should* be
  important; in this dynamics it still was not, at any timescale
  from dwell 2 to constant. The defence fails for this
  implementation, and that failure is informative: it localises
  the problem to gain/trust design rather than regime choice.
- Brake and Skin remain load-bearing, Spotlight positive,
  Watcher inert when there is no sensor bias to watch, merged
  architecture again above five separate, best cell sparse and
  Memory-free.
- Next step is not a sixth simulation regime. It is a redesigned
  memory mechanism (effective-disturbance gain, error-weighted
  trust) tested against this same registered sweep, and
  measurement validation on real systems with directly measured
  capacities. Simulation only; no real-system claim.
