from __future__ import annotations

import argparse
import csv
from pathlib import Path

from rc_study001.analysis import (
    summarize_binomial_outcomes,
    summarize_paired_mode_contrasts,
    write_csv,
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Summarize the frozen v0.9 held-out challenge-grid replication."
    )
    parser.add_argument(
        "--input",
        default="results/validation/v0.9/challenge_sensitivity_holdout.csv",
    )
    parser.add_argument(
        "--output-dir",
        default="results/validation/v0.9",
    )
    args = parser.parse_args()

    with Path(args.input).open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    cells = summarize_binomial_outcomes(
        rows,
        group_keys=(
            "architecture_mode",
            "initial_action_threshold",
            "challenge_shock_interval",
        ),
    )
    cell_rows = [
        {
            "architecture_mode": row["architecture_mode"],
            "initial_action_threshold": row["initial_action_threshold"],
            "challenge_shock_interval": row["challenge_shock_interval"],
            "successes": row["successes"],
            "trials": row["trials"],
            "maintenance_rate": row["rate"],
            "exact_95_lower": row["exact_95_lower"],
            "exact_95_upper": row["exact_95_upper"],
        }
        for row in cells
    ]
    output_dir = Path(args.output_dir)
    write_csv(cell_rows, output_dir / "maintenance_summary.csv")

    primary_rows = [
        row
        for row in rows
        if float(row["initial_action_threshold"]) == 0.50
        and int(row["challenge_shock_interval"]) == 5
    ]
    primary = summarize_paired_mode_contrasts(
        primary_rows,
        reference_mode="fixed_feedback",
        candidate_modes=("recursive_meta",),
    )
    write_csv(primary, output_dir / "primary_paired_contrast.csv")
    secondary = summarize_paired_mode_contrasts(
        primary_rows,
        reference_mode="fixed_feedback",
        candidate_modes=("unchecked_meta",),
    )
    write_csv(secondary, output_dir / "secondary_paired_contrast.csv")
    print(
        f"Saved {len(cell_rows)} design-cell summaries and "
        f"{len(primary)} primary plus {len(secondary)} secondary paired summaries "
        f"to {output_dir}"
    )


if __name__ == "__main__":
    main()
