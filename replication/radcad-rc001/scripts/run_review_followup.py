from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Any

from radcad import Backend, Engine, Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import DEFAULT_MODEL_PARAMETERS, build_model
from rc_study001.sweeps import MODEL_MODES, ORGAN_FACTORS, build_mode_comparison_parameters


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.1_review_response"
INTERVALS = (2, 5, 10)
CALIBRATION_SEEDS = tuple(range(410000001, 410000101))
VALIDATION_SEEDS = tuple(range(420000001, 420000101))
MECHANISM_SEEDS = tuple(range(430000001, 430000101))
THRESHOLD_GRID = tuple(round(0.20 + i * 0.025, 3) for i in range(25)) + (0.38,)
CALIBRATION_RUNS_PER_SEED = 1
VALIDATION_RUNS_PER_SEED = 10
MECHANISM_RUNS_PER_SEED = 3
T_STEPS = 80


def _run(model: Any, runs: int) -> list[dict[str, Any]]:
    simulation = Simulation(model=model, timesteps=T_STEPS, runs=runs)
    # radCAD's default pathos pool starts one worker per run. The single-
    # process backend avoids repeated worker startup for these small batches.
    simulation.engine = Engine(backend=Backend.SINGLE_PROCESS)
    return simulation.run()


def _parameter_rows(
    seed: int,
    design: list[tuple[str, float]],
) -> tuple[dict[str, list[Any]], list[dict[str, Any]]]:
    params, configs = build_mode_comparison_parameters(base_seed=seed)
    design_rows = [
        (MODEL_MODES.index(mode), threshold)
        for mode, threshold in design
    ]
    selected = {
        key: [values[index] if len(values) > 1 else values[0] for index, _ in design_rows]
        for key, values in params.items()
    }
    selected["initial_action_threshold"] = [threshold for _, threshold in design_rows]
    resolved = [configs[index] | {"initial_action_threshold": threshold} for index, threshold in design_rows]
    return selected, resolved


def run_calibration(runs: int) -> Path:
    rows: list[dict[str, Any]] = []
    design = [("fixed_feedback", threshold) for threshold in THRESHOLD_GRID]
    for seed_index, seed in enumerate(CALIBRATION_SEEDS, 1):
        params, configs = _parameter_rows(seed, design)
        for interval in INTERVALS:
            params["challenge_shock_interval"] = [interval] * len(design)
            result = _run(build_model(params), runs)
            summaries = summarize_trajectories(result, configs)
            for item in summaries:
                item.update(
                    base_seed=seed,
                    challenge_shock_interval=interval,
                    sample_role="calibration",
                )
            rows.extend(summaries)
        if seed_index % 10 == 0:
            print(f"calibration seeds complete: {seed_index}/{len(CALIBRATION_SEEDS)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    destination = write_csv(rows, OUT / "calibration_threshold_grid.csv")
    print(f"saved {len(rows)} calibration trajectories to {destination}", flush=True)
    return destination


def choose_thresholds(calibration_path: Path) -> dict[int, float]:
    grouped: dict[tuple[int, float], list[int]] = {}
    with calibration_path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            key = (int(row["challenge_shock_interval"]), float(row["initial_action_threshold"]))
            grouped.setdefault(key, []).append(int(row["maintenance_success"]))
    selected: dict[int, float] = {}
    for interval in INTERVALS:
        candidates = [
            (sum(values) / len(values), threshold)
            for (cell_interval, threshold), values in grouped.items()
            if cell_interval == interval
        ]
        best_rate = max(rate for rate, _ in candidates)
        tied = [threshold for rate, threshold in candidates if abs(rate - best_rate) < 1e-12]
        selected[interval] = min(tied, key=lambda threshold: (abs(threshold - 0.38), threshold))
    return selected


def run_validation(runs: int, calibration_path: Path) -> Path:
    tuned = choose_thresholds(calibration_path)
    print(f"calibration-selected thresholds: {tuned}", flush=True)
    rows: list[dict[str, Any]] = []
    mode_names = ("fixed_feedback", "unchecked_meta", "recursive_meta")
    for seed_index, seed in enumerate(VALIDATION_SEEDS, 1):
        for interval in INTERVALS:
            thresholds = sorted({0.38, 0.50, tuned[interval]})
            design = [(mode, threshold) for threshold in thresholds for mode in mode_names]
            params, configs = _parameter_rows(seed, design)
            params["challenge_shock_interval"] = [interval] * len(design)
            result = _run(build_model(params), runs)
            summaries = summarize_trajectories(result, configs)
            for item in summaries:
                item.update(
                    base_seed=seed,
                    challenge_shock_interval=interval,
                    calibrated_threshold=tuned[interval],
                    sample_role="heldout_validation",
                )
            rows.extend(summaries)
        if seed_index % 10 == 0:
            print(f"validation seeds complete: {seed_index}/{len(VALIDATION_SEEDS)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    destination = write_csv(rows, OUT / "heldout_baseline_comparison.csv")
    print(f"saved {len(rows)} held-out trajectories to {destination}", flush=True)
    return destination


def _mechanism_design(seed: int) -> tuple[dict[str, list[Any]], list[dict[str, Any]]]:
    q_values = {factor: (0.75 if factor == "q_spotlight" else 1.0) for factor in ORGAN_FACTORS}
    configs: list[dict[str, Any]] = []
    # Eight monitored arms: three Watcher rules at each Brake setting with a
    # reliable signal, plus noise-only feedback at each Brake setting.
    for rule in ("instant", "injury_only", "trend"):
        for brake in (1.0, 0.0):
            configs.append(
                q_values | {
                    "architecture_mode": "recursive_meta",
                    "watcher_rule": rule,
                    "q_watcher": 1.0,
                    "q_brake": brake,
                    "arm": f"recursive_{rule}_watch1_brake{brake:g}",
                }
            )
    for brake in (1.0, 0.0):
        configs.append(
            q_values | {
                "architecture_mode": "recursive_meta",
                "watcher_rule": "instant",
                "q_watcher": 0.0,
                "q_brake": brake,
                "arm": f"recursive_noiseonly_brake{brake:g}",
            }
        )
    configs.extend(
        [
            q_values | {"architecture_mode": "fixed_feedback", "watcher_rule": "instant", "q_watcher": 1.0, "q_brake": 1.0, "arm": "fixed_feedback"},
            q_values | {"architecture_mode": "unchecked_meta", "watcher_rule": "instant", "q_watcher": 1.0, "q_brake": 1.0, "arm": "unchecked_meta"},
        ]
    )

    params: dict[str, list[Any]] = {
        key: [value] * len(configs) for key, value in DEFAULT_MODEL_PARAMETERS.items()
    }
    params["base_seed"] = [seed]
    for key in configs[0]:
        params[key] = [config[key] for config in configs]
    return params, configs


def run_ablation(runs: int) -> Path:
    rows: list[dict[str, Any]] = []
    for seed_index, seed in enumerate(MECHANISM_SEEDS, 1):
        for threshold in (0.38, 0.50):
            params, configs = _mechanism_design(seed)
            params["challenge_shock_interval"] = [2] * len(configs)
            result = _run(
                build_model(
                    params,
                    initial_state_overrides={"action_threshold": threshold},
                ),
                runs,
            )
            summaries = summarize_trajectories(result, configs)
            for item in summaries:
                item.update(
                    base_seed=seed,
                    challenge_shock_interval=2,
                    initial_action_threshold=threshold,
                    sample_role="mechanism_ablation",
                )
            rows.extend(summaries)
        if seed_index % 10 == 0:
            print(f"ablation seeds complete: {seed_index}/{len(MECHANISM_SEEDS)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    destination = write_csv(rows, OUT / "watcher_brake_ablation.csv")
    print(f"saved {len(rows)} ablation trajectories to {destination}", flush=True)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the RC-001 review-response simulation follow-up.")
    parser.add_argument("--phase", choices=("calibration", "validation", "ablation", "all"), default="all")
    parser.add_argument("--calibration-runs", type=int, default=CALIBRATION_RUNS_PER_SEED)
    parser.add_argument("--validation-runs", type=int, default=VALIDATION_RUNS_PER_SEED)
    parser.add_argument("--mechanism-runs", type=int, default=MECHANISM_RUNS_PER_SEED)
    parser.add_argument("--calibration-file", type=Path, default=OUT / "calibration_threshold_grid.csv")
    args = parser.parse_args()

    if args.phase in ("calibration", "all"):
        run_calibration(args.calibration_runs)
    if args.phase in ("validation", "all"):
        if not args.calibration_file.exists():
            parser.error(f"calibration file not found: {args.calibration_file}")
        run_validation(args.validation_runs, args.calibration_file)
    if args.phase in ("ablation", "all"):
        run_ablation(args.mechanism_runs)


if __name__ == "__main__":
    main()
