# Studies 1 to 106: original code and raw output (added 2026-12-24)

These are the original files from the 15 December 2026 runs. They were
recovered on 2026-12-24 from the cloud computer where the studies ran.
Every study file is an unchanged copy. `SHA256SUMS.txt` lists the
fingerprint of each one.

## Where each study is

| Studies | Folder | Script | Raw output |
|---|---|---|---|
| 1 | `run/` | `simulate.py` | `results.json` |
| 2 to 27 | `run2/` to `run27/` | `simulateN.py` | `resultsN.json` |
| 28 to 100 | `batch28_100/` | `design.py`, `simulate.py` | `results_28_100.json`, six part files and logs |
| 101 | `run101/` | seven scripts | `results/` |
| 102 | `run102/` | `analyze_102.py` | `results_102.json` |
| 103 | `run103/` | `run103.py` | `results103.json` |
| 104 | `run104/` | `analyze_104.py` | `results_104.json` |
| 105 | `run105/` | `analysis105.py`, `posthoc105.py` and helpers | `results/` |
| 106 | `run106/` | `run106.py` | `results106.json` |

## What was checked

- **102, 103, 104 and 106:** the scripts and raw outputs match the
  SHA-256 fingerprints published in this repository on 15 December.
- **28 to 100:** the raw outputs rebuild all 73 published results
  documents, character for character.
- **1 to 27:** the preregistrations match the fingerprints printed in
  the results documents, and the published numbers were compared with
  the raw outputs. No script fingerprint was published for these
  studies, so the match rests on the numbers.
- **101 and 105:** the preregistrations match. No script fingerprint
  was published for these two either.
- **Reruns:** Studies 1 and 28 to 31 were run again on 2026-12-24 and
  gave the same results. Study 31 differed only in the last digits of
  its p-values. The other studies were not rerun.

## How to rerun

Studies 1 to 100 are simulations and need no input data. The reruns used
Python 3.12.4, radCAD 0.14.0, numpy 1.26.4 and scipy 1.14.1. Copy a
folder somewhere else first, because each script writes its output next
to itself or in the current folder.

    python simulate2.py          # inside a copy of run2/
    python simulate.py 28 100    # inside a copy of batch28_100/

Studies 101 to 106 need public data that is not stored here.
`INPUT_DATA.tsv` lists each file with its size and SHA-256 fingerprint.
Studies 103 and 106 also expect the original folder layout under
`~/workspace/empirical-design/`.

## Known limits

- Study 102 was amended before its final run, to accept a second name
  for one column. The script here is the amended version. The earlier
  version was not recovered.
- Two helper scripts from `batch28_100/` are not included. One turned
  the raw output into results documents and the other uploaded them.
  Neither one computes a result.
- A few files still contain folder paths from the original computer.
  They were left as they were so that the fingerprints stay valid.
- In Studies 28 to 100, the arms without a feature are given worse
  settings by design. "Confirmed" therefore describes how the model
  behaves. It is not evidence about the real world.
