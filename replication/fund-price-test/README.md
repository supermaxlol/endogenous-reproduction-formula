# Fund-price test: detailed plan, code and result

Added 24 December 2026. These are the original files behind
`REAL_DATA_RESULTS.md`, unchanged. That document quotes the
fingerprints of the plan and its amendment, but the files
themselves were missing from this repository until now.

| File | What it is |
|---|---|
| `PREREGISTRATION_REALDATA.md` | Detailed plan, written 15 December 2026 |
| `PREREGISTRATION_AMENDMENT_1.md` | Change of data source, written before any prices were seen |
| `*.sha256` | Fingerprints of the two plan files |
| `run_realdata.py` | The script |
| `results_realdata.json` | The result |

Three things a reader should know:

- Only the outline, `REAL_DATA_PREDICTION.md`, was public before
  the result. This detailed plan was not. Its date rests on the
  file times and the recorded fingerprints.
- The plan said the test would not run if its data source failed,
  and that no other source would be tried. The source did fail.
  The amendment reversed that rule and allowed one other source.
- The raw price files are not included. The script downloads them
  again, and writes over `results_realdata.json` when it runs, so
  run it in a copy. The provider may have revised its prices.

These files are not in version 1.0.0 of the Zenodo package.
