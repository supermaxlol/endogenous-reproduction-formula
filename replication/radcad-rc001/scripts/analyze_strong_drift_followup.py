"""Summarize the 5,000-step strong-drift follow-up."""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.5_strong_drift"
BOOTSTRAP_REPS = 20_000
BOOTSTRAP_SEED = 20261119
METRICS = (
    "challenge_viable_fraction",
    "time_to_first_viability_failure",
    "challenge_action_accuracy",
    "challenge_survival",
    "maintenance_success",
    "mean_challenge_resources",
    "mean_challenge_integrity",
    "final_action_threshold",
)


def read_rows(path: Path) -> list[dict[str, Any]]:
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def write_rows(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def calibration_ties(rows: list[dict[str, Any]]) -> dict[str, tuple[float, int]]:
    grouped: dict[tuple[str, float], list[float]] = defaultdict(list)
    for row in rows:
        grouped[(row["profile"], float(row["initial_action_threshold"]))].append(
            float(row["challenge_viable_fraction"])
        )
    result = {}
    for profile in ("initial_stationary", "strong_drift"):
        rates = {
            threshold: mean(values)
            for (candidate_profile, threshold), values in grouped.items()
            if candidate_profile == profile
        }
        best = max(rates.values())
        result[profile] = (best, sum(abs(value - best) < 1e-12 for value in rates.values()))
    return result


def cell_summaries(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[(row["profile"], row["arm"])].append(row)
    output = []
    for (profile, arm), cell in sorted(grouped.items()):
        item: dict[str, Any] = {
            "profile": profile,
            "arm": arm,
            "n_seed_clusters": len(cell),
        }
        for metric in METRICS:
            item[f"mean_{metric}"] = mean(float(row[metric]) for row in cell)
        item["full_challenge_survivors"] = sum(
            int(row["challenge_survival"]) for row in cell
        )
        item["maintenance_successes"] = sum(
            int(row["maintenance_success"]) for row in cell
        )
        item["mean_final_task_boundary"] = mean(
            float(row["final_task_boundary"]) for row in cell
        )
        output.append(item)
    return output


def epoch_summaries(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str, int], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        epoch = (int(row["challenge_bin_start"]) - 1) // 500 + 1
        grouped[(row["profile"], row["arm"], epoch)].append(row)
    metrics = (
        "viable_fraction",
        "action_accuracy",
        "mean_hazard",
        "mean_supply",
        "mean_resources",
        "mean_integrity",
        "mean_task_boundary",
    )
    output = []
    for (profile, arm, epoch), bins in sorted(grouped.items()):
        item: dict[str, Any] = {
            "profile": profile,
            "arm": arm,
            "epoch_start": (epoch - 1) * 500 + 1,
            "epoch_end": epoch * 500,
            "n_seed_clusters": len({row["seed"] for row in bins}),
        }
        for metric in metrics:
            item[f"mean_{metric}"] = mean(float(row[metric]) for row in bins)
        output.append(item)
    return output


def paired_differences(
    rows: list[dict[str, Any]], profile: str, candidate: str, reference: str, metric: str
) -> list[float]:
    by_seed: dict[str, dict[str, float]] = defaultdict(dict)
    for row in rows:
        if row["profile"] == profile and row["arm"] in {candidate, reference}:
            by_seed[row["seed"]][row["arm"]] = float(row[metric])
    return [
        values[candidate] - values[reference]
        for _, values in sorted(by_seed.items())
        if candidate in values and reference in values
    ]


def bootstrap_interval(values: list[float], rng: np.random.Generator) -> tuple[float, float, float]:
    values_array = np.asarray(values, dtype=float)
    n = len(values_array)
    indices = rng.integers(0, n, size=(BOOTSTRAP_REPS, n))
    means = values_array[indices].mean(axis=1)
    low, high = np.quantile(means, [0.025, 0.975])
    return float(values_array.mean()), float(low), float(high)


def paired_contrasts(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    contrasts = []
    for profile in ("initial_stationary", "strong_drift"):
        comparisons = (
            [
                ("unchecked_update", "fixed_profile_calibrated"),
                ("monitored_update", "fixed_profile_calibrated"),
            ]
            if profile == "initial_stationary"
            else [
                ("unchecked_update", "fixed_stale_stationary_calibration"),
                ("unchecked_update", "fixed_profile_calibrated"),
                ("monitored_update", "fixed_stale_stationary_calibration"),
                ("monitored_update", "fixed_profile_calibrated"),
                ("fixed_profile_calibrated", "fixed_stale_stationary_calibration"),
            ]
        )
        for candidate, reference in comparisons:
            for metric in METRICS:
                values = paired_differences(rows, profile, candidate, reference, metric)
                if not values:
                    continue
                estimate, low, high = bootstrap_interval(values, rng)
                contrasts.append(
                    {
                        "profile": profile,
                        "candidate": candidate,
                        "reference": reference,
                        "metric": metric,
                        "n_seed_clusters": len(values),
                        "candidate_minus_reference": estimate,
                        "cluster_bootstrap_95_low": low,
                        "cluster_bootstrap_95_high": high,
                        "bootstrap_replicates": BOOTSTRAP_REPS,
                    }
                )
    return contrasts


def render_report(
    calibration: list[dict[str, Any]],
    heldout: list[dict[str, Any]],
    bins: list[dict[str, Any]],
    cells: list[dict[str, Any]],
    epochs: list[dict[str, Any]],
    contrasts: list[dict[str, Any]],
) -> str:
    selected = {
        row["profile"]: float(row["selected_threshold"])
        for row in read_rows(OUT / "selected_thresholds.csv")
    }
    ties = calibration_ties(calibration)
    lines = [
        "# RC-001 strong-drift follow-up: 5,000-step held-out results",
        "",
        "**Status:** exploratory, model-specific simulation. The plan was recorded before calibration and held-out runs; it was not publicly preregistered. The run tests a deliberately stronger moving-task and bounded-reserve design than v1.4.",
        "",
        "## Design and completion",
        "",
        f"Calibration: {len(calibration):,} trajectories across two profiles, 26 thresholds, and 50 seeds per profile.",
        f"Held-out validation: {len(heldout):,} controller trajectories across 100 new seed clusters per profile.",
        f"Path summaries: {len(bins):,} 100-step bins.",
        "The challenge lasts 5,000 steps after 60 training steps. High/low hazard rises from 0.65/0.45 to 0.85/0.65; paired supply falls from 0.45/0.85 to 0.30/0.70. The evaluator's action boundary moves from 0.50 to 0.70. Resource stock is capped at 10.0 and decays by 0.1% per step before new supply.",
        "",
        "## Main finding",
        "",
        "Under this combined moving-task and bounded-reserve stress profile, both fixed rules eventually lose viability: neither survived all 5,000 challenge steps in any of 100 held-out seeds. Their mean viable fractions were 0.334 for the stale stationary-calibrated rule and 0.341 for the full-path-calibrated rule. The direct paired difference was +0.0068 for full-path calibration (seed-cluster bootstrap 95% interval [0.0061, 0.0074]); its mean time-to-first-failure difference was -28 steps (95% interval [-94, +22.5]). The monitored updater averaged 0.310 viable fraction and the unchecked updater 0.008. Thus a fixed rule can work for roughly the first 1,500 steps and then fail under this specified stress, while the tested updaters do not prevent that failure and perform worse on average. Because the task boundary, hazard, supply, and reserve dynamics all change together, this run does not isolate which change causes failure.",
        "",
        "## Calibration",
        "",
        "Calibration maximized mean challenge viable fraction. Ties were resolved by proximity to 0.38, then the lower value.",
        "",
        "| Profile | Selected fixed threshold | Top-scoring thresholds tied | Best mean viable fraction |",
        "|---|---:|---:|---:|",
    ]
    for profile in ("initial_stationary", "strong_drift"):
        best, tie_count = ties[profile]
        lines.append(
            f"| {profile} | {selected[profile]:.3f} | {tie_count} | {best:.3f} |"
        )

    lines.extend(
        [
            "",
            "## Held-out outcomes",
            "",
            "Viable fraction is the fraction of challenge steps with resources >= 0.45, integrity >= 0.25, and damage <= 3.0. Time to first failure is censored at 5,000 steps.",
            "",
            "| Profile | Controller | n | Viable fraction | First-failure steps | Action accuracy | Full survival | Maintenance success | Mean resources | Mean integrity | Final controller threshold |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in cells:
        lines.append(
            f"| {row['profile']} | {row['arm']} | {row['n_seed_clusters']} | "
            f"{row['mean_challenge_viable_fraction']:.3f} | "
            f"{row['mean_time_to_first_viability_failure']:.1f} | "
            f"{row['mean_challenge_action_accuracy']:.3f} | "
            f"{row['mean_challenge_survival']:.3f} | "
            f"{row['mean_maintenance_success']:.3f} | "
            f"{row['mean_mean_challenge_resources']:.3f} | "
            f"{row['mean_mean_challenge_integrity']:.3f} | "
            f"{row['mean_final_action_threshold']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## Strong-drift path by 500-step epoch",
            "",
            "Averaged over the 100 held-out seeds. This table shows whether performance changes as the task boundary, hazard distribution, and supply move together.",
            "",
            "| Challenge epoch | Controller | Viable fraction | Action accuracy | Mean supply | Mean resources | Mean integrity | Mean task boundary |",
            "|---|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in epochs:
        if row["profile"] != "strong_drift":
            continue
        lines.append(
            f"| {row['epoch_start']}-{row['epoch_end']} | {row['arm']} | "
            f"{row['mean_viable_fraction']:.3f} | {row['mean_action_accuracy']:.3f} | "
            f"{row['mean_mean_supply']:.3f} | {row['mean_mean_resources']:.3f} | "
            f"{row['mean_mean_integrity']:.3f} | {row['mean_mean_task_boundary']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## Paired viable-fraction contrasts",
            "",
            "Positive values favor the candidate. Intervals resample seed clusters, not timesteps; they are descriptive, with no confirmatory p-values. The direct comparison between the two fixed rules was added to quantify the stale-versus-full-path calibration difference.",
            "",
            "| Profile | Candidate | Reference | Difference | Cluster-bootstrap 95% interval |",
            "|---|---|---|---:|---:|",
        ]
    )
    for row in contrasts:
        if row["metric"] != "challenge_viable_fraction":
            continue
        lines.append(
            f"| {row['profile']} | {row['candidate']} | {row['reference']} | "
            f"{row['candidate_minus_reference']:+.3f} | "
            f"[{row['cluster_bootstrap_95_low']:+.3f}, {row['cluster_bootstrap_95_high']:+.3f}] |"
        )

    lines.extend(
        [
            "",
            "## Limits",
            "",
            "The resource cap, reserve leak, schedules, and moving action boundary are hand-specified stress assumptions. The unchecked updater uses the current task boundary to label its noisy observation, so it receives a form of task feedback unavailable to the monitored updater. The full-path-calibrated fixed rule is a strong baseline because calibration sees the complete drift schedule. Failures or advantages here concern these rules and assumptions only; they do not establish a universal need for adaptation or a law of certain death.",
            "",
            "Full calibration and held-out CSVs, 100-step trajectory bins, cell and epoch summaries, paired contrasts, checksums, and the frozen plan accompany this report.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    calibration = read_rows(OUT / "calibration.csv")
    heldout = read_rows(OUT / "heldout.csv")
    bins = read_rows(OUT / "trajectory_bins.csv")
    cells = cell_summaries(heldout)
    epochs = epoch_summaries(bins)
    contrasts = paired_contrasts(heldout)
    write_rows(OUT / "cell_summary.csv", cells)
    write_rows(OUT / "epoch_summary.csv", epochs)
    write_rows(OUT / "paired_contrasts.csv", contrasts)
    (OUT / "analysis_report.md").write_text(
        render_report(calibration, heldout, bins, cells, epochs, contrasts),
        encoding="utf-8",
    )
    print(f"calibration rows: {len(calibration)}")
    print(f"held-out rows: {len(heldout)}")
    print(f"trajectory bins: {len(bins)}")
    print(f"cell summaries: {len(cells)}")
    print(f"epoch summaries: {len(epochs)}")
    print(f"paired contrasts: {len(contrasts)}")
    print(f"report: {OUT / 'analysis_report.md'}")


if __name__ == "__main__":
    main()
