# Diagnostic (exploratory synthesis): why each registered failure failed

Date: 2026-12-15. **Exploratory synthesis of completed, registered
results — introduces no new test and changes no verdict.** Every
number traces to the cited per-study record. Failures are classified:

- **A — mechanism falsified** (registered claim failed its own
  standard; evidence against the claim as stated, in that domain).
- **B — inconclusive / underpowered** (direction may hold; resolution
  insufficient; neither supported nor refuted).
- **C — registration/design error** (the test as designed could not
  pass regardless of the phenomenon).
- **D — instantiation failure** (the frozen implementation failed;
  the wider family is narrowed, not falsified).

Untested gates (Brake prediction, Skin, Watcher unit-level) are
**not** failures and are listed separately in §3: absence of a test
is not evidence either way, and none is counted below.

## 1. Failure inventory

### F1. “Exactly five separate organs are necessary” — A (simulation)

Early ablations (Studies 1–16, summarised in `STATUS.md`) found
Brake and Skin load-bearing, but merged/sparse architectures —
functions carried jointly in state/reporting structure — matched or
beat five-separate-organ configurations; the unconditional
necessity claim is also refuted in the Lean companion library.
**Why:** multiple realizability. The five *functions* (boundary,
continuity, relevance, restraint, audit) recur, but each can be
realised by many assemblies of pre-existing parts (the
components-before-wholes pattern). Ablating a labelled module tests
separability, not function; separability is what failed.
**What survives:** the question list and per-function ablations
(e.g. Brake/Skin load-bearing in sim), not the anatomy.

### F2. Integrated memory benefit — A (simulation + first real-data test)

Simulation: 0/6 integrated variations confirmed benefit
(`STUDIES_28_100_SUMMARY.md`); e.g. Study 32 (`EMPIRICAL_RESULTS_32.md`):
full − no_memory = −0.0002, 95% CI [−0.0003, −0.0001], Holm p = 0.00017
(significant *harm*, tiny magnitude; survival saturated at 1.000 in
all arms). First real-data test (dwell-by-memory on public fund
prices): falsified as registered, shuffled control **exceeded** the
true assignment (`STATUS.md` Real-data test; claim withdrawn to
simulation-only at that time).
**Why:** redundancy, demonstrated directly by Study 108's
observable arm: when the present state/reporting aggregate already
contains the decision-relevant past, memory adds only upkeep
(§33 value condition, middle factor = 0). In the integrated model,
nested reporting aggregates became a sufficient statistic; in fund
prices, the operationalised dwell variable carried no
decision-relevant hidden state (its own shuffled control winning is
the signature). This is a falsification of *memory-as-separate-
module benefit in those substrates*, not of memory in state —
bacterial lag memory later measured cleanly precisely because there
the past (inherited molecules) is *not* in the present observation.
**What survives:** timescale-matched, state-embedded memory (§33;
Studies 108, T3, dwell replication).

### F3. Reflexive positive price-feedback benefit — A (simulation)

0/6 integrated variations (Studies 38, 50, 62, 74, 86, 98); harm
grew with feedback strength (summary diffs to −0.1473). Study 38
(`EMPIRICAL_RESULTS_38.md`): full − no_reflexive = +0.0000
CI [+0.0000, +0.0000], p = 1, while shuffled control scored
*above* both (+0.0111) — ceiling saturation (survival 0.9963 in all
arms) left no headroom for benefit at feedback = 0, and stronger
feedback turned harmful.
**Why:** positive feedback without reconciliation amplifies
representation error (the programme's universal failure mode,
Part XII, in miniature): gains compound deviations faster than
audit corrects them, and buffer pays for the excursion. The
shuffled arm beating the true arm is the tell that the feedback
channel as implemented carried no usable signal beyond noise
amplification.

### F4. Brake benefit — conditional (3/6), boundary found, not a failure of existence

Brake paid only at higher mismatch cost (Studies 35…95).
**Why:** a brake is a tradeoff, not a free good: gain slows
response (cost when mismatches are cheap) and prevents overshoot
(benefit when mismatch is expensive). The registered contrast
therefore flips sign across the cost axis — the correct conclusion
is a sign-flip boundary, and the Brake *prediction* gate (recovery
outcome, §3) remains untested rather than failed.

### F5. Payment contingency (VDSA SAT) — A in domain, with B elements

(`REAL_MEASUREMENT_GATE2_PAYMENT.md`): holdout SI×shock = −0.372
(registered direction), wild-bootstrap p = 0.233, **Holm p = 0.466**
at family α = 0.01; 95% CI [−0.796, +0.052] includes 0. Training
villages: +0.109 (opposite sign). Owned-plot specificity arm:
−0.308, similar size — the pattern is not specific to share
payment in this sample. Companion variance leg same direction,
also n.s. after Holm.
**Why (three compounding causes):** (i) *specificity absence* —
the owned arm shows the same slope, so whatever smoothing exists
is not payment-form-specific at this scale (cf. F6/F7);
(ii) *instability* — train/holdout sign flip indicates
village-set-dependent slopes, not a stable structural parameter;
(iii) *power* — few clusters (7 df cluster-t p = 0.076 unadjusted)
give CIs too wide to separate −0.37 from 0 at α = 0.01 after
multiplicity. Verdict as registered: closed-failed in domain.
**Not shown:** that payment contingency is zero everywhere; the CI
admits substantial effects. What is falsified is the claim *at
this scale, in this domain, under this design*.

### F6. Gate 1 contestability specificity — A

Respondent improvement +0.000248 (Holm p = 0.107, fails α = 0.01;
though above its permutation p95 = 0.000134); government arm
+0.002864 (≈11× larger, same direction). Support required all
three terms (Holm + permutation + government-smaller); two failed.
**Why:** wrong level of attribution. Judge extremity, as
constructed, is a residual pattern of the whole court–year–judge
system, and the correction channel (BIA remand/sustain) responds
to visibly defective decisions whoever appeals them. The
registered mechanism (respondent-side gatekeeper power) predicted
respondent ≫ government; the data show the system-level pattern
with government stronger (selection into government appeals —
only legally salient favourable decisions get appealed — is a
contributing composition effect the transcripts' system-level
reading also predicts; the design cannot separate those two
sub-explanations, and neither rescues respondent-specificity).

### F7. Successor contestability (C-primary) — A, independent cohort

Uniform ≤3y follow-up estimand, 2020–22 (November archive):
respondent −0.000054 (Holm p = 0.781), government +0.005417;
decided-only (A) and IPW sensitivities also null on the respondent
arm. The censoring problem that motivated option C (respondent
decided shares only 51–57% in 2020–22, vs ~100% for 2015–17) was
solved by design and the result is still null — so censoring was
**not** the cause of F6. Two cohorts, two estimands, same
specificity failure: the respondent-specific mechanism is falsified
in this domain, full stop. (The BIA backlog itself — completions
233k → 1.22M RMV/yr post-2020 vs flat decided throughput — is a
measured viability fact about the correction channel, recorded in
the successor bridge.)

### F8. HMDA Study 102 partial verdict — C (registration arithmetic error)

Crossover magnitude passed (+0.0326 vs floor 0.02) and the shuffled
contrast gap was large (true 0.6990 vs shuffled median 0.6145 AUC),
but the shuffled term could not pass: 50 permutations give an
empirical-p floor of 1/51 = 0.0196, which cannot clear a Holm
family at α = 0.01 *no matter the effect size*
(`EMPIRICAL_RESULTS_102.md`, owned in the record). **Why:** the
permutation count was not sized to the family threshold ex ante.
The verdict stands as registered (partial); the claim was later
supported on a fresh holdout with all terms passable (Study 104) —
the correct remedy was a new registration, not a post-hoc recount.
(Added 25 December 2026: once whole lenders and counties are
redrawn, none of the Study 102 terms pass, and Study 104 keeps two
of its five. See `replication/mortgage-grouped-check/RESULTS.md`.)

### F9. Source-switch term (Study 103) — B/A boundary (magnitude floor)

Stress-specificity passed (+0.303, Holm p = 0.004); source-switch
improvement +0.034 [0.027, 0.042] is real but below the registered
0.05 floor, Holm p = 0.026 outside α = 0.01 (`EMPIRICAL_RESULTS_103.md`).
**Why:** the registered size was optimistic for this substrate;
the estimate is precise (narrow CI) and simply smaller than
required. Reported as failure without re-registering at a smaller
size on the same data — the floor was the claim.

### F10. Citrate potentiation BIC (H2) — B (inconclusive, not refuted)

Direction uniform (all 17 Cit⁺ mutants from ≥20,000-generation
clones; pre-breakpoint counts exactly 0 in all assays), but
penalised comparison mixed: ΔBIC(step−const) = +1.2 (Exp1),
−5.7 (Exp2), +10.5 (Exp3) (`EMPIRICAL_RESULTS_LTEE_CITRATE.md`).
**Why:** 17 events cannot carry a 3-parameter step model past BIC
penalty in assays where the post-breakpoint rate is tiny
(Exp3: 8/2000 = 0.004 — likelihood gain < parameter cost despite
perfect separation of zeros). The authors' own permutation tests
(combined p < 0.0001) support potentiation; H2's verdict is about
*this* test's resolution. Correctly left mixed, not rescued.

### F11. Antimutator candidates (H10/T2) — A for the recurrent-shared-loci hypothesis

Post-peak acquired sets (Ara+3/Ara−2/Ara−4): S_acq = 337 vs
length-weighted null mean 375.9, p95 403, **p = 0.9931** — observed
*below* null mean. **Why:** there is no excess of shared second-site
CDS hits after the slope peak. The slope declines (H6) with driver
alleles fixed (H7/H8) therefore cannot be explained by recurrent
shared antimutator loci at clone resolution. Remaining
explanations (population-specific loci; regulatory/intergenic
changes; selection on load rather than antimutators; sub-detection
frequencies at 2 clones/timepoint) are enumerated in the H10 record
and none is endorsed — the tested explanation is excluded, the
phenomenon (declining slope) is not.

### F12. Dual-rate memory (Studies 109–111) — D (instantiation failures; family narrowed)

Three registered failures, one mechanism (full decomposition in
`DIAGNOSTIC_DUAL_FAILURE.md`):

1. **Upkeep arithmetic:** dual stores cost 0.04/step vs single
   0.02 — an exact −0.020 net handicap at every D, visible in the
   gross/net decomposition of both 109 and 110.
2. **Transient drag:** at D ≥ 50 dual also loses *gross*
   (−0.01…−0.03) because the slow store (α=0.02) needs ~35–50 steps
   to cross after a regime switch, holding the combined estimate
   wrong through the 10–79-step window where single α=0.1 has
   already crossed and filtered (diagnostic bins: D=100, 20–39 steps
   post-switch: dual 0.895 vs single 0.982). At D=100 that window is
   ~56% of all steps.
3. **Combination-rule irrelevance:** equal weights (109), expert
   weights (110), and mixed-environment expert weights (111) all
   lose; diagnostic oracle weighting with *true* switch times caps
   the gross edge at +0.010…+0.015 < the 0.02 upkeep penalty — the
   deficit lives in store trajectories + costs, not in weights.
   Single α=0.1 is the near-optimal compromise in this family
   (diagnostic α grid beaten by no tested variant).

**Scope:** falsifies dual-EMA advantage as parameterised here.
Untested by these failures: per-store upkeep ≈ 0 designs,
non-polar store rates, hazard-estimating combiners, Bayesian
filters — each a different policy class needing its own
registration. The line as run is closed; no tuning descent.

## 2. Cross-cutting causes

| Cause class | Failures | Signature in the data |
|---|---|---|
| Wrong level of attribution (system pattern credited to an actor/module) | F1, F6, F7 | Rival arm as large as the primary arm or larger (government point estimate about 11× respondent in Gate 1; owned arm close to share arm). The differences between arms are not statistically clear |
| Present state already sufficient (memory redundant) | F2 | Memory benefit ≈ 0/harmful exactly where reporting aggregates carry the past; Study 108 observable arm reproduces the condition deliberately |
| Timescale mismatch (stale or diluted) | F2 (part), F12 | Benefit sign flips across D/dwell; transient-window errors dominate |
| Unaccounted costs (upkeep, gain tradeoff, feedback excursions) | F12 (−0.02 exact), F4 (sign flips with mismatch cost), F3 (feedback harm grows) | Gross/net decomposition; dose–response harm |
| Positive feedback without reconciliation | F3 | Shuffled control beats true channel; harm ∝ feedback strength |
| Power / resolution limits | F5 (7-df clusters, wide CI), F10 (17 events), F9 (precise but sub-floor) | CIs include both null and large effects (F5/F10) or exclude the registered size (F9) |
| Registration arithmetic | F8 | Permutation floor 1/51 > Holm threshold — failure guaranteed ex ante |
| Sampling/encoding limits | F11 (2 clones/timepoint, CDS-only), successor censoring (handled, still null) | Below-null point estimate (F11) excludes strong form; C-design removes censoring excuse (F7) |

Two meta-lessons: (i) in F5–F7 the *specificity arm* is what
converted a weak positive into a falsification — without it, each
would have been misreported as support; (ii) in F2/F12 the failures
were *predictable from the programme's own later measurements*
(Study 108's redundancy arm; the upkeep decomposition) — the
programme's controls eventually explain its own history.

## 3. Not failures (untested ≠ falsified)

- **Brake prediction, Skin, Watcher unit-level:** stop-rule gated;
  no registered outcome run exists. Brake *gain* is measured
  (Study 106); recovery *prediction* is untested.
- **Joint \(\Gamma\), endogenous \(R\), rights-bundle \(\Omega\),
  kernel non-emptiness for the joint economy:** open derivations
  (`STATUS.md` steps 1–5), never claimed closed.
- **\(\mathcal C\sim\) consciousness hypothesis:** untested in
  programme terms; transcripts leave subjectivity open too.

## 4. Bottom line

Of twelve registered failures, three are design/power artefacts
(F8 guaranteed-fail arithmetic; F9/F10 resolution floors), and nine
are substantive: in every substantive case the *phenomenon*
(correction, memory-as-lag, accumulation, smoothing slopes) was
real and the *specific mechanism story* attached to it (respondent
power, five-separate anatomy, dual-store advantage, shared
antimutator loci, payment-form specificity) was wrong — usually by
one level of attribution, one timescale, or one uncounted cost.
That is why the same programme's positive results are all
system-level measurements with specificity arms attached: the
failures taught the design rules (§1 of `EMPIRICAL_SYNTHESIS.md`)
that the successes now follow.
