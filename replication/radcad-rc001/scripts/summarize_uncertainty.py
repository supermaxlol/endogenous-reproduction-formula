from __future__ import annotations

import argparse
import csv
from pathlib import Path

from rc_study001.analysis import summarize_binomial_outcomes


DESIGNS = {
    "mode_comparison": ("architecture_mode",),
    "challenge_sensitivity": (
        "architecture_mode",
        "initial_action_threshold",
        "challenge_shock_interval",
    ),
    "organ_factorial": (
        "q_skin",
        "q_fast_memory",
        "q_slow_memory",
        "q_spotlight",
        "q_brake",
        "q_watcher",
    ),
    "watcher_sensitivity": (
        "watcher_rule",
        "q_watcher",
        "stress_profile",
        "viability_definition",
    ),
    "watcher_threshold_sensitivity": (
        "watcher_rule",
        "q_watcher",
        "watcher_integrity_loss_threshold",
        "watcher_resource_loss_threshold",
        "watcher_ema_alpha",
    ),
    "environment_decoupling": (
        "hazard_pattern",
        "supply_pattern",
        "watcher_rule",
        "q_watcher",
    ),
}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Add exact binomial intervals to each v0.9 maintenance-success cell."
    )
    parser.add_argument(
        "--results-dir",
        default="results/pilot/v0.9",
        help="Directory containing the v0.9 trajectory-summary CSVs.",
    )
    parser.add_argument(
        "--output",
        default="results/pilot/v0.9/maintenance_uncertainty.csv",
        help="Output CSV path.",
    )
    args = parser.parse_args()

    result_dir = Path(args.results_dir)
    summaries = []
    for table, group_keys in DESIGNS.items():
        with (result_dir / f"{table}.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        for summary in summarize_binomial_outcomes(rows, group_keys=group_keys):
            group = ";".join(f"{key}={summary[key]}" for key in group_keys)
            summaries.append(
                {
                    "source_table": table,
                    "group": group,
                    "successes": summary["successes"],
                    "trials": summary["trials"],
                    "maintenance_rate": summary["rate"],
                    "exact_95_lower": summary["exact_95_lower"],
                    "exact_95_upper": summary["exact_95_upper"],
                }
            )

    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "source_table",
        "group",
        "successes",
        "trials",
        "maintenance_rate",
        "exact_95_lower",
        "exact_95_upper",
    ]
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summaries)
    print(f"Saved exact uncertainty summaries for {len(summaries)} design cells to {destination}")


if __name__ == "__main__":
    main()
