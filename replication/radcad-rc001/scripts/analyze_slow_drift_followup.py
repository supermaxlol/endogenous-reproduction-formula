"""Summarize the held-out RC-001 slow-drift experiment."""

from __future__ import annotations

import csv
import random
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.4_slow_drift"
BOOTSTRAP_REPS = 20_000
BOOTSTRAP_SEED = 20261118
METRICS = (
    "challenge_viable_fraction",
    "time_to_first_viability_failure",
    "challenge_action_accuracy",
    "challenge_survival",
    "maintenance_success",
    "mean_challenge_resources",
    "mean_challenge_integrity",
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


def cell_summaries(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[(row["profile"], row["arm"])].append(row)
    output: list[dict[str, Any]] = []
    for (profile, arm), cell in sorted(grouped.items()):
        item: dict[str, Any] = {"profile": profile, "arm": arm, "n_seed_clusters": len(cell)}
        for metric in METRICS:
            item[f"mean_{metric}"] = mean(float(row[metric]) for row in cell)
        item["full_challenge_survivors"] = sum(int(row["challenge_survival"]) for row in cell)
        item["maintenance_successes"] = sum(int(row["maintenance_success"]) for row in cell)
        item["mean_final_action_threshold"] = mean(
            float(row["final_action_threshold"]) for row in cell
        )
        output.append(item)
    return output


def _paired_differences(
    rows: list[dict[str, Any]], profile: str, candidate: str, reference: str, metric: str
) -> list[float]:
    cells: dict[str, dict[str, float]] = defaultdict(dict)
    for row in rows:
        if row["profile"] == profile and row["arm"] in (candidate, reference):
            cells[row["seed"]][row["arm"]] = float(row[metric])
    return [
        values[candidate] - values[reference]
        for _, values in sorted(cells.items())
        if candidate in values and reference in values
    ]


def bootstrap_interval(values: list[float], rng: random.Random) -> tuple[float, float, float]:
    estimate = mean(values)
    samples = []
    n = len(values)
    for _ in range(BOOTSTRAP_REPS):
        samples.append(mean(values[rng.randrange(n)] for _ in range(n)))
    samples.sort()
    low = samples[int(0.025 * BOOTSTRAP_REPS)]
    high = samples[int(0.975 * BOOTSTRAP_REPS)]
    return estimate, low, high


def paired_contrasts(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    profiles = sorted({row["profile"] for row in rows})
    contrasts: list[dict[str, Any]] = []
    rng = random.Random(BOOTSTRAP_SEED)
    for profile in profiles:
        if profile == "stationary":
            references = ["fixed_profile_calibrated"]
        else:
            references = [
                "fixed_stale_stationary_calibration",
                "fixed_profile_calibrated",
            ]
        for candidate in ("unchecked_update", "monitored_update"):
            for reference in references:
                for metric in METRICS:
                    differences = _paired_differences(
                        rows, profile, candidate, reference, metric
                    )
                    if not differences:
                        continue
                    estimate, low, high = bootstrap_interval(differences, rng)
                    contrasts.append(
                        {
                            "profile": profile,
                            "candidate": candidate,
                            "reference": reference,
                            "metric": metric,
                            "n_seed_clusters": len(differences),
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
    cells: list[dict[str, Any]],
    contrasts: list[dict[str, Any]],
) -> str:
    profiles = ["stationary", "slow_1000", "medium_500", "fast_250"]
    selected = {
        row["profile"]: float(row["selected_threshold"])
        for row in read_rows(OUT / "selected_thresholds.csv")
    }
    calibration_cells: dict[tuple[str, float], list[float]] = defaultdict(list)
    for row in calibration:
        calibration_cells[(row["profile"], float(row["initial_action_threshold"]))].append(
            float(row["challenge_viable_fraction"])
        )
    tied_counts: dict[str, int] = {}
    for profile in profiles:
        rates = {
            threshold: mean(values)
            for (candidate_profile, threshold), values in calibration_cells.items()
            if candidate_profile == profile
        }
        best_rate = max(rates.values())
        tied_counts[profile] = sum(abs(rate - best_rate) < 1e-12 for rate in rates.values())
    lines = [
        "# RC-001 slow-drift follow-up: held-out results",
        "",
        "**Status:** exploratory, model-specific simulation; the plan was recorded before runs but was not publicly preregistered. No results establish biological death or universal necessity of adaptation.",
        "",
        "## Design and completion",
        "",
        f"Calibration rows: {len(calibration):,} ({len({r['seed'] for r in calibration})} seed clusters per profile, 26 fixed thresholds).",
        f"Held-out rows: {len(heldout):,} ({len({r['seed'] for r in heldout})} seed clusters per profile/arm cell where present).",
        "Each held-out seed shares exogenous disturbance streams across controller arms. The 1,000-step challenge follows the existing 60-step training phase. Drift profiles have the same endpoint and differ in how quickly they reach it.",
        "",
        "## Calibration-selected fixed thresholds",
        "",
        "Threshold selection maximized mean challenge viable fraction in the calibration seeds. Ties were broken by distance to 0.38, then by lower threshold.",
        "",
        "| Profile | Selected fixed threshold | Thresholds tied at top score |",
        "|---|---:|---:|",
    ]
    for profile in profiles:
        lines.append(
            f"| {profile} | {selected[profile]:.3f} | {tied_counts[profile]} |"
        )

    lines.extend(
        [
            "",
            "## Held-out cell means",
            "",
            "`Viable fraction` is the share of challenge steps above the model's resource, integrity, and damage limits. Time to first failure is restricted to 1,000 steps; trajectories without a failure are censored at the horizon.",
            "",
            "| Profile | Controller | n | Viable fraction | First-failure steps | Action accuracy | Full-challenge survival | Maintenance success | Mean resources | Mean integrity |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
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
            f"{row['mean_mean_challenge_integrity']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## Paired primary-outcome contrasts",
            "",
            "Differences are candidate minus reference; positive values favor the candidate. Intervals resample the 100 seed clusters, not individual timesteps. These are descriptive paired intervals; no confirmatory p-values are reported.",
            "",
            "| Profile | Candidate | Reference | Viable-fraction difference | Cluster-bootstrap 95% interval |",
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
            "## Interpretation limits",
            "",
            "Threshold selection was nonunique: 10, 8, 4, and 3 candidate values tied at the maximum calibration viable fraction for the stationary, slow, medium, and fast profiles, respectively. The tie-break selected 0.38 in each profile.",
            "",
            "Across all three drift profiles, the calibrated and stale fixed rules each achieved 100/100 full-challenge survival and a mean viable fraction of 1.000. Both tested updating modes achieved 0/100 full-challenge survival in each profile. Relative to fixed feedback, the paired viable-fraction differences were -0.153 (95% cluster interval [-0.156, -0.150]) for monitored updating and -0.317 [-0.326, -0.308] for unchecked updating under slow drift; -0.511 [-0.513, -0.509] and -0.614 [-0.620, -0.608] under medium drift; and -0.696 [-0.698, -0.695] and -0.769 [-0.773, -0.765] under fast drift. These are outcomes of the specified controller rules, not evidence that adaptive controllers generally fail.",
            "",
            "This experiment did not demonstrate calibration expiration. The calibration-selected threshold remained 0.38 in every profile, and the task's action target remained fixed at 0.50, so the controller's decision mapping did not become obsolete. Mean challenge supply ranged from 0.563 to 0.600, above base maintenance of 0.36; fixed controllers' mean minimum challenge resources were 9.796, far above the 0.45 viability floor. The model has no upper resource-storage cap or reserve decay, allowing resources to accumulate. The tested drift therefore did not exhaust the fixed rule's reserves.",
            "",
            "A stronger test of calibration expiry would need a changing action-performance mapping and resource storage/decay constrained by the intended domain. This run cannot support a universal claim that non-adapting systems inevitably die, nor does it disprove that claim outside these model assumptions. The controller equations, resource costs, action evaluator, and viability proxies remain hand-specified.",
            "",
            "Full run-level results, calibration data, 50-step trajectory bins, paired contrasts, and the pre-run plan are included alongside this report.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    calibration = read_rows(OUT / "calibration.csv")
    heldout = read_rows(OUT / "heldout.csv")
    cells = cell_summaries(heldout)
    contrasts = paired_contrasts(heldout)
    write_rows(OUT / "cell_summary.csv", cells)
    write_rows(OUT / "paired_contrasts.csv", contrasts)
    (OUT / "analysis_report.md").write_text(
        render_report(calibration, heldout, cells, contrasts), encoding="utf-8"
    )
    print(f"calibration rows: {len(calibration)}")
    print(f"held-out rows: {len(heldout)}")
    print(f"cell summaries: {len(cells)}")
    print(f"paired contrasts: {len(contrasts)}")
    print(f"report: {OUT / 'analysis_report.md'}")


if __name__ == "__main__":
    main()
