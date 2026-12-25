# Public replication package (added 2026-12-16)

**Permanent copy:** version 1.1.0 is on Zenodo,
[10.5281/zenodo.25619455](https://doi.org/10.5281/zenodo.25619455).
Version 1.0.0 is still there,
[10.5281/zenodo.25603800](https://doi.org/10.5281/zenodo.25603800).

Purpose: close the Q1-reproducibility gap identified in the
2026-12-16 literature/Q1 review (public repo previously held
results documents but **zero code**). This directory makes the
analysis code and machine-readable evidence public alongside
the frozen registrations and results docs in this repo.

**Contents**

- `scripts/` — 37 analysis scripts copied from the private
  execution repo (`supermaxlol/eoir-data`). Secret-scan clean
  (no keys/tokens; all data sources are public downloads with
  in-workflow SHA-256 pins: EOIR fileshare archives, HMDA Data
  Browser API, EuropePMC supplements, pinned GitLab archive,
  PLOS figure PNG).
- `evidence/` — 107 evidence files (56 JSON, 50 TXT, 1 log;
  ~0.9 MB) copied from the execution repo: per-run results,
  script/data hashes, self-tests.
- `workflows/` — 36 GitHub Actions workflow files as run
  (reference copies; they executed in the private repo).
- `studies-001-106/` (added 2026-12-24): the original code and
  raw output for Studies 1 to 106, 200 files with a fingerprint
  for each. Its own README says what was checked and how to rerun.
- `fund-price-test/` (added 2026-12-24): the detailed plan,
  amendment, script and result behind `REAL_DATA_RESULTS.md`.
  In the Zenodo version 1.1.0, not in 1.0.0.
- `mortgage-grouped-check/` (added 2026-12-25): the plan and script
  for redoing the error ranges of the three mortgage tests by whole
  lender and county, and the result. The plan was saved here (commit
  `d19e12f`) before any result. In the Zenodo version
  1.1.0, not in 1.0.0.
- `farm-tenancy-test/` (added 2026-12-24): the script and result
  behind `REAL_MEASUREMENT_GATE2_PAYMENT.md`. In the Zenodo
  version 1.1.0, not in 1.0.0.
- `radcad-rc001/` — the RC-001 radCAD study harness located
  locally (2026-11-16): `src_rc_study001/`
  (model/analysis/sweeps), `tests/`, `scripts/`, README,
  pyproject, requirements-lock. **Provenance honesty:** this
  is the RC-001 recursive-coherence study, *not* the
  Studies 28–100 integrated-model harness, which is in
  `studies-001-106/batch28_100/`.
  RC-001 results/workdir outputs (67 MB) are not copied.

**Script → study mapping (grouped)**

| Scripts | Studies / registrations |
|---|---|
| `gate1_reconcile/bridge/holdout/successor_*`, `gate1_direction_*`, `eoir_postremand_bridge.py` | EOIR Gate 1, successor, direction bridges/exploratory, post-remand bridge |
| `hmda104_replication.py` | F8 HMDA durability replication (declared reconstruction, written before the original Study 104 code was recovered; the original is in `studies-001-106/run104/`) |
| `proteome_f9.py` | F9 Schmidt proteome replication |
| `watcher_tierr.py`, `skin_tierr.py`, `skin2_tierr.py`, `brake_tierr.py` | Tier-R W-R/S-R/S-R2/B-R/B-R2 |
| `memory_timescale_sweep.py` (Study 108), `memory_tworate_sweep.py` (109), `memory_adaptive_sweep.py` (110), `memory_mixed_sweep.py` (111), `memory_bayes112.py` (112), `memory_dwell_*`, `memory_lag200_validation.py` | Memory programme + Julou calibration/dwell/kink |
| `batch12_sims.py` | Batch-12 F1–F4/F12 simulations |
| `ltee_*.py` (12 files) | LTEE H1–H11 studies |
| `mori_spotlight_classes.py`, `granados_replicates.py` | Mori/Granados completions |

**How to rerun:** each script’s docstring names its frozen
registration (in this repo), inputs (public URLs + SHA-256
pins asserted in-workflow), and `--self-test` synthetic gate.
Run the self-test first; it must pass before any outcome is
computed. Dependencies: Python 3.11+, numpy/scipy/scikit-learn,
PyMuPDF (Skin-R), Pillow/openpyxl (F9/Skin-R2/Brake-R) —
per-workflow pins are in `workflows/`.

**Known limits (disclosed, not hidden):** F8 is a
reconstruction, written before the original Study 104 code was
recovered; the input data for Studies 101 to 106 is listed with
fingerprints but not stored here; EOIR November archive
distribution currently via justice.gov fileshare (520s observed
2026-12-16 — scripts assert the pin whenever reachable).
