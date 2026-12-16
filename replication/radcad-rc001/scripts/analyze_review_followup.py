from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any, Iterable

import numpy as np

from rc_study001.analysis import clopper_pearson_interval


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results/validation/v1.1_review_response"
OUT = DATA / "analysis"
BOOTSTRAPS = 20_000
ACTION_CUTOFFS = (0.60, 0.70, 0.80, 0.90, 1.00)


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


def num(row: dict[str, Any], key: str) -> float:
    return float(row[key])


def wilson(successes: int, trials: int, confidence: float = 0.95) -> tuple[float, float]:
    if trials <= 0:
        return (math.nan, math.nan)
    z = 1.959963984540054
    p = successes / trials
    denom = 1 + z * z / trials
    center = (p + z * z / (2 * trials)) / denom
    half = z * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials)) / denom
    return max(0.0, center - half), min(1.0, center + half)


def alt_success(
    row: dict[str, Any],
    *,
    resources: float = 0.45,
    integrity: float = 0.25,
    damage: float = 3.0,
    identity: float = 0.75,
    regenerative: float = 0.10,
    action_accuracy: float = 0.80,
) -> int:
    return int(
        num(row, "minimum_resources") >= resources
        and num(row, "challenge_minimum_resources") >= resources
        and num(row, "minimum_integrity") >= integrity
        and num(row, "challenge_minimum_integrity") >= integrity
        and num(row, "maximum_damage") <= damage
        and num(row, "challenge_maximum_damage") <= damage
        and num(row, "maximum_identity_distance") <= identity
        and num(row, "minimum_regenerative_capacity") >= regenerative
        and num(row, "challenge_action_accuracy") >= action_accuracy
    )


def cluster_bootstrap(
    paired: dict[str, list[float]],
    *,
    seed: int,
    replicates: int = BOOTSTRAPS,
) -> dict[str, Any]:
    seed_means = np.asarray(
        [mean(values) for _, values in sorted(paired.items())], dtype=float
    )
    point = float(seed_means.mean())
    count = len(seed_means)
    rng = np.random.default_rng(seed)
    boot = rng.choice(seed_means, size=(replicates, count), replace=True).mean(axis=1)
    low, high = (float(value) for value in np.quantile(boot, (0.025, 0.975)))
    return {
        "seed_clusters": count,
        "paired_trajectories": sum(len(values) for values in paired.values()),
        "paired_mean_difference": point,
        "cluster_bootstrap_95_low": low,
        "cluster_bootstrap_95_high": high,
        "bootstrap_replicates": replicates,
    }


def aggregate_cell(rows: list[dict[str, str]], outcome: str) -> dict[str, Any]:
    values = [num(row, outcome) for row in rows]
    n = len(values)
    successes = sum(int(value) for value in values) if outcome in {
        "maintenance_success", "challenge_survival", "sustained_viability",
        "identity_continuity", "regenerative_organization",
        "post_update_capacity", "recursive_adaptation_success",
    } else None
    result: dict[str, Any] = {"n": n}
    if successes is not None:
        lo, hi = clopper_pearson_interval(successes, n)
        result.update(
            successes=successes,
            rate=successes / n,
            clopper_pearson_95_low=lo,
            clopper_pearson_95_high=hi,
        )
    else:
        result["mean"] = mean(values)
        result["sd"] = math.sqrt(sum((x - mean(values)) ** 2 for x in values) / max(1, n - 1))
    return result


def run() -> None:
    calibration_path = DATA / "calibration_threshold_grid.csv"
    heldout_path = DATA / "heldout_baseline_comparison.csv"
    ablation_path = DATA / "watcher_brake_ablation.csv"
    calibration = load_csv(calibration_path)
    heldout = load_csv(heldout_path)
    ablation = load_csv(ablation_path)

    # Threshold choice is made from calibration rows only; held-out outcomes
    # are not consulted until all selected values have been frozen.
    cal_groups: dict[tuple[int, float], list[int]] = defaultdict(list)
    for row in calibration:
        key = (int(row["challenge_shock_interval"]), num(row, "initial_action_threshold"))
        cal_groups[key].append(int(row["maintenance_success"]))
    cal_table: list[dict[str, Any]] = []
    chosen: dict[int, float] = {}
    for interval in (2, 5, 10):
        candidates = []
        for (cell_interval, threshold), outcomes in cal_groups.items():
            if cell_interval != interval:
                continue
            rate = sum(outcomes) / len(outcomes)
            candidates.append((rate, threshold, len(outcomes)))
            cal_table.append({
                "challenge_shock_interval": interval,
                "threshold": threshold,
                "calibration_n": len(outcomes),
                "calibration_successes": sum(outcomes),
                "calibration_rate": rate,
            })
        best_rate = max(rate for rate, _, _ in candidates)
        tied = [threshold for rate, threshold, _ in candidates if abs(rate - best_rate) < 1e-12]
        chosen[interval] = min(tied, key=lambda t: (abs(t - 0.38), t))
    for row in cal_table:
        row["selected_for_interval"] = int(abs(row["threshold"] - chosen[row["challenge_shock_interval"]]) < 1e-12)
    write_csv(OUT / "calibration_thresholds.csv", cal_table)
    write_csv(OUT / "selected_thresholds.csv", [
        {"challenge_shock_interval": interval, "selected_fixed_threshold": threshold,
         "selection_rule": "highest calibration maintenance rate; ties nearest 0.38, then lower"}
        for interval, threshold in chosen.items()
    ])

    keys = ("challenge_shock_interval", "architecture_mode", "initial_action_threshold")
    grouped: dict[tuple[int, str, float], list[dict[str, str]]] = defaultdict(list)
    for row in heldout:
        grouped[(int(row[keys[0]]), row[keys[1]], num(row, keys[2]))].append(row)
    heldout_summary: list[dict[str, Any]] = []
    for (interval, mode, threshold), rows in sorted(grouped.items()):
        entry: dict[str, Any] = {
            "challenge_shock_interval": interval,
            "architecture_mode": mode,
            "initial_action_threshold": threshold,
            "calibrated_threshold": chosen[interval],
        }
        for outcome in (
            "maintenance_success", "challenge_survival", "challenge_action_accuracy",
            "minimum_resources", "minimum_integrity", "maximum_damage",
            "maximum_identity_distance", "minimum_regenerative_capacity",
            "architecture_update_count", "final_controller_gain", "final_action_threshold",
            "mean_absolute_verified_error",
        ):
            stats = aggregate_cell(rows, outcome)
            for key, value in stats.items():
                entry[f"{outcome}_{key}"] = value
        heldout_summary.append(entry)
    write_csv(OUT / "heldout_cell_summary.csv", heldout_summary)

    # Paired seed-cluster bootstrap; every run-index pair remains together.
    indexed: dict[tuple[int, float, str], dict[tuple[str, int], dict[str, str]]] = defaultdict(dict)
    for row in heldout:
        group = (int(row["challenge_shock_interval"]), num(row, "initial_action_threshold"), row["architecture_mode"])
        indexed[group][(row["base_seed"], int(row["run"]))] = row
    comparisons: list[dict[str, Any]] = []
    pair_specs: list[tuple[int, float, str, float, str, float, str]] = []
    for interval in (2, 5, 10):
        tuned = chosen[interval]
        for candidate_mode in ("unchecked_meta", "recursive_meta"):
            pair_specs.append((interval, tuned, candidate_mode, tuned, "fixed_feedback", tuned, f"{candidate_mode}_at_tuned_start_vs_tuned_fixed"))
            pair_specs.append((interval, 0.50, candidate_mode, 0.38, "fixed_feedback", 0.38, f"{candidate_mode}_0.50_vs_fixed_0.38"))
            pair_specs.append((interval, 0.50, candidate_mode, 0.50, "fixed_feedback", 0.50, f"{candidate_mode}_0.50_vs_fixed_0.50"))
    contrast_outcomes = (
        "maintenance_success",
        "challenge_survival",
        "challenge_action_accuracy",
        "minimum_resources",
        "minimum_integrity",
        "maximum_damage",
        "maximum_identity_distance",
        "minimum_regenerative_capacity",
        "architecture_update_count",
        "mean_absolute_verified_error",
    )
    for idx, (interval, cand_t, cand_mode, ref_t, ref_mode, _, label) in enumerate(pair_specs):
        candidate = indexed[(interval, cand_t, cand_mode)]
        reference = indexed[(interval, ref_t, ref_mode)]
        for outcome_index, outcome in enumerate(contrast_outcomes):
            paired: dict[str, list[float]] = defaultdict(list)
            for pair_key in sorted(set(candidate) & set(reference)):
                paired[pair_key[0]].append(
                    num(candidate[pair_key], outcome) - num(reference[pair_key], outcome)
                )
            stats = cluster_bootstrap(paired, seed=932_001 + idx * len(contrast_outcomes) + outcome_index)
            comparisons.append({
                "comparison": label,
                "outcome": outcome,
                "challenge_shock_interval": interval,
                "candidate_mode": cand_mode,
                "candidate_threshold": cand_t,
                "reference_mode": ref_mode,
                "reference_threshold": ref_t,
                "difference_direction": "raw candidate-minus-reference contrast; favorable sign depends on outcome",
                **stats,
            })
    write_csv(OUT / "paired_seed_cluster_bootstrap.csv", comparisons)

    # Threshold sensitivity: action accuracy and each viability proxy varied
    # one at a time; all other components retain their nominal cutoffs.
    cutoff_specs: list[tuple[str, float, dict[str, float]]] = []
    for value in ACTION_CUTOFFS:
        cutoff_specs.append(("challenge_action_accuracy_min", value, {"action_accuracy": value}))
    for value in (0.25, 0.45, 0.75):
        cutoff_specs.append(("resources_min", value, {"resources": value}))
    for value in (0.10, 0.25, 0.40):
        cutoff_specs.append(("integrity_min", value, {"integrity": value}))
    for value in (2.0, 3.0, 4.0):
        cutoff_specs.append(("damage_max", value, {"damage": value}))
    for value in (0.50, 0.75, 1.00):
        cutoff_specs.append(("identity_distance_max", value, {"identity": value}))
    for value in (0.05, 0.10, 0.20):
        cutoff_specs.append(("regenerative_capacity_min", value, {"regenerative": value}))
    sensitivity: list[dict[str, Any]] = []
    for (interval, mode, threshold), rows in sorted(grouped.items()):
        for dimension, value, overrides in cutoff_specs:
            outcomes = [alt_success(row, **overrides) for row in rows]
            successes = sum(outcomes)
            lo, hi = wilson(successes, len(outcomes))
            sensitivity.append({
                "challenge_shock_interval": interval,
                "architecture_mode": mode,
                "initial_action_threshold": threshold,
                "cutoff_dimension": dimension,
                "cutoff_value": value,
                "n": len(outcomes),
                "successes": successes,
                "rate": successes / len(outcomes),
                "wilson_95_low": lo,
                "wilson_95_high": hi,
            })
    write_csv(OUT / "outcome_definition_sensitivity.csv", sensitivity)

    # Mechanism arm summaries and paired comparisons with the reference mode.
    ablation_groups: dict[tuple[float, str], list[dict[str, str]]] = defaultdict(list)
    for row in ablation:
        ablation_groups[(num(row, "initial_action_threshold"), row["arm"])].append(row)
    ablation_summary: list[dict[str, Any]] = []
    for (threshold, arm), rows in sorted(ablation_groups.items()):
        entry: dict[str, Any] = {"initial_action_threshold": threshold, "arm": arm}
        for outcome in (
            "maintenance_success", "challenge_survival", "challenge_action_accuracy",
            "minimum_resources", "minimum_integrity", "maximum_damage",
            "architecture_update_count", "final_controller_gain", "final_action_threshold",
            "mean_absolute_verified_error",
        ):
            stats = aggregate_cell(rows, outcome)
            for key, value in stats.items():
                entry[f"{outcome}_{key}"] = value
        ablation_summary.append(entry)
    write_csv(OUT / "watcher_brake_ablation_summary.csv", ablation_summary)

    ablation_index: dict[tuple[float, str], dict[tuple[str, int], dict[str, str]]] = defaultdict(dict)
    for row in ablation:
        group = (num(row, "initial_action_threshold"), row["arm"])
        ablation_index[group][(row["base_seed"], int(row["run"]))] = row
    mechanism_specs = (
        ("recursive_trend_watch1_brake1", "recursive_instant_watch1_brake1", "trend_vs_instant_watcher_with_brake"),
        ("recursive_instant_watch1_brake1", "recursive_instant_watch1_brake0", "brake_vs_no_brake_with_instant_watcher"),
        ("recursive_trend_watch1_brake1", "recursive_trend_watch1_brake0", "brake_vs_no_brake_with_trend_watcher"),
        ("recursive_instant_watch1_brake1", "recursive_noiseonly_brake1", "reliable_vs_noise_only_watcher_with_brake"),
        ("recursive_instant_watch1_brake1", "recursive_injury_only_watch1_brake1", "instant_vs_injury_only_watcher_with_brake"),
    )
    mechanism_outcomes = (
        "maintenance_success",
        "challenge_action_accuracy",
        "minimum_integrity",
        "maximum_damage",
        "architecture_update_count",
        "mean_absolute_verified_error",
    )
    mechanism_contrasts: list[dict[str, Any]] = []
    contrast_index = 0
    for threshold in (0.38, 0.50):
        for candidate_arm, reference_arm, label in mechanism_specs:
            candidate = ablation_index[(threshold, candidate_arm)]
            reference = ablation_index[(threshold, reference_arm)]
            for outcome in mechanism_outcomes:
                paired: dict[str, list[float]] = defaultdict(list)
                for pair_key in sorted(set(candidate) & set(reference)):
                    paired[pair_key[0]].append(
                        num(candidate[pair_key], outcome) - num(reference[pair_key], outcome)
                    )
                stats = cluster_bootstrap(paired, seed=481_001 + contrast_index)
                mechanism_contrasts.append({
                    "comparison": label,
                    "outcome": outcome,
                    "initial_action_threshold": threshold,
                    "candidate_arm": candidate_arm,
                    "reference_arm": reference_arm,
                    "difference_direction": "raw candidate-minus-reference contrast; favorable sign depends on outcome",
                    **stats,
                })
                contrast_index += 1
    write_csv(OUT / "mechanism_paired_seed_cluster_bootstrap.csv", mechanism_contrasts)

    # Existing 27k grid gives an additional transparent static-threshold
    # benchmark, but choosing its best cell is labeled an in-sample upper bound.
    legacy = load_csv(ROOT / "results/validation/v1.0_expanded/challenge_sensitivity_expanded.csv")
    legacy_groups: dict[tuple[int, str, float], list[int]] = defaultdict(list)
    for row in legacy:
        legacy_groups[(int(row["challenge_shock_interval"]), row["architecture_mode"], float(row["initial_action_threshold"]))].append(int(row["maintenance_success"]))
    legacy_rows: list[dict[str, Any]] = []
    for interval in (2, 5, 10):
        fixed_rates = []
        for (cell_interval, mode, threshold), outcomes in sorted(legacy_groups.items()):
            if cell_interval != interval:
                continue
            entry = {
                "challenge_shock_interval": interval,
                "architecture_mode": mode,
                "initial_action_threshold": threshold,
                "n": len(outcomes),
                "successes": sum(outcomes),
                "rate": sum(outcomes) / len(outcomes),
                "threshold_selection": "descriptive; original grid reused; not held out",
            }
            legacy_rows.append(entry)
            if mode == "fixed_feedback":
                fixed_rates.append((sum(outcomes) / len(outcomes), threshold))
        best_rate = max(rate for rate, _ in fixed_rates)
        best_thresholds = [t for rate, t in fixed_rates if abs(rate - best_rate) < 1e-12]
        legacy_rows.append({
            "challenge_shock_interval": interval,
            "architecture_mode": "fixed_feedback_best_of_grid_in_sample",
            "initial_action_threshold": min(best_thresholds),
            "n": 1000,
            "successes": round(best_rate * 1000),
            "rate": best_rate,
            "threshold_selection": "in-sample upper benchmark; optimistic by construction",
        })
    write_csv(OUT / "original_grid_fixed_baselines.csv", legacy_rows)

    print(f"selected thresholds: {chosen}")
    print(f"wrote analysis tables under {OUT}")


if __name__ == "__main__":
    run()
