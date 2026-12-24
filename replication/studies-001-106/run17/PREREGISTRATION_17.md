# Study 17 Pre-registration: Functional Thinking Test

Author: Shehzad Ahmed, Dhaka, 15 December 2026.
Frozen and SHA-256 hashed before any Study 17 run. No tuning after run.
Simulation only. No real-system, market, or consciousness claim.

## Question
Thinking (functional) is separated from experiencing (phenomenal).
Can a coupled collective system pass pre-registered functional tests
that a merely mechanical aggregate should fail: coupling dependence,
causal use of a self-model, counterfactual sensitivity before
consequences are experienced, identity persistence through turnover,
and organ-ablation signatures? Passing shows the architecture does
the work thinking does in this model; it shows nothing about
experience.

## System
600 paired replicates, 48 agents on a ring, horizon 200.
Local target for agent i at step t: common regime mu(t) in {+0.6,-0.6}
switching every 40 steps, plus spatial pattern 0.5*sin(2*pi*i/48).
Agents observe local target plus Gaussian noise sd 0.8. Estimate
e_i updates e_i += 0.25*(obs_i - e_i) plus, in coupled arms,
0.30*(mean of ring neighbours' e - e_i). Action a_i = e_i plus
system-level corrections specified per sub-experiment. Outcome:
mean absolute tracking error |a_i - local target| over steps 20-200
unless stated. All arms share identical noise/regime streams
(paired).

## Sub-experiments and primary family
Bonferroni, 5 tests, alpha 0.05, paired. Each primary p is the max
of its legs where composite.

P1 Coupling control: coupled error < isolated (no neighbour term)
   AND coupled error < shuffled coupling (neighbours replaced by a
   fixed random permutation, same coupling strength). Locality, not
   mere averaging, must carry the gain.
P2 Causal self-model: system action includes correction
   0.5*(0 - M), where M is the system's model of its own mean
   action (mean e). Corrupting M by +0.4 from step 100 must shift
   mean action downward relative to intact (following the false
   model), while a sham corruption of an unused dashboard variable
   shifts mean action by less in absolute value. Legs: intact minus
   corrupted mean action over steps 100-200 > 0; and that shift
   exceeds absolute sham shift.
P3 Counterfactual sensitivity: at step 100 the penalty for
   overshooting the target rises, announced to the system; optimal
   action shifts down by 0.3. Counterfactual arm adjusts by the
   announced shift immediately; reactive control adjusts only
   through experienced penalty feedback (0.02 per overshoot step).
   Primary: mean action reduction over steps 100-104 (before
   meaningful penalty experience) is larger in counterfactual arm.
P4 Turnover identity: system disposition d (mean agent gain offset)
   is stored in a slow institutional variable. At step 100, 80% of
   agents are replaced by fresh agents with random dispositions.
   With institutional memory, replacements adopt 80% of stored d;
   without, they keep fresh dispositions. Primary: distance
   |mean disposition after turnover - original d| is smaller with
   institutional memory than without.
P5 Ablation signatures: three targeted knockouts, each must worsen
   its targeted metric vs intact: (a) no memory (estimate = current
   observation) worsens tracking error in slow regime; (b) no brake
   (action cap 0.9 removed during a +1.5 shock at steps 150-160)
   worsens mean overshoot above target during shock; (c) no watcher
   (sensor bias +0.5 from step 100 undetected; watcher arm detects
   and subtracts estimated bias) worsens tracking error steps
   100-200. Primary p = max of three legs.

## Secondary (BH FDR q=0.05, exploratory)
All other pairwise arm contrasts within each sub-experiment on its
outcome.

## Falsification and non-claims
Any primary failing is reported as failed, not retuned. Saturation,
ceiling/floor effects, and built-in mechanisms (institutional
adoption rate, announced shift size) are disclosed: the test checks
whether the architecture exhibits the functional signature, not
whether real markets do. No claim about consciousness, experience,
or any real system. The decisive version requires the same criteria
pre-registered on real data (see real-data prediction design).
