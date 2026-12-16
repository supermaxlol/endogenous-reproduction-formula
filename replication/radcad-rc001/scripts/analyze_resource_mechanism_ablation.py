from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

import numpy as np

from rc_study001.analysis import clopper_pearson_interval


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results/validation/v1.3_resource_mechanism/resource_mechanism_ablation.csv"
OUT = ROOT / "results/validation/v1.3_resource_mechanism/analysis"
BOOTSTRAPS = 20_000
OUTCOMES = (
    "maintenance_success",
    "challenge_survival",
    "challenge_action_accuracy",
    "challenge_minimum_resources",
    "minimum_integrity",
    "maximum_damage",
    "maximum_identity_distance",
    "minimum_regenerative_capacity",
    "architecture_update_count",
    "challenge_architecture_updates",
    "protected_steps",
    "mean_absolute_verified_error",
)


def load() -> list[dict[str, str]]:
    with DATA.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def number(row: dict[str, Any], key: str) -> float:
    return float(row[key])


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def summarize_cells(rows: list[dict[str, str]]) -> None:
    grouped: dict[tuple[int, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[(int(row["challenge_shock_interval"]), row["arm"])].append(row)
    summary: list[dict[str, Any]] = []
    for (interval, arm), cell in sorted(grouped.items()):
        entry: dict[str, Any] = {
            "supply_multiplier": 0.80,
            "challenge_shock_interval": interval,
            "initial_action_threshold": number(cell[0], "initial_action_threshold"),
            "arm": arm,
            "architecture_mode": cell[0]["architecture_mode"],
            "watcher_rule": cell[0]["watcher_rule"],
            "watcher_quality": number(cell[0], "q_watcher"),
            "brake_capacity": number(cell[0], "q_brake"),
            "n": len(cell),
            "seed_clusters": len({row["base_seed"] for row in cell}),
        }
        for outcome in OUTCOMES:
            values = [number(row, outcome) for row in cell]
            if outcome in {"maintenance_success", "challenge_survival"}:
                successes = sum(int(value) for value in values)
                low, high = clopper_pearson_interval(successes, len(values))
                entry[f"{outcome}_successes"] = successes
                entry[f"{outcome}_rate"] = successes / len(values)
                entry[f"{outcome}_exact_95_low"] = low
                entry[f"{outcome}_exact_95_high"] = high
            else:
                entry[f"{outcome}_mean"] = mean(values)
                entry[f"{outcome}_sd"] = math.sqrt(
                    sum((value - mean(values)) ** 2 for value in values) / max(1, len(values) - 1)
                )
        summary.append(entry)
    write_csv(OUT / "resource_mechanism_cell_summary.csv", summary)


def paired_contrasts(rows: list[dict[str, str]]) -> None:
    indexed: dict[tuple[int, str], dict[tuple[str, int], dict[str, str]]] = defaultdict(dict)
    for row in rows:
        key = (int(row["challenge_shock_interval"]), row["arm"])
        indexed[key][(row["base_seed"], int(row["run"]))] = row
    comparisons = (
        ("recursive_trend_watch1_brake1", "recursive_instant_watch1_brake1", "trend_plus_brake_vs_instant_plus_brake"),
        ("recursive_instant_watch1_brake1", "recursive_instant_watch1_brake0", "small_vs_large_cap_instant_watcher"),
        ("recursive_trend_watch1_brake1", "recursive_trend_watch1_brake0", "small_vs_large_cap_trend_watcher"),
        ("recursive_injury_only_watch1_brake1", "recursive_instant_watch1_brake1", "injury_only_vs_instant_watcher_small_cap"),
        ("recursive_noiseonly_brake1", "recursive_instant_watch1_brake1", "noise_only_vs_reliable_instant_small_cap"),
        ("recursive_trend_watch1_brake0", "recursive_instant_watch1_brake0", "trend_vs_instant_large_cap"),
        ("recursive_trend_watch1_brake1", "fixed_feedback", "trend_plus_brake_vs_fixed_feedback"),
        ("unchecked_meta", "fixed_feedback", "unchecked_update_vs_fixed_feedback"),
        ("recursive_instant_watch1_brake1", "fixed_feedback", "instant_monitored_vs_fixed_feedback"),
    )
    estimates: list[dict[str, Any]] = []
    counter = 0
    for interval in (2, 5):
        for candidate_arm, reference_arm, label in comparisons:
            candidate = indexed[(interval, candidate_arm)]
            reference = indexed[(interval, reference_arm)]
            for outcome_index, outcome in enumerate(OUTCOMES):
                paired: dict[str, list[float]] = defaultdict(list)
                for key in sorted(set(candidate) & set(reference)):
                    paired[key[0]].append(number(candidate[key], outcome) - number(reference[key], outcome))
                cluster_means = np.asarray(
                    [mean(values) for _, values in sorted(paired.items())], dtype=float
                )
                rng = np.random.default_rng(880_001 + counter)
                bootstrap = rng.choice(
                    cluster_means,
                    size=(BOOTSTRAPS, len(cluster_means)),
                    replace=True,
                ).mean(axis=1)
                low, high = np.quantile(bootstrap, (0.025, 0.975))
                estimates.append({
                    "supply_multiplier": 0.80,
                    "challenge_shock_interval": interval,
                    "comparison": label,
                    "candidate_arm": candidate_arm,
                    "reference_arm": reference_arm,
                    "outcome": outcome,
                    "difference_direction": "candidate minus reference",
                    "seed_clusters": len(cluster_means),
                    "paired_trajectories": sum(map(len, paired.values())),
                    "paired_mean_difference": float(cluster_means.mean()),
                    "cluster_bootstrap_95_low": float(low),
                    "cluster_bootstrap_95_high": float(high),
                    "bootstrap_replicates": BOOTSTRAPS,
                })
                counter += 1
    write_csv(OUT / "resource_mechanism_paired_seed_cluster_bootstrap.csv", estimates)


def main() -> None:
    rows = load()
    if len(rows) != 6_000:
        raise ValueError(f"Expected 6,000 run-level records, found {len(rows)}")
    if len({row["base_seed"] for row in rows}) != 100:
        raise ValueError("Expected 100 independent seed clusters")
    summarize_cells(rows)
    paired_contrasts(rows)
    print(f"wrote resource mechanism analyses under {OUT}")


if __name__ == "__main__":
    main()
