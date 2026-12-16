from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results/validation/v1.2_resource_stress"
OUT = DATA / "analysis"
BOOTSTRAPS = 20_000
INTERVALS = (2, 5)
SUPPLY_MULTIPLIERS = (0.70, 0.80, 0.90, 1.00)


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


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


def value(row: dict[str, Any], key: str) -> float:
    return float(row[key])


def wilson(successes: int, trials: int) -> tuple[float, float]:
    z = 1.959963984540054
    p = successes / trials
    denom = 1.0 + z * z / trials
    center = (p + z * z / (2 * trials)) / denom
    half = z * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials)) / denom
    return max(0.0, center - half), min(1.0, center + half)


def bootstrap(paired: dict[str, list[float]], seed: int) -> dict[str, Any]:
    cluster_means = np.asarray([mean(items) for _, items in sorted(paired.items())], dtype=float)
    rng = np.random.default_rng(seed)
    samples = rng.choice(cluster_means, size=(BOOTSTRAPS, len(cluster_means)), replace=True).mean(axis=1)
    low, high = np.quantile(samples, (0.025, 0.975))
    return {
        "seed_clusters": len(cluster_means),
        "paired_trajectories": sum(map(len, paired.values())),
        "paired_mean_difference": float(cluster_means.mean()),
        "cluster_bootstrap_95_low": float(low),
        "cluster_bootstrap_95_high": float(high),
        "bootstrap_replicates": BOOTSTRAPS,
    }


def main() -> None:
    calibration = load_csv(DATA / "resource_calibration_threshold_grid.csv")
    heldout = load_csv(DATA / "resource_heldout_comparison.csv")
    OUT.mkdir(parents=True, exist_ok=True)

    calibration_groups: dict[tuple[float, int, float], list[int]] = defaultdict(list)
    for row in calibration:
        key = (
            value(row, "resource_supply_multiplier"),
            int(row["challenge_shock_interval"]),
            value(row, "initial_action_threshold"),
        )
        calibration_groups[key].append(int(row["maintenance_success"]))

    selected: dict[tuple[float, int], float] = {}
    calibration_summary: list[dict[str, Any]] = []
    for multiplier in SUPPLY_MULTIPLIERS:
        for interval in INTERVALS:
            candidates = []
            for (cell_multiplier, cell_interval, threshold), outcomes in calibration_groups.items():
                if cell_multiplier != multiplier or cell_interval != interval:
                    continue
                successes = sum(outcomes)
                rate = successes / len(outcomes)
                candidates.append((rate, threshold))
            best = max(rate for rate, _ in candidates)
            tied = [threshold for rate, threshold in candidates if abs(rate - best) < 1e-12]
            chosen = min(tied, key=lambda threshold: (abs(threshold - 0.38), threshold))
            selected[(multiplier, interval)] = chosen
            for (cell_multiplier, cell_interval, threshold), outcomes in calibration_groups.items():
                if cell_multiplier != multiplier or cell_interval != interval:
                    continue
                calibration_summary.append({
                    "resource_supply_multiplier": multiplier,
                    "challenge_shock_interval": interval,
                    "threshold": threshold,
                    "calibration_n": len(outcomes),
                    "calibration_successes": sum(outcomes),
                    "calibration_rate": sum(outcomes) / len(outcomes),
                    "selected_threshold": int(abs(threshold - chosen) < 1e-12),
                })
    write_csv(OUT / "resource_calibration_thresholds.csv", calibration_summary)
    write_csv(OUT / "resource_selected_thresholds.csv", [
        {
            "resource_supply_multiplier": multiplier,
            "challenge_shock_interval": interval,
            "selected_fixed_threshold": threshold,
            "selection_rule": "highest calibration maintenance rate; ties nearest 0.38, then lower",
        }
        for (multiplier, interval), threshold in sorted(selected.items())
    ])

    cell_groups: dict[tuple[float, int, str, float], list[dict[str, str]]] = defaultdict(list)
    for row in heldout:
        key = (
            value(row, "resource_supply_multiplier"),
            int(row["challenge_shock_interval"]),
            row["architecture_mode"],
            value(row, "initial_action_threshold"),
        )
        cell_groups[key].append(row)
    binary = {
        "maintenance_success", "challenge_survival", "sustained_viability",
        "identity_continuity", "regenerative_organization",
    }
    metrics = (
        "maintenance_success", "challenge_survival", "sustained_viability",
        "identity_continuity", "regenerative_organization",
        "challenge_action_accuracy", "minimum_resources", "challenge_minimum_resources",
        "minimum_integrity", "challenge_minimum_integrity", "maximum_damage",
        "maximum_identity_distance", "minimum_regenerative_capacity",
        "architecture_update_count", "mean_absolute_verified_error",
    )
    cell_summary: list[dict[str, Any]] = []
    for (multiplier, interval, mode, threshold), rows in sorted(cell_groups.items()):
        entry: dict[str, Any] = {
            "resource_supply_multiplier": multiplier,
            "challenge_shock_interval": interval,
            "architecture_mode": mode,
            "initial_action_threshold": threshold,
            "calibrated_threshold": selected[(multiplier, interval)],
            "n": len(rows),
            "seed_clusters": len({row["base_seed"] for row in rows}),
        }
        for metric in metrics:
            values = [value(row, metric) for row in rows]
            if metric in binary:
                successes = sum(int(item) for item in values)
                low, high = wilson(successes, len(values))
                entry[f"{metric}_successes"] = successes
                entry[f"{metric}_rate"] = successes / len(values)
                entry[f"{metric}_wilson_95_low"] = low
                entry[f"{metric}_wilson_95_high"] = high
            else:
                entry[f"{metric}_mean"] = mean(values)
                entry[f"{metric}_sd"] = math.sqrt(
                    sum((item - mean(values)) ** 2 for item in values) / max(1, len(values) - 1)
                )
        cell_summary.append(entry)
    write_csv(OUT / "resource_heldout_cell_summary.csv", cell_summary)

    indexed: dict[tuple[float, int, str, float], dict[tuple[str, int], dict[str, str]]] = defaultdict(dict)
    for row in heldout:
        group = (
            value(row, "resource_supply_multiplier"),
            int(row["challenge_shock_interval"]),
            row["architecture_mode"],
            value(row, "initial_action_threshold"),
        )
        indexed[group][(row["base_seed"], int(row["run"]))] = row

    comparisons: list[dict[str, Any]] = []
    outcomes = (
        "maintenance_success", "challenge_survival", "challenge_action_accuracy",
        "minimum_resources", "challenge_minimum_resources", "minimum_integrity",
        "maximum_damage", "maximum_identity_distance", "minimum_regenerative_capacity",
        "mean_absolute_verified_error",
    )
    contrast_index = 0
    for multiplier in SUPPLY_MULTIPLIERS:
        for interval in INTERVALS:
            tuned = selected[(multiplier, interval)]
            contrasts = []
            for mode in ("unchecked_meta", "recursive_meta"):
                contrasts.append((mode, tuned, "fixed_feedback", tuned, f"{mode}_at_tuned_threshold_vs_tuned_fixed"))
                contrasts.append((mode, 0.38, "fixed_feedback", tuned, f"{mode}_0.38_vs_tuned_fixed"))
                contrasts.append((mode, 0.50, "fixed_feedback", tuned, f"{mode}_0.50_vs_tuned_fixed"))
            for candidate_mode, candidate_threshold, reference_mode, reference_threshold, label in contrasts:
                candidate = indexed[(multiplier, interval, candidate_mode, candidate_threshold)]
                reference = indexed[(multiplier, interval, reference_mode, reference_threshold)]
                for outcome in outcomes:
                    paired: dict[str, list[float]] = defaultdict(list)
                    for pair_key in sorted(set(candidate) & set(reference)):
                        paired[pair_key[0]].append(
                            value(candidate[pair_key], outcome) - value(reference[pair_key], outcome)
                        )
                    comparisons.append({
                        "resource_supply_multiplier": multiplier,
                        "challenge_shock_interval": interval,
                        "comparison": label,
                        "outcome": outcome,
                        "candidate_mode": candidate_mode,
                        "candidate_threshold": candidate_threshold,
                        "reference_mode": reference_mode,
                        "reference_threshold": reference_threshold,
                        "difference_direction": "raw candidate-minus-reference contrast; favorable sign depends on outcome",
                        **bootstrap(paired, seed=771_001 + contrast_index),
                    })
                    contrast_index += 1
    write_csv(OUT / "resource_paired_seed_cluster_bootstrap.csv", comparisons)

    print(f"selected thresholds: {selected}")
    print(f"wrote resource-stress analyses under {OUT}")


if __name__ == "__main__":
    main()
