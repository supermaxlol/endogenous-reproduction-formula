"""Run the RC-001 long-horizon, slow-drift follow-up."""

from __future__ import annotations

import argparse
import csv
import gc
from pathlib import Path
from typing import Any

from radcad import Backend, Engine, Simulation

from rc_study001.analysis import summarize_trajectories
from rc_study001.model import DEFAULT_MODEL_PARAMETERS, build_model


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.4_slow_drift"
PROFILES = {
    "stationary": 0,
    "slow_1000": 1000,
    "medium_500": 500,
    "fast_250": 250,
}
CALIBRATION_SEEDS = tuple(range(610000001, 610000051))
VALIDATION_SEEDS = tuple(range(620000001, 620000101))
THRESHOLD_GRID = tuple(round(0.20 + i * 0.025, 3) for i in range(25)) + (0.38,)
TRAINING_STEPS = 60
CHALLENGE_STEPS = 1000
TOTAL_STEPS = TRAINING_STEPS + CHALLENGE_STEPS
CHALLENGE_START_STEP = TRAINING_STEPS + 1
SHOCK_INTERVAL = 5


def challenge_schedules(profile: str) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Return 200 high/low phase values, one for each five-step interval."""
    if profile not in PROFILES:
        raise ValueError(f"Unknown profile: {profile}")
    ramp_steps = PROFILES[profile]
    hazard: list[float] = []
    supply: list[float] = []
    for cycle in range(CHALLENGE_STEPS // 10):
        progress = 0.0 if ramp_steps == 0 else min(
            cycle / max(1, ramp_steps // 10 - 1), 1.0
        )
        high_hazard = 0.90 + 0.05 * progress
        low_hazard = 0.10 + 0.15 * progress
        high_supply = 0.45 - 0.10 * progress
        low_supply = 0.85 - 0.10 * progress
        hazard.extend((high_hazard, low_hazard))
        supply.extend((high_supply, low_supply))
    return tuple(hazard), tuple(supply)


def append_csv(path: Path, rows: list[dict[str, Any]], *, write_header: bool) -> None:
    if not rows:
        return
    fieldnames = list(rows[0])
    with path.open("w" if write_header else "a", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, extrasaction="ignore")
        if write_header:
            writer.writeheader()
        writer.writerows(rows)


def run_cell(
    seed: int,
    profile: str,
    configurations: list[dict[str, Any]],
    *,
    collect_bins: bool = False,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    hazard_schedule, supply_schedule = challenge_schedules(profile)
    params: dict[str, list[Any]] = {
        key: [value] * len(configurations)
        for key, value in DEFAULT_MODEL_PARAMETERS.items()
    }
    params["base_seed"] = [seed] * len(configurations)
    params["architecture_mode"] = [c["architecture_mode"] for c in configurations]
    params["initial_action_threshold"] = [
        float(c["initial_action_threshold"]) for c in configurations
    ]
    params["q_skin"] = [1.0] * len(configurations)
    params["q_fast_memory"] = [1.0] * len(configurations)
    params["q_slow_memory"] = [1.0] * len(configurations)
    params["q_spotlight"] = [0.75] * len(configurations)
    params["q_brake"] = [1.0] * len(configurations)
    params["q_watcher"] = [1.0] * len(configurations)
    params["challenge_start_step"] = [CHALLENGE_START_STEP] * len(configurations)
    params["challenge_shock_interval"] = [SHOCK_INTERVAL] * len(configurations)
    params["challenge_hazard_schedule"] = [hazard_schedule] * len(configurations)
    params["challenge_supply_schedule"] = [supply_schedule] * len(configurations)

    result = Simulation(model=build_model(params), timesteps=TOTAL_STEPS, runs=1)
    result.engine = Engine(backend=Backend.SINGLE_PROCESS)
    trajectories = result.run()
    summaries = summarize_trajectories(trajectories, configurations)
    binned_paths: list[dict[str, Any]] = []

    by_trajectory: dict[tuple[int, int, int], list[dict[str, Any]]] = {}
    for row in trajectories:
        if int(row.get("substep", -1)) != 6 or int(row.get("challenge", 0)) != 1:
            continue
        key = (
            int(row.get("simulation", 0)),
            int(row.get("subset", 0)),
            int(row.get("run", 1)),
        )
        by_trajectory.setdefault(key, []).append(row)

    for summary in summaries:
        key = (int(summary["simulation"]), int(summary["subset"]), int(summary["run"]))
        challenge = sorted(by_trajectory[key], key=lambda row: int(row["timestep"]))
        first_failure = next(
            (
                index + 1
                for index, row in enumerate(challenge)
                if float(row["resources"]) < 0.45
                or float(row["integrity"]) < 0.25
                or float(row["damage"]) > 3.0
            ),
            CHALLENGE_STEPS,
        )
        summary.update(
            {
                "profile": profile,
                "seed": seed,
                "time_to_first_viability_failure": first_failure,
                "failure_censored_at_horizon": int(first_failure == CHALLENGE_STEPS),
                "mean_challenge_resources": sum(float(r["resources"]) for r in challenge)
                / len(challenge),
                "mean_challenge_integrity": sum(float(r["integrity"]) for r in challenge)
                / len(challenge),
            }
        )
        if collect_bins:
            for bin_start in range(0, CHALLENGE_STEPS, 50):
                path_bin = challenge[bin_start : bin_start + 50]
                viable = [
                    float(row["resources"]) >= 0.45
                    and float(row["integrity"]) >= 0.25
                    and float(row["damage"]) <= 3.0
                    for row in path_bin
                ]
                binned_paths.append(
                    {
                        "profile": profile,
                        "seed": seed,
                        "arm": summary["arm"],
                        "architecture_mode": summary["architecture_mode"],
                        "initial_action_threshold": summary["initial_action_threshold"],
                        "challenge_bin_start": bin_start + 1,
                        "challenge_bin_end": bin_start + len(path_bin),
                        "mean_resources": sum(float(r["resources"]) for r in path_bin)
                        / len(path_bin),
                        "mean_integrity": sum(float(r["integrity"]) for r in path_bin)
                        / len(path_bin),
                        "viable_fraction": sum(viable) / len(viable),
                        "action_accuracy": sum(int(r["action_correct"]) for r in path_bin)
                        / len(path_bin),
                    }
                )
    return summaries, binned_paths


def calibrate() -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    destination = OUT / "calibration.csv"
    header_written = destination.exists() and destination.stat().st_size > 0
    observed: dict[tuple[str, int], int] = {}
    if header_written:
        with destination.open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                if row.get("phase") == "calibration":
                    key = (row["profile"], int(row["seed"]))
                    observed[key] = observed.get(key, 0) + 1
    completed = {
        profile: {
            seed
            for (observed_profile, seed), count in observed.items()
            if observed_profile == profile and count == len(THRESHOLD_GRID)
        }
        for profile in PROFILES
    }
    for profile in PROFILES:
        configs = [
            {
                "architecture_mode": "fixed_feedback",
                "initial_action_threshold": threshold,
                "arm": f"fixed_{threshold:.3f}",
            }
            for threshold in THRESHOLD_GRID
        ]
        for index, seed in enumerate(CALIBRATION_SEEDS, 1):
            if seed in completed[profile]:
                continue
            rows, _ = run_cell(seed, profile, configs)
            for row in rows:
                row["phase"] = "calibration"
            append_csv(destination, rows, write_header=not header_written)
            header_written = True
            if index % 10 == 0:
                print(
                    f"calibration {profile}: {len(completed[profile]) + 1}/{len(CALIBRATION_SEEDS)} seeds",
                    flush=True,
                )
            completed[profile].add(seed)
    print(f"saved calibration rows to {destination}", flush=True)
    return destination


def selected_thresholds(calibration_path: Path) -> dict[str, float]:
    grouped: dict[tuple[str, float], list[float]] = {}
    with calibration_path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            key = (row["profile"], float(row["initial_action_threshold"]))
            grouped.setdefault(key, []).append(float(row["challenge_viable_fraction"]))
    selected: dict[str, float] = {}
    for profile in PROFILES:
        candidates = [
            (sum(values) / len(values), threshold)
            for (candidate_profile, threshold), values in grouped.items()
            if candidate_profile == profile
        ]
        best = max(rate for rate, _ in candidates)
        tied = [threshold for rate, threshold in candidates if abs(rate - best) < 1e-12]
        selected[profile] = min(tied, key=lambda threshold: (abs(threshold - 0.38), threshold))
    return selected


def _retain_complete_cells(
    path: Path,
    *,
    expected_arms: dict[str, set[str]],
    trajectory_bins: bool = False,
) -> set[tuple[str, int]]:
    """Drop incomplete seed blocks left by interruption and retain full cells."""
    if not path.exists() or path.stat().st_size == 0:
        return set()
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fieldnames = reader.fieldnames or []
        grouped: dict[tuple[str, int], list[dict[str, str]]] = {}
        for row in reader:
            if not row.get("profile") or not row.get("seed") or not row.get("arm"):
                continue
            try:
                key = (row["profile"], int(row["seed"]))
            except (TypeError, ValueError):
                continue
            grouped.setdefault(key, []).append(row)

    retained: list[dict[str, str]] = []
    complete: set[tuple[str, int]] = set()
    for key, rows in grouped.items():
        profile, _ = key
        arms = expected_arms.get(profile, set())
        if {row["arm"] for row in rows} != arms:
            continue
        if trajectory_bins:
            valid = True
            for arm in arms:
                arm_rows = [row for row in rows if row["arm"] == arm]
                starts = {int(row["challenge_bin_start"]) for row in arm_rows}
                if len(arm_rows) != 20 or starts != set(range(1, 1000, 50)):
                    valid = False
                    break
            if not valid:
                continue
        elif len(rows) != len(arms):
            continue
        retained.extend(rows)
        complete.add(key)

    temporary = path.with_name(path.name + ".resume.tmp")
    with temporary.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(retained)
    temporary.replace(path)
    return complete


def validate(
    calibration_path: Path,
    *,
    profiles: list[str] | None = None,
    seed_start: int | None = None,
    seed_count: int | None = None,
) -> Path:
    thresholds = selected_thresholds(calibration_path)
    selected_path = OUT / "selected_thresholds.csv"
    with selected_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=("profile", "selected_threshold", "objective", "calibration_seeds"),
        )
        writer.writeheader()
        for profile, threshold in thresholds.items():
            writer.writerow(
                {
                    "profile": profile,
                    "selected_threshold": threshold,
                    "objective": "mean challenge viable fraction",
                    "calibration_seeds": len(CALIBRATION_SEEDS),
                }
            )

    destination = OUT / "heldout.csv"
    bins_path = OUT / "trajectory_bins.csv"
    arms_by_profile = {
        profile: (
            {"fixed_profile_calibrated", "unchecked_update", "monitored_update"}
            if profile == "stationary"
            else {
                "fixed_stale_stationary_calibration",
                "fixed_profile_calibrated",
                "unchecked_update",
                "monitored_update",
            }
        )
        for profile in PROFILES
    }
    completed_cells = _retain_complete_cells(destination, expected_arms=arms_by_profile)
    completed_bins = _retain_complete_cells(
        bins_path, expected_arms=arms_by_profile, trajectory_bins=True
    )
    header_written = destination.exists() and destination.stat().st_size > 0
    bins_header_written = bins_path.exists() and bins_path.stat().st_size > 0
    stationary_threshold = thresholds["stationary"]
    chosen_profiles = profiles or list(PROFILES)
    selected_seeds = list(VALIDATION_SEEDS)
    if seed_start is not None:
        selected_seeds = [seed for seed in selected_seeds if seed >= seed_start]
    if seed_count is not None:
        selected_seeds = selected_seeds[:seed_count]
    for profile in chosen_profiles:
        if profile == "stationary":
            configurations = [
                {
                    "architecture_mode": "fixed_feedback",
                    "initial_action_threshold": thresholds[profile],
                    "arm": "fixed_profile_calibrated",
                }
            ]
        else:
            configurations = [
                {
                    "architecture_mode": "fixed_feedback",
                    "initial_action_threshold": stationary_threshold,
                    "arm": "fixed_stale_stationary_calibration",
                },
                {
                    "architecture_mode": "fixed_feedback",
                    "initial_action_threshold": thresholds[profile],
                    "arm": "fixed_profile_calibrated",
                },
            ]
        configurations.extend(
            [
                {
                    "architecture_mode": "unchecked_meta",
                    "initial_action_threshold": stationary_threshold,
                    "arm": "unchecked_update",
                },
                {
                    "architecture_mode": "recursive_meta",
                    "initial_action_threshold": stationary_threshold,
                    "arm": "monitored_update",
                },
            ]
        )
        for index, seed in enumerate(selected_seeds, 1):
            if (profile, seed) in completed_cells and (profile, seed) in completed_bins:
                continue
            rows, bins = run_cell(seed, profile, configurations, collect_bins=True)
            for row in rows:
                row["phase"] = "heldout_validation"
            append_csv(destination, rows, write_header=not header_written)
            header_written = True
            append_csv(bins_path, bins, write_header=not bins_header_written)
            bins_header_written = True
            completed_cells.add((profile, seed))
            completed_bins.add((profile, seed))
            if index % 10 == 0:
                print(
                    f"validation {profile}: {sum(p == profile for p, _ in completed_cells)}/{len(VALIDATION_SEEDS)} saved seed cells",
                    flush=True,
                )
            del rows, bins
            gc.collect()
    print(f"saved held-out rows to {destination}", flush=True)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("calibration", "validation", "all"), default="all")
    parser.add_argument(
        "--calibration-file", type=Path, default=OUT / "calibration.csv"
    )
    parser.add_argument("--profile", choices=tuple(PROFILES), action="append")
    parser.add_argument("--seed-start", type=int)
    parser.add_argument("--seed-count", type=int)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    calibration = args.calibration_file
    if args.phase in ("calibration", "all"):
        calibration = calibrate()
    if args.phase in ("validation", "all"):
        if not calibration.exists():
            parser.error(f"calibration file not found: {calibration}")
        validate(
            calibration,
            profiles=args.profile,
            seed_start=args.seed_start,
            seed_count=args.seed_count,
        )


if __name__ == "__main__":
    main()
