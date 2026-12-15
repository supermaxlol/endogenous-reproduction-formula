# Empirical Results — Study 107 H1: LTEE fitness-trajectory shape

Date: 2026-12-16. Registration:
`REAL_MEASUREMENT_LTEE_REGISTRATION.md` H1 amendment (frozen
2026-12-16 before the run; script SHA-256 `4b0ef6b4…d54`
@ `eoir-data b2ad1a4`; data SHA-256 `d9a4802f…2115b`).
Run: 49661748236 (success; synthetic self-test passed in-run).
Data: Wiser et al. (2013) Dryad 0hc2m `Concatenated.LTEE.data.all.csv`
(fitness vs ancestor per competition assay), obtained via Dryad API.
This is a calibration replication of Wiser et al.’s published
power-law finding under a frozen out-of-sample protocol; headline
results were known from the literature, parameters were fit only
on the fit window by the frozen script.

## Primary result (grand mean, Complete=Yes populations)

Fit on generations ≤20,000 (26 pop-generation means), validated on
>20,000 (15 means):

| Model | Fit params | In-sample BIC | Validation RMSE |
|---|---|---:|---:|
| Power \(w=1+a t^b\) | a=0.0235, b=0.32 | −174.1 | **0.0475** |
| Exponential saturation | A=1.510, B=−0.462, τ=3,698 | −160.9 | 0.1418 |
| Linear | a=3.63×10⁻⁵ | −96.7 | 0.7213 |

**Primary criterion met:** power-law validation RMSE (0.0475) is
about one-third of exponential saturation (0.1418). The exponential
model’s asymptote (~1.51) systematically under-predicts late fitness;
the power law (no maximum) extrapolates correctly from the first
20,000 generations to 50,000.

## Per-population (secondary)

Winner by validation RMSE: power 6 populations, exponential 5
(Ara+6 has no post-20,000 data in this file and is not scored).
Power exponents b range 0.20–0.55 across populations; the largest
exponential wins are Ara−4 (0.175 vs 0.351) and Ara−3 (0.068 vs
0.135; the citrate pop, whose late trajectory changes after the
Cit⁺ innovation at ~31,500 generations — a regime change no
single-shape model fit pre-20,000 should be expected to capture).
Per-population heterogeneity is expected under clonal interference
and mutator hitchhiking; the grand-mean shape is the registered
primary and it passes decisively.

## Interpretation (bounded)

In a constant environment with no peak in sight, mean fitness grows
as a power law over 50,000 generations — the formula-level reading
is that the accessible state space keeps expanding from the
population’s own innovations (new beneficial mutations, new niches
from clonal interference, occasional key innovations), so any
fixed-asymptote model fitted early will under-predict. That is the
calibration H1 was designed to test, and it survives out-of-sample.
It does not by itself validate the full formula architecture; it
validates one quantitative shape prediction (diminishing-returns
power law) against the natural saturation alternative on held-out
generations.

Files: `eoir-data/evidence/ltee_fitness_results.json` (+ hashes);
script `scripts/ltee_fitness_shape.py`; data pin in registration.
