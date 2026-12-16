"""Analyze the held-out fixed-threshold range (v1.7).

Reports the fixed-rule response curve, the viability band, calibration-to-held-out
rank agreement, and the paired contrast against monitored updating at the
calibration-selected start. All rates are simulation outcomes on fresh seeds.
"""

from __future__ import annotations

import argparse
import csv
import random
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results/validation/v1.7_threshold_range"
CALIBRATION = ROOT / "results/validation/v1.1_review_response/calibration_threshold_grid.csv"
OUT = DATA / "analysis"
INTERVALS = (2, 5, 10)
BOOTSTRAP_DRAWS = 10000
BOOTSTRAP_SEED = 20261121


def load(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def mean(values: list[float]) -> float:
    return statistics.mean(values) if values else float("nan")


def percentile(sorted_values: list[float], q: float) -> float:
    index = min(len(sorted_values) - 1, max(0, int(q * len(sorted_values))))
    return sorted_values[index]


def paired_bootstrap(diffs: list[float]) -> tuple[float, float]:
    rng = random.Random(BOOTSTRAP_SEED)
    draws = []
    for _ in range(BOOTSTRAP_DRAWS):
        draws.append(mean([diffs[rng.randrange(len(diffs))] for _ in diffs]))
    draws.sort()
    return percentile(draws, 0.025), percentile(draws, 0.975)


def ranks(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        average = (i + j) / 2 + 1
        for k in range(i, j + 1):
            out[order[k]] = average
        i = j + 1
    return out


def pearson(x: list[float], y: list[float]) -> float:
    mx, my = mean(x), mean(y)
    numerator = sum((a - mx) * (b - my) for a, b in zip(x, y))
    denominator = (
        sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)
    ) ** 0.5
    return numerator / denominator if denominator else float("nan")


def band(thresholds: list[float], successes: dict[float, float], floor: float = 0.0) -> tuple[float, float]:
    """Contiguous threshold range that retains success at or above `floor`."""
    eligible = sorted(t for t in thresholds if successes[t] >= floor)
    if not eligible:
        return float("nan"), float("nan")
    return eligible[0], eligible[-1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize the v1.7 threshold range.")
    parser.add_argument(
        "--input",
        type=Path,
        default=DATA / "heldout_threshold_range.csv",
        help="held-out trajectory CSV",
    )
    args = parser.parse_args()

    rows = load(args.input)
    grouped: dict[tuple[int, str, float], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        key = (
            int(row["challenge_shock_interval"]),
            row["architecture_mode"],
            float(row["initial_action_threshold"]),
        )
        grouped[key].append(row)

    OUT.mkdir(parents=True, exist_ok=True)

    def summarize(items: list[dict[str, str]]) -> dict[str, float]:
        return {
            "trajectories": float(len(items)),
            "success_rate": mean([float(r["maintenance_success"]) for r in items]),
            "survival_rate": mean([float(r["challenge_survival"]) for r in items]),
            "accuracy": mean([float(r["challenge_action_accuracy"]) for r in items]),
            "viable_fraction": mean([float(r["challenge_viable_fraction"]) for r in items]),
            "min_integrity": mean([float(r["challenge_minimum_integrity"]) for r in items]),
        }

    curve_rows: list[dict[str, Any]] = []
    calibration = load(CALIBRATION)
    calibration_grouped: dict[tuple[int, float], list[float]] = defaultdict(list)
    for row in calibration:
        calibration_grouped[
            (int(row["challenge_shock_interval"]), float(row["initial_action_threshold"]))
        ].append(float(row["maintenance_success"]))

    band_rows: list[dict[str, Any]] = []
    agreement_rows: list[dict[str, Any]] = []

    for interval in INTERVALS:
        thresholds = sorted(
            t for (i, mode, t) in grouped if i == interval and mode == "fixed_feedback"
        )
        successes: dict[float, float] = {}
        for threshold in thresholds:
            stats = summarize(grouped[(interval, "fixed_feedback", threshold)])
            stats.update(challenge_shock_interval=interval, initial_action_threshold=threshold)
            curve_rows.append(stats)
            successes[threshold] = stats["success_rate"]

        best = max(successes.values())
        best_thresholds = [t for t, s in successes.items() if abs(s - best) < 1e-12]
        low, high = band(thresholds, successes, floor=1e-9)
        low95, high95 = band(thresholds, successes, floor=0.95)
        low_full, high_full = band(thresholds, successes, floor=1.0 - 1e-12)

        monitored = summarize(grouped[(interval, "recursive_meta", 0.38)])
        unchecked = summarize(grouped[(interval, "unchecked_meta", 0.38)])
        fixed_038 = summarize(grouped[(interval, "fixed_feedback", 0.38)])

        fixed_by_seed = {
            int(r["base_seed"]): float(r["maintenance_success"])
            for r in grouped[(interval, "fixed_feedback", 0.38)]
        }
        monitored_by_seed = {
            int(r["base_seed"]): float(r["maintenance_success"])
            for r in grouped[(interval, "recursive_meta", 0.38)]
        }
        shared = sorted(fixed_by_seed.keys() & monitored_by_seed.keys())
        diffs = [fixed_by_seed[s] - monitored_by_seed[s] for s in shared]
        low_ci, high_ci = paired_bootstrap(diffs)

        band_rows.append(
            {
                "challenge_shock_interval": interval,
                "n_thresholds": len(thresholds),
                "best_success_rate": best,
                "best_thresholds": " ".join(f"{t:.3f}" for t in best_thresholds),
                "median_fixed_success_rate": statistics.median(successes.values()),
                "successful_band_low": low,
                "successful_band_high": high,
                "full_success_band_low": low_full,
                "full_success_band_high": high_full,
                "band95_low": low95,
                "band95_high": high95,
                "n_thresholds_with_any_success": sum(
                    1 for s in successes.values() if s > 0
                ),
                "fixed_038_success": fixed_038["success_rate"],
                "fixed_038_survival": fixed_038["survival_rate"],
                "fixed_038_accuracy": fixed_038["accuracy"],
                "monitored_success": monitored["success_rate"],
                "monitored_survival": monitored["survival_rate"],
                "monitored_accuracy": monitored["accuracy"],
                "unchecked_success": unchecked["success_rate"],
                "paired_difference": mean(diffs),
                "paired_ci_low": low_ci,
                "paired_ci_high": high_ci,
                "seeds_paired": len(shared),
            }
        )

        common = sorted(
            {t for (i, t) in calibration_grouped if i == interval} & set(thresholds)
        )
        calibration_means = [mean(calibration_grouped[(interval, t)]) for t in common]
        heldout_means = [successes[t] for t in common]
        agreement_rows.append(
            {
                "challenge_shock_interval": interval,
                "n_thresholds_compared": len(common),
                "spearman_calibration_heldout": pearson(
                    ranks(calibration_means), ranks(heldout_means)
                ),
                "pearson_calibration_heldout": pearson(calibration_means, heldout_means),
            }
        )

    def write(path: Path, records: list[dict[str, Any]]) -> None:
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        print(f"wrote {path}")

    write(OUT / "threshold_curve.csv", curve_rows)
    write(OUT / "band_summary.csv", band_rows)
    write(OUT / "calibration_agreement.csv", agreement_rows)

    print()
    print("| Interval | Best fixed | Median fixed | Any-success band | 0.38 | Monitored | Fixed−monitored [95%] | Spearman |")
    print("|---:|---:|---:|---|---:|---:|---|---:|")
    for band_row, agreement in zip(band_rows, agreement_rows):
        print(
            "| {interval} | {best:.3f} at {best_t} | {median:.3f} | "
            "{low:.3f}–{high:.3f} | {f38:.3f} | {mon:.3f} | "
            "{diff:+.3f} [{lo:+.3f}, {hi:+.3f}] | {rho:+.3f} |".format(
                interval=band_row["challenge_shock_interval"],
                best=band_row["best_success_rate"],
                best_t=band_row["best_thresholds"],
                median=band_row["median_fixed_success_rate"],
                low=band_row["successful_band_low"],
                high=band_row["successful_band_high"],
                f38=band_row["fixed_038_success"],
                mon=band_row["monitored_success"],
                diff=band_row["paired_difference"],
                lo=band_row["paired_ci_low"],
                hi=band_row["paired_ci_high"],
                rho=agreement["spearman_calibration_heldout"],
            )
        )


if __name__ == "__main__":
    main()
