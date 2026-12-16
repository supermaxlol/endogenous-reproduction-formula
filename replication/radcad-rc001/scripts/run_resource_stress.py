from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Any

from radcad import Backend, Engine, Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import build_model
from rc_study001.sweeps import MODEL_MODES, build_mode_comparison_parameters


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.2_resource_stress"
INTERVALS = (2, 5)
SUPPLY_MULTIPLIERS = (0.70, 0.80, 0.90, 1.00)
CALIBRATION_SEEDS = tuple(range(450000001, 450000101))
VALIDATION_SEEDS = tuple(range(460000001, 460000101))
THRESHOLD_GRID = tuple(round(0.20 + i * 0.025, 3) for i in range(25)) + (0.38,)
TIMESTEPS = 80


def _run(model: Any, runs: int) -> list[dict[str, Any]]:
    simulation = Simulation(model=model, timesteps=TIMESTEPS, runs=runs)
    simulation.engine = Engine(backend=Backend.SINGLE_PROCESS)
    return simulation.run()


def _parameter_rows(
    seed: int,
    design: list[tuple[str, float]],
) -> tuple[dict[str, list[Any]], list[dict[str, Any]]]:
    params, configs = build_mode_comparison_parameters(base_seed=seed)
    design_rows = [(MODEL_MODES.index(mode), threshold) for mode, threshold in design]
    selected = {
        key: [values[index] if len(values) > 1 else values[0] for index, _ in design_rows]
        for key, values in params.items()
    }
    selected["initial_action_threshold"] = [threshold for _, threshold in design_rows]
    resolved = [configs[index] | {"initial_action_threshold": threshold} for index, threshold in design_rows]
    return selected, resolved


def run_calibration(runs: int = 1) -> Path:
    design = [("fixed_feedback", threshold) for threshold in THRESHOLD_GRID]
    rows: list[dict[str, Any]] = []
    for seed_index, seed in enumerate(CALIBRATION_SEEDS, 1):
        for multiplier in SUPPLY_MULTIPLIERS:
            for interval in INTERVALS:
                params, configs = _parameter_rows(seed, design)
                params["challenge_shock_interval"] = [interval] * len(design)
                params["resource_supply_multiplier"] = [multiplier] * len(design)
                result = _run(build_model(params), runs)
                summaries = summarize_trajectories(result, configs)
                for item in summaries:
                    item.update(
                        base_seed=seed,
                        challenge_shock_interval=interval,
                        resource_supply_multiplier=multiplier,
                        sample_role="resource_calibration",
                    )
                rows.extend(summaries)
        if seed_index % 10 == 0:
            print(f"resource calibration seeds complete: {seed_index}/{len(CALIBRATION_SEEDS)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    destination = write_csv(rows, OUT / "resource_calibration_threshold_grid.csv")
    print(f"saved {len(rows)} resource calibration trajectories to {destination}", flush=True)
    return destination


def choose_thresholds(calibration_path: Path) -> dict[tuple[float, int], float]:
    grouped: dict[tuple[float, int, float], list[int]] = {}
    with calibration_path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            key = (
                float(row["resource_supply_multiplier"]),
                int(row["challenge_shock_interval"]),
                float(row["initial_action_threshold"]),
            )
            grouped.setdefault(key, []).append(int(row["maintenance_success"]))
    selected: dict[tuple[float, int], float] = {}
    for multiplier in SUPPLY_MULTIPLIERS:
        for interval in INTERVALS:
            candidates = [
                (sum(values) / len(values), threshold)
                for (cell_multiplier, cell_interval, threshold), values in grouped.items()
                if cell_multiplier == multiplier and cell_interval == interval
            ]
            best_rate = max(rate for rate, _ in candidates)
            tied = [threshold for rate, threshold in candidates if abs(rate - best_rate) < 1e-12]
            selected[(multiplier, interval)] = min(tied, key=lambda t: (abs(t - 0.38), t))
    return selected


def run_validation(runs: int, calibration_path: Path) -> Path:
    selected = choose_thresholds(calibration_path)
    print(f"calibration-selected thresholds: {selected}", flush=True)
    rows: list[dict[str, Any]] = []
    modes = ("fixed_feedback", "unchecked_meta", "recursive_meta")
    for seed_index, seed in enumerate(VALIDATION_SEEDS, 1):
        for multiplier in SUPPLY_MULTIPLIERS:
            for interval in INTERVALS:
                threshold_values = {0.38, 0.50, selected[(multiplier, interval)]}
                design = [(mode, threshold) for threshold in sorted(threshold_values) for mode in modes]
                params, configs = _parameter_rows(seed, design)
                params["challenge_shock_interval"] = [interval] * len(design)
                params["resource_supply_multiplier"] = [multiplier] * len(design)
                result = _run(build_model(params), runs)
                summaries = summarize_trajectories(result, configs)
                for item in summaries:
                    item.update(
                        base_seed=seed,
                        challenge_shock_interval=interval,
                        resource_supply_multiplier=multiplier,
                        calibrated_threshold=selected[(multiplier, interval)],
                        sample_role="resource_heldout_validation",
                    )
                rows.extend(summaries)
        if seed_index % 10 == 0:
            print(f"resource validation seeds complete: {seed_index}/{len(VALIDATION_SEEDS)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    destination = write_csv(rows, OUT / "resource_heldout_comparison.csv")
    print(f"saved {len(rows)} resource validation trajectories to {destination}", flush=True)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description="Calibrate and validate RC-001 under resource-supply stress.")
    parser.add_argument("--phase", choices=("calibration", "validation", "all"), default="all")
    parser.add_argument("--calibration-runs", type=int, default=1)
    parser.add_argument("--validation-runs", type=int, default=3)
    parser.add_argument("--calibration-file", type=Path, default=OUT / "resource_calibration_threshold_grid.csv")
    args = parser.parse_args()
    if args.phase in ("calibration", "all"):
        run_calibration(args.calibration_runs)
    if args.phase in ("validation", "all"):
        if not args.calibration_file.exists():
            parser.error(f"calibration file not found: {args.calibration_file}")
        run_validation(args.validation_runs, args.calibration_file)


if __name__ == "__main__":
    main()
