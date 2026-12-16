# RC-001: Recursive Coherence Under Environmental Perturbation

This directory contains a small, inspectable radCAD model for a computational study of controller self-modification under environmental perturbation. The current source version is 1.4.0. The artificial system includes resources, integrity, damage, a boundary proxy, two memory timescales, selective sensing, alternative outcome-monitoring rules, and a modifiable controller. Follow-up drivers extend the challenge to 5,000 steps with moving task boundaries and bounded reserves.

It is an abstract simulation, not a biological cell model. Its equations encode hypotheses and design choices; simulation results can establish consequences of those assumptions, not the truth of the Five-Organ Principle. The Watcher now uses observed resource and integrity changes, but its rule is a coarse proxy that can misattribute causes such as low supply or delayed damage.

## What is implemented

- A fixed productive engine that acquires scheduled resources and repairs integrity.
- Six separately manipulable capacities: Skin, fast memory, slow memory, Spotlight, Brake, and Watcher.
- Five controller modes: open-loop, fixed feedback, unchecked updating, monitored/braked updating, and Five-Organ guarded updating.
- The mode comparison gives every arm the same moderately noisy Spotlight signal, so verified and raw task-error signals can differ.
- A three-phase training schedule followed by a reserved high/low hazard challenge.
- Random disturbances keyed by base seed, radCAD run number, timestep, and process. The same exogenous draws are therefore paired across parameter subsets.
- Separate trajectory outcomes for viability, identity continuity, regenerative organization, pre-challenge and challenge updates, challenge survival, challenge action accuracy, and the joint recursive-coherence event.
- Six radCAD simulation drivers plus paired-contrast and uncertainty summarizers: a four-mode comparison, the 64-configuration factorial, challenge-speed/starting-threshold sensitivity, Watcher-rule/stress/viability sensitivity, Watcher-threshold/smoothing sensitivity, and independent hazard/supply pattern sensitivity.

## radCAD version and sweep correction

The project pins radCAD 0.14.0 and targets Python 3.10–3.12. The installed local verification environment used Python 3.12. The current radCAD documentation says its parameter lists are read positionally, not as a Cartesian product. The six-factor product is constructed explicitly with Python's itertools.product, then supplied as aligned lists. This avoids the positional-sweep error in the supplied draft.

`requirements-lock.txt` records the exact package versions from the verified Python 3.12 environment. Create the environment and install the lock with:

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -r requirements-lock.txt
    .venv/bin/python -m pip install --no-deps -e .

radCAD's current docs describe policies as signal-producing functions, state-update functions as the state-changing functions, and ordered Partial State Update Blocks as timestep substeps. See the [official model structure guide](https://cadlabs.github.io/radCAD/reference/data-structures/) and [parameter-sweep guide](https://cadlabs.github.io/radCAD/how-to/parameter-sweeps/). The [installation guide](https://cadlabs.github.io/radCAD/tutorials/installation/) currently lists Python 3.10–3.12.

## Setup

From this directory:

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -e .
    .venv/bin/python -m unittest discover -s tests -v

Run the paired mode comparison:

    .venv/bin/python scripts/run_mode_comparison.py --runs 8 --timesteps 80

Run the six-factor pilot:

    .venv/bin/python scripts/run_organ_factorial.py --runs 8 --timesteps 80

Run the challenge sensitivity:

    .venv/bin/python scripts/run_challenge_sensitivity.py --runs 8 --timesteps 80

Compare outcome-monitoring rules:

    .venv/bin/python scripts/run_watcher_sensitivity.py --runs 8 --timesteps 80

Vary Watcher decision thresholds and smoothing:

    .venv/bin/python scripts/run_watcher_threshold_sensitivity.py --runs 8 --timesteps 80

Vary hazard and supply timing independently:

    .venv/bin/python scripts/run_environment_decoupling.py --runs 8 --timesteps 80

Summarize the mode comparison on a common maintenance outcome:

    .venv/bin/python scripts/summarize_paired_modes.py

Summarize exact binomial uncertainty for the v0.9 maintenance-success cells:

    .venv/bin/python scripts/summarize_uncertainty.py

The simulation drivers write trajectory-level CSV summaries under `results/pilot/v0.9/`. Each runs eight trajectories per configuration under three base seeds by default and records the seed. The paired contrast summarizer reads the v0.9 mode table and writes `results/pilot/v0.9/paired_mode_contrasts.csv`. The uncertainty summarizer writes two-sided exact binomial intervals for maintenance success in each v0.9 design cell to `results/pilot/v0.9/maintenance_uncertainty.csv`; these intervals are descriptive because the pilot explores many cells. The common maintenance outcome is comparable across fixed and adaptive modes; the update-required composite is reported only as an adaptive-mode outcome. Earlier pilot tables are retained in their versioned folders. The radCAD engine keeps substep trajectories in memory before they are summarized. The defaults are deliberately pilot-sized; choose confirmatory run counts only after model calibration, a smallest effect of interest, and a power or precision plan are specified.

An internal held-out model replication uses new seeds with the same full challenge grid. Its frozen design and limits are documented in `docs/VALIDATION_PLAN_RC001_V09.md`; results and reproducible summaries are under `results/validation/v0.9/`. This checks whether stochastic model outcomes reproduce under the frozen equations. It does not provide empirical or biological validation.

## Read the protocol before interpreting output

The publication-readiness decision is in docs/PUBLICATION_READINESS.md. The operational criteria and failure conditions are in docs/PROTOCOL_RC001.md. The ODD model description is in docs/ODD_RC001.md, the STRESS-aligned reporting audit is in docs/REPORTING_AUDIT.md, and the structured literature comparison is in docs/STRUCTURED_LITERATURE_COMPARISON.md (summarized in docs/RELATED_WORK_AUDIT.md). Venue fit, author declarations, license options, and public-release contents are prepared in docs/VENUE_ASSESSMENT.md, docs/SUBMISSION_DECLARATIONS.md, docs/LICENSE_RECOMMENDATION.md, and docs/PUBLIC_RELEASE_PLAN.md. The audit of prior Neural Shadow and MindHarness records is an internal working document and is excluded from any public release. Pilot calibration findings and required revisions are in docs/PILOT_NOTES.md. The held-out design is in docs/VALIDATION_PLAN_RC001_V09.md. The staged extensions for belief–world reflexivity, game theory, endogenous measurement, institutions, and biological comparison are in docs/EXTENSIONS.md.

No model result should be described as an empirical finding about cells, life, or real-world agents. A viable result only shows that the implementation satisfies the defined conditions under the chosen equations and disturbances.

## Review-response follow-ups

The submission candidate now leads with an independently calibrated fixed-controller comparison. A 26-value threshold search selected 0.38 at all three nominal switching intervals, with ties at the ceiling. On 100 new held-out seeds and 10 runs per seed, fixed feedback at 0.38 succeeded in 1,000/1,000 trajectories at each interval; monitored updating succeeded in 115/1,000, 996/1,000, and 1,000/1,000. At 80% of nominal resource supply, calibrated fixed feedback succeeded in 93% to 98% of held-out trajectories, while monitored updating succeeded in 0% to 0.3% in the two tested switching conditions.

The post-review additions comprise 74,800 trajectories across independent threshold calibration, held-out comparisons, nominal and supply-specific Watcher/Brake ablations, and resource-supply stress analyses. The follow-up plans were written before those runs but were not publicly preregistered. The results are exploratory and model-specific. See `docs/REVIEW_RESPONSE_ANALYSIS_2026-11-18.md`, the plans in `docs/REVIEW_RESPONSE_FOLLOWUP_PLAN_2026-11-18.md`, `docs/RESOURCE_SCARCITY_FOLLOWUP_PLAN_2026-11-18.md`, and `docs/RESOURCE_MECHANISM_FOLLOWUP_PLAN_2026-11-18.md`, and the versioned CSVs in `results/validation/`.

The current manuscript and combined review supplement are under `docs/submission_package/`. The author-attributed version 1.3.0 code/data release is public on Zenodo at [10.5281/zenodo.24334135](https://doi.org/10.5281/zenodo.24334135). It does not yet include the v1.4 source changes or v1.4-v1.6 follow-up results. The updated anonymous review ZIP contains those materials.
