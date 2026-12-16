from __future__ import annotations

import argparse
import csv
from pathlib import Path

from rc_study001.analysis import summarize_paired_mode_contrasts, write_csv


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Compare controller modes on shared maintenance outcomes, paired by seed and run."
        )
    )
    parser.add_argument(
        "--input",
        default="results/pilot/v0.9/mode_comparison.csv",
        help="Trajectory summary CSV from run_mode_comparison.py.",
    )
    parser.add_argument(
        "--output",
        default="results/pilot/v0.9/paired_mode_contrasts.csv",
        help="Paired contrast summary CSV destination.",
    )
    args = parser.parse_args()

    source = Path(args.input)
    with source.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    contrasts = summarize_paired_mode_contrasts(rows)
    destination = write_csv(contrasts, args.output)
    print(f"Saved {len(contrasts)} paired mode contrasts to {destination}")


if __name__ == "__main__":
    main()
