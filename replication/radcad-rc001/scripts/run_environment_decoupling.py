from __future__ import annotations

import argparse

from radcad import Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import build_model
from rc_study001.sweeps import MODEL_MODES, build_mode_comparison_parameters


HAZARD_PATTERNS = {
    "regular": (0.90,) * 5 + (0.10,) * 5 + (0.90,) * 5 + (0.10,) * 5,
    "irregular": (
        (0.90,) * 2
        + (0.10,) * 3
        + (0.90,) * 4
        + (0.10,) * 2
        + (0.90,) * 4
        + (0.10,) * 5
    ),
}
SUPPLY_PATTERNS = {
    "constant": (0.50,) * 20,
    "irregular": (
        (0.20,) * 2
        + (0.80,) * 3
        + (0.30,) * 4
        + (0.60,) * 5
        + (0.50,) * 6
    ),
}
WATCHER_RULES = ("injury_only", "instant", "trend")
WATCHER_LEVELS = (0.0, 1.0)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Cross hazard timing, supply timing, Watcher rules, and signal quality."
        )
    )
    parser.add_argument("--timesteps", type=int, default=80)
    parser.add_argument("--runs", type=int, default=8)
    parser.add_argument(
        "--seeds",
        default="20261116,20261117,20261118",
        help="Comma-separated independent base seeds.",
    )
    parser.add_argument(
        "--output",
        default="results/pilot/v0.9/environment_decoupling.csv",
        help="Trajectory-level CSV destination.",
    )
    args = parser.parse_args()

    seeds = [int(value.strip()) for value in args.seeds.split(",") if value.strip()]
    if not seeds:
        parser.error("--seeds must contain at least one integer seed")

    summaries = []
    for seed in seeds:
        all_mode_params, configurations = build_mode_comparison_parameters(
            base_seed=seed
        )
        mode_index = MODEL_MODES.index("recursive_meta")
        base_params = {
            key: [values[mode_index] if len(values) > 1 else values[0]]
            for key, values in all_mode_params.items()
        }
        base_configuration = configurations[mode_index]

        for hazard_name, hazard_schedule in HAZARD_PATTERNS.items():
            for supply_name, supply_schedule in SUPPLY_PATTERNS.items():
                for rule in WATCHER_RULES:
                    for watcher_quality in WATCHER_LEVELS:
                        params = {
                            key: list(values) for key, values in base_params.items()
                        }
                        params["challenge_hazard_schedule"] = [hazard_schedule]
                        params["challenge_supply_schedule"] = [supply_schedule]
                        params["challenge_shock_interval"] = [1]
                        params["watcher_rule"] = [rule]
                        params["q_watcher"] = [watcher_quality]
                        raw_rows = Simulation(
                            model=build_model(params),
                            timesteps=args.timesteps,
                            runs=args.runs,
                        ).run()
                        rows = summarize_trajectories(
                            raw_rows,
                            [base_configuration],
                        )
                        for row in rows:
                            row["base_seed"] = seed
                            row["hazard_pattern"] = hazard_name
                            row["supply_pattern"] = supply_name
                            row["watcher_rule"] = rule
                            row["q_watcher"] = watcher_quality
                        summaries.extend(rows)

    destination = write_csv(summaries, args.output)
    print(f"Saved {len(summaries)} environment-decoupling trajectories to {destination}")


if __name__ == "__main__":
    main()
