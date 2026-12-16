"""Run the 5,000-step RC-001 moving-task and bounded-reserve experiment."""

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
OUT = ROOT / "results/validation/v1.5_strong_drift"
PROFILES = ("initial_stationary", "strong_drift")
CALIBRATION_SEEDS = tuple(range(630000001, 630000051))
VALIDATION_SEEDS = tuple(range(640000001, 640000101))
THRESHOLD_GRID = tuple(round(0.20 + i * 0.025, 3) for i in range(25)) + (0.38,)
TRAINING_STEPS = 60
CHALLENGE_STEPS = 5000
TOTAL_STEPS = TRAINING_STEPS + CHALLENGE_STEPS
CHALLENGE_START_STEP = TRAINING_STEPS + 1
SHOCK_INTERVAL = 5
RESOURCE_CAPACITY = 10.0
RESOURCE_DECAY_RATE = 0.001


def challenge_schedules(profile: str) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Make 1,000 five-step phases, alternating high and low conditions."""
    if profile not in PROFILES:
        raise ValueError(f"Unknown profile: {profile}")
    drifting = profile == "strong_drift"
    hazard: list[float] = []
    supply: list[float] = []
    cycles = CHALLENGE_STEPS // (2 * SHOCK_INTERVAL)
    for cycle in range(cycles):
        progress = cycle / max(1, cycles - 1) if drifting else 0.0
        high_hazard = 0.65 + 0.20 * progress
        low_hazard = 0.45 + 0.20 * progress
        high_supply = 0.45 - 0.15 * progress
        low_supply = 0.85 - 0.15 * progress
        hazard.extend((high_hazard, low_hazard))
        supply.extend((high_supply, low_supply))
    return tuple(hazard), tuple(supply)


def append_csv(path: Path, rows: list[dict[str, Any]], *, write_header: bool) -> None:
    if not rows:
        return
    with path.open("w" if write_header else "a", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), extrasaction="ignore")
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
    drifting = profile == "strong_drift"
    target_end = 0.70 if drifting else 0.50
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
    params["challenge_action_hazard_threshold_end"] = [target_end] * len(configurations)
    params["challenge_action_hazard_drift_steps"] = [
        CHALLENGE_STEPS if drifting else 0
    ] * len(configurations)
    params["resource_capacity"] = [RESOURCE_CAPACITY] * len(configurations)
    params["resource_decay_rate"] = [RESOURCE_DECAY_RATE] * len(configurations)

    simulation = Simulation(model=build_model(params), timesteps=TOTAL_STEPS, runs=1)
    simulation.engine = Engine(backend=Backend.SINGLE_PROCESS)
    trajectories = simulation.run()
    summaries = summarize_trajectories(trajectories, configurations)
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

    path_bins: list[dict[str, Any]] = []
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
                "mean_task_boundary": sum(
                    float(r["action_hazard_threshold"]) for r in challenge
                )
                / len(challenge),
                "final_task_boundary": float(challenge[-1]["action_hazard_threshold"]),
                "resource_capacity": RESOURCE_CAPACITY,
                "resource_decay_rate": RESOURCE_DECAY_RATE,
            }
        )
        if collect_bins:
            for start in range(0, CHALLENGE_STEPS, 100):
                path_bin = challenge[start : start + 100]
                viable = [
                    float(r["resources"]) >= 0.45
                    and float(r["integrity"]) >= 0.25
                    and float(r["damage"]) <= 3.0
                    for r in path_bin
                ]
                path_bins.append(
                    {
                        "profile": profile,
                        "seed": seed,
                        "arm": summary["arm"],
                        "architecture_mode": summary["architecture_mode"],
                        "initial_action_threshold": summary["initial_action_threshold"],
                        "challenge_bin_start": start + 1,
                        "challenge_bin_end": start + len(path_bin),
                        "mean_hazard": sum(float(r["hazard"]) for r in path_bin)
                        / len(path_bin),
                        "mean_supply": sum(float(r["supply"]) for r in path_bin)
                        / len(path_bin),
                        "mean_resources": sum(float(r["resources"]) for r in path_bin)
                        / len(path_bin),
                        "mean_integrity": sum(float(r["integrity"]) for r in path_bin)
                        / len(path_bin),
                        "mean_task_boundary": sum(
                            float(r["action_hazard_threshold"]) for r in path_bin
                        )
                        / len(path_bin),
                        "viable_fraction": sum(viable) / len(viable),
                        "action_accuracy": sum(int(r["action_correct"]) for r in path_bin)
                        / len(path_bin),
                    }
                )
    return summaries, path_bins


def calibrate(
    profiles: list[str] | None = None,
    *,
    seed_start: int | None = None,
    seed_count: int | None = None,
) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    destination = OUT / "calibration.csv"
    observed: dict[tuple[str, int], set[float]] = {}
    header_written = destination.exists() and destination.stat().st_size > 0
    if header_written:
        with destination.open(newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                if row.get("phase") == "calibration":
                    key = (row["profile"], int(row["seed"]))
                    observed.setdefault(key, set()).add(float(row["initial_action_threshold"]))
    chosen_profiles = profiles or list(PROFILES)
    seeds = list(CALIBRATION_SEEDS)
    if seed_start is not None:
        seeds = [seed for seed in seeds if seed >= seed_start]
    if seed_count is not None:
        seeds = seeds[:seed_count]
    for profile in chosen_profiles:
        for seed_index, seed in enumerate(seeds, 1):
            done = observed.get((profile, seed), set())
            pending = [t for t in THRESHOLD_GRID if t not in done]
            for offset in range(0, len(pending), 5):
                thresholds = pending[offset : offset + 5]
                configs = [
                    {
                        "architecture_mode": "fixed_feedback",
                        "initial_action_threshold": threshold,
                        "arm": f"fixed_{threshold:.3f}",
                    }
                    for threshold in thresholds
                ]
                rows, _ = run_cell(seed, profile, configs)
                for row in rows:
                    row["phase"] = "calibration"
                append_csv(destination, rows, write_header=not header_written)
                header_written = True
                del rows
                gc.collect()
            if seed_index % 10 == 0:
                print(
                    f"calibration {profile}: {seed_index}/{len(seeds)} seeds in this batch",
                    flush=True,
                )
    print(f"saved calibration rows to {destination}", flush=True)
    return destination


def selected_thresholds(path: Path) -> dict[str, float]:
    grouped: dict[tuple[str, float], list[float]] = {}
    with path.open(newline="", encoding="utf-8") as stream:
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
        selected[profile] = min(tied, key=lambda t: (abs(t - 0.38), t))
    return selected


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

    arms_by_profile = {
        profile: (
            {"fixed_profile_calibrated", "unchecked_update", "monitored_update"}
            if profile == "initial_stationary"
            else {
                "fixed_stale_stationary_calibration",
                "fixed_profile_calibrated",
                "unchecked_update",
                "monitored_update",
            }
        )
        for profile in PROFILES
    }
    heldout_path = OUT / "heldout.csv"
    bins_path = OUT / "trajectory_bins.csv"
    heldout_done = _retain_complete_cells(heldout_path, arms_by_profile)
    bins_done = _retain_complete_cells(bins_path, arms_by_profile, bins=True)
    heldout_header = heldout_path.exists() and heldout_path.stat().st_size > 0
    bins_header = bins_path.exists() and bins_path.stat().st_size > 0
    chosen_profiles = profiles or list(PROFILES)
    seeds = list(VALIDATION_SEEDS)
    if seed_start is not None:
        seeds = [s for s in seeds if s >= seed_start]
    if seed_count is not None:
        seeds = seeds[:seed_count]

    for profile in chosen_profiles:
        initial = thresholds["initial_stationary"]
        if profile == "initial_stationary":
            configs = [
                {
                    "architecture_mode": "fixed_feedback",
                    "initial_action_threshold": thresholds[profile],
                    "arm": "fixed_profile_calibrated",
                }
            ]
        else:
            configs = [
                {
                    "architecture_mode": "fixed_feedback",
                    "initial_action_threshold": initial,
                    "arm": "fixed_stale_stationary_calibration",
                },
                {
                    "architecture_mode": "fixed_feedback",
                    "initial_action_threshold": thresholds[profile],
                    "arm": "fixed_profile_calibrated",
                },
            ]
        configs.extend(
            [
                {
                    "architecture_mode": "unchecked_meta",
                    "initial_action_threshold": initial,
                    "arm": "unchecked_update",
                },
                {
                    "architecture_mode": "recursive_meta",
                    "initial_action_threshold": initial,
                    "arm": "monitored_update",
                },
            ]
        )
        for index, seed in enumerate(seeds, 1):
            if (profile, seed) in heldout_done and (profile, seed) in bins_done:
                continue
            rows, bins = run_cell(seed, profile, configs, collect_bins=True)
            for row in rows:
                row["phase"] = "heldout_validation"
            append_csv(heldout_path, rows, write_header=not heldout_header)
            append_csv(bins_path, bins, write_header=not bins_header)
            heldout_header = bins_header = True
            heldout_done.add((profile, seed))
            bins_done.add((profile, seed))
            if index % 10 == 0:
                print(
                    f"validation {profile}: {sum(p == profile for p, _ in heldout_done)}/100 saved seed cells",
                    flush=True,
                )
            del rows, bins
            gc.collect()
    print(f"saved held-out rows to {heldout_path}", flush=True)
    return heldout_path


def _retain_complete_cells(
    path: Path,
    expected_arms: dict[str, set[str]],
    *,
    bins: bool = False,
) -> set[tuple[str, int]]:
    if not path.exists() or path.stat().st_size == 0:
        return set()
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fieldnames = reader.fieldnames or []
        grouped: dict[tuple[str, int], list[dict[str, str]]] = {}
        for row in reader:
            try:
                key = (row["profile"], int(row["seed"]))
            except (KeyError, TypeError, ValueError):
                continue
            grouped.setdefault(key, []).append(row)
    keep: list[dict[str, str]] = []
    complete: set[tuple[str, int]] = set()
    for key, rows in grouped.items():
        arms = expected_arms[key[0]]
        if {row.get("arm") for row in rows} != arms:
            continue
        if bins:
            valid = all(
                len([r for r in rows if r.get("arm") == arm]) == 50
                and {int(r["challenge_bin_start"]) for r in rows if r.get("arm") == arm}
                == set(range(1, 5000, 100))
                for arm in arms
            )
            if not valid:
                continue
        elif len(rows) != len(arms):
            continue
        keep.extend(rows)
        complete.add(key)
    temporary = path.with_name(path.name + ".resume.tmp")
    with temporary.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(keep)
    temporary.replace(path)
    return complete


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("calibration", "validation", "all"), default="all")
    parser.add_argument("--calibration-file", type=Path, default=OUT / "calibration.csv")
    parser.add_argument("--profile", choices=PROFILES, action="append")
    parser.add_argument("--seed-start", type=int)
    parser.add_argument("--seed-count", type=int)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    calibration_path = args.calibration_file
    if args.phase in ("calibration", "all"):
        calibration_path = calibrate(
            args.profile,
            seed_start=args.seed_start,
            seed_count=args.seed_count,
        )
    if args.phase in ("validation", "all"):
        if not calibration_path.exists():
            parser.error(f"calibration file not found: {calibration_path}")
        validate(
            calibration_path,
            profiles=args.profile,
            seed_start=args.seed_start,
            seed_count=args.seed_count,
        )


if __name__ == "__main__":
    main()
