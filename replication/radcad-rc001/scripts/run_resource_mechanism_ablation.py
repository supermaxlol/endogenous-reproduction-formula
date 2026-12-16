from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from radcad import Backend, Engine, Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import DEFAULT_MODEL_PARAMETERS, build_model
from rc_study001.sweeps import ORGAN_FACTORS


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.3_resource_mechanism"
THRESHOLD_FILE = ROOT / "results/validation/v1.2_resource_stress/analysis/resource_selected_thresholds.csv"
SEEDS = tuple(range(470000001, 470000101))
INTERVALS = (2, 5)
RUNS_PER_SEED = 3
SUPPLY_MULTIPLIER = 0.80
TIMESTEPS = 80


def selected_thresholds() -> dict[int, float]:
    selected: dict[int, float] = {}
    with THRESHOLD_FILE.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if float(row["resource_supply_multiplier"]) == SUPPLY_MULTIPLIER:
                selected[int(row["challenge_shock_interval"])] = float(row["selected_fixed_threshold"])
    if set(selected) != set(INTERVALS):
        raise ValueError(f"Expected calibrated thresholds for intervals {INTERVALS}; found {selected}")
    return selected


def design() -> list[dict[str, Any]]:
    q_values = {factor: (0.75 if factor == "q_spotlight" else 1.0) for factor in ORGAN_FACTORS}
    arms: list[dict[str, Any]] = []
    for rule in ("instant", "injury_only", "trend"):
        for brake in (1.0, 0.0):
            arms.append(q_values | {
                "architecture_mode": "recursive_meta",
                "watcher_rule": rule,
                "q_watcher": 1.0,
                "q_brake": brake,
                "arm": f"recursive_{rule}_watch1_brake{brake:g}",
            })
    for brake in (1.0, 0.0):
        arms.append(q_values | {
            "architecture_mode": "recursive_meta",
            "watcher_rule": "instant",
            "q_watcher": 0.0,
            "q_brake": brake,
            "arm": f"recursive_noiseonly_brake{brake:g}",
        })
    arms.extend([
        q_values | {
            "architecture_mode": "fixed_feedback",
            "watcher_rule": "instant",
            "q_watcher": 1.0,
            "q_brake": 1.0,
            "arm": "fixed_feedback",
        },
        q_values | {
            "architecture_mode": "unchecked_meta",
            "watcher_rule": "instant",
            "q_watcher": 1.0,
            "q_brake": 1.0,
            "arm": "unchecked_meta",
        },
    ])
    return arms


def run_seed(seed: int, interval: int, threshold: float, arms: list[dict[str, Any]]) -> list[dict[str, Any]]:
    params: dict[str, list[Any]] = {
        key: [value] * len(arms) for key, value in DEFAULT_MODEL_PARAMETERS.items()
    }
    params["base_seed"] = [seed]
    params["challenge_shock_interval"] = [interval] * len(arms)
    params["resource_supply_multiplier"] = [SUPPLY_MULTIPLIER] * len(arms)
    for key in arms[0]:
        params[key] = [arm[key] for arm in arms]

    simulation = Simulation(
        model=build_model(
            params,
            initial_state_overrides={"action_threshold": threshold},
        ),
        timesteps=TIMESTEPS,
        runs=RUNS_PER_SEED,
    )
    simulation.engine = Engine(backend=Backend.SINGLE_PROCESS)
    raw = simulation.run()
    rows = summarize_trajectories(raw, arms)
    for row in rows:
        row.update(
            base_seed=seed,
            challenge_shock_interval=interval,
            initial_action_threshold=threshold,
            resource_supply_multiplier=SUPPLY_MULTIPLIER,
            sample_role="resource_mechanism_ablation",
        )
    return rows


def main() -> None:
    thresholds = selected_thresholds()
    arms = design()
    rows: list[dict[str, Any]] = []
    for seed_index, seed in enumerate(SEEDS, 1):
        for interval in INTERVALS:
            rows.extend(run_seed(seed, interval, thresholds[interval], arms))
        if seed_index % 10 == 0:
            print(f"resource mechanism seeds complete: {seed_index}/{len(SEEDS)}", flush=True)
    destination = write_csv(rows, OUT / "resource_mechanism_ablation.csv")
    print(f"saved {len(rows)} trajectories to {destination}", flush=True)


if __name__ == "__main__":
    main()
