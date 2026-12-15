# Empirical Results 17: Functional Thinking Test

Author: Shehzad Ahmed, Dhaka, 15 December 2026.

Simulation only. No real-system, market, or consciousness claim.
Thinking (functional) is tested; experiencing (phenomenal) is not.

## Design
Pre-registration frozen and SHA-256 hashed before the run
(`8b42b6bf...`). 600 paired replicates, 48 agents on a ring,
horizon 200, shared noise/regime streams. Local target: common
regime switching every 40 steps plus spatial pattern; observation
noise sd 0.8; estimate update 0.25 toward observation plus 0.30
toward ring neighbours in coupled arms. Primary family of 5,
Bonferroni; secondary BH FDR q=0.05, exploratory.

Disclosure, stated plainly: several mechanisms are built in by
construction (self-model correction gain, announced counterfactual
shift, institutional adoption rate). This study validates that the
functional criteria can be operationalised and measured, and that
controls (isolated, shuffled, sham, reactive, no-memory) behave as
the criteria require. It is not evidence that any real system
thinks. The decisive version is the same criteria pre-registered
on real data (see REAL_DATA_PREDICTION.md).

## Data
- P1 coupling confirmed: coupled tracking error 0.203 vs isolated
  0.281 (diff 0.078, CI [0.077, 0.078]) and vs shuffled coupling
  0.285 (diff 0.082, CI [0.082, 0.082]), Bonferroni-adjusted
  p < 0.001. Locality, not mere averaging, carries the gain;
  shuffled coupling is worse than isolation.
- P2 causal self-model confirmed: corrupting the self-model by
  +0.4 shifted mean action down by exactly 0.200 (deterministic
  given correction gain 0.5; zero variance across replicates,
  disclosed), while sham corruption of an unused dashboard
  shifted action by 0.000. Adjusted p < 0.001. The model is
  causally used, by construction; the sham control shows the
  measurement discriminates used from unused representations.
- P3 counterfactual confirmed: announced penalty change produced
  mean action reduction 0.299 over steps 100-104 in the
  counterfactual arm vs 0.018 in the reactive control (diff
  0.281, CI [0.281, 0.281]), adjusted p < 0.001. Adaptation
  preceded penalty experience in the counterfactual arm.
- P4 turnover identity confirmed: after replacing 80% of agents,
  disposition distance from original was 0.066 with institutional
  memory vs 0.330 without (diff 0.264, CI [0.247, 0.280]),
  adjusted p < 0.001. Identity persists through the slow variable,
  at the registered 80% adoption rate.
- P5 ablation NOT confirmed as registered: no-memory error 0.638
  vs coupled 0.203 (diff 0.435) and no-watcher error 0.371 vs
  watcher 0.203 (diff 0.168), both adjusted p < 0.001, but the
  brake leg failed: mean overshoot during the +1.5 shock was
  0.000 in both brake and no-brake arms, because estimates lag
  the shocked target and actions never overshoot it, so the cap
  never binds. Defect in the registered metric, reported, not
  retuned. Composite p = 1.0.
- Secondary: 37/78 error contrasts pass BH FDR, exploratory.

## Verdict
Four of five functional criteria pass in this architecture, with
controls behaving correctly (shuffled worse than isolated, sham
exactly null, reactive adaptation near zero before experience).
The ablation composite fails on a defective brake metric. Because
key mechanisms are built in, this establishes operationalisation,
not discovery: it shows what passing would look like and that the
tests discriminate. It does not show that markets, institutions,
or any real collective think, and it says nothing about
consciousness.

## Interpretation
The value is the test battery, not the pass. Each criterion has a
control that a merely mechanical aggregate should fail: shuffle
the coupling, corrupt the model vs a sham, announce consequences
before experience, replace the parts, knock out organs. Running
the same battery on real data, pre-registered, is the next step
that could change belief.
