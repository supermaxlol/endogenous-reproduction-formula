# Empirical Results — Study 107 H2: citrate potentiation (LTEE calibration)

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` v1.0 (script SHA-256
`411354ad…2448` @ `eoir-data 318e08c`, frozen before the run).
Runs: 49660969607 (script completed and wrote results; the workflow
summary step then crashed on a JSON key — workflow-only fix at
`fd48f07`, script unchanged) and rerun 49661144592 (success;
results JSON verified byte-identical across the two runs).

## Question

Does the Blount et al. (2008) replay distribution favour a
potentiated step (Cit⁺ accessibility switches on after a breakpoint
generation \(G^*\)) over a constant-rate (rare-mutation) model,
under penalised (BIC) comparison? Data: Table 1 of the paper
(Exp1: 72 replay populations; Exp2: 340 plate replicates;
Exp3: 2,800 cultures; 17 independent Cit⁺ mutants total).

## Results (per-experiment BIC, step − constant; negative favours step)

| Exp | Unit | Best breakpoint | Pre → post rate | ΔBIC (step−const) | Fisher (Exp1) |
|---|---|---:|---|---:|---|
| Exp1 (replay pops) | binary per replicate | 30,500 | 0/42 → 4/30 (0.133) | **+1.2** | at 20,000: p=0.47; at best: p=0.027 |
| Exp2 (plates) | Poisson counts/replicate | 32,000 | 0/280 → 5/60 (0.083) | **−5.7** | — |
| Exp3 (cultures) | Poisson counts/replicate | 20,000 | 0/800 → 8/2000 (0.004) | **+10.5** | — |
| Combined (shared breakpoint 32,000, heuristic) | — | 32,000 | — | +11.8 | — |

## Interpretation (bounded, as registered)

- **Direction is uniformly potentiated:** in all three experiments
  every Cit⁺ mutant came from clones sampled at ≥20,000 generations;
  pre-breakpoint counts are exactly zero in all (0/42, 0/280, 0/800
  at their best breakpoints), consistent with the paper’s own
  Monte Carlo mean-generation tests (combined p < 0.0001 by the
  authors’ method).
- **Penalised evidence is mixed and count-limited:** with only
  17 mutants total, the extra step parameters cost more BIC than
  the likelihood gains in Exp1 (+1.2, negligible) and Exp3 (+10.5),
  while Exp2 favours the step (−5.7). The combined BIC (+11.8)
  mixes units (populations vs plates vs cultures) and is reported
  as a heuristic only, per registration.
- Verdict under the frozen criterion: **H2 not decisively supported
  by BIC** — the replay distribution is directionally consistent
  with potentiation (state-dependent accessibility, the formula
  prediction) but 17 events cannot carry a 3-parameter step model
  past penalisation in two of three assays. This is a measurement
  verdict on statistical resolution, not a refutation of
  potentiation (independently supported by the authors’ permutation
  tests and fluctuation-rate bound 3.6×10⁻¹³ ancestral vs
  6.6×10⁻¹³ potentiated clones, as published).

## Files

Script `eoir-data/scripts/ltee_citrate_potentiation.py`, results
`eoir-data/evidence/ltee_citrate_results.json`, registration above.
H1 (fitness-trajectory shape) remains deferred pending dataset pin
(Dryad token-gated; see registration).
