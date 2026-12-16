from __future__ import annotations

import argparse

from radcad import Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import build_model
from rc_study001.sweeps import MODEL_MODES, build_mode_comparison_parameters


WATCHER_RULES = ("injury_only", "instant", "trend")
WATCHER_LEVELS = (0.0, 1.0)
STRESS_PROFILES = {
    "mild": {"damage_rate": 0.12, "challenge_supply_schedule": (0.45, 0.70)},
    "nominal": {"damage_rate": 0.20, "challenge_supply_schedule": (0.30, 0.70)},
    "severe": {"damage_rate": 0.28, "challenge_supply_schedule": (0.20, 0.70)},
}
VIABILITY_DEFINITIONS = {
    "standard": {
        "min_resources": 0.45,
        "min_integrity": 0.25,
        "max_damage": 3.0,
    },
    "strict": {
        "min_resources": 0.75,
        "min_integrity": 0.40,
        "max_damage": 2.5,
    },
}


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Compare three outcome-monitoring rules across Watcher quality, "
            "environmental stress, and viability thresholds."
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
        default="results/pilot/v0.9/watcher_sensitivity.csv",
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

        for rule in WATCHER_RULES:
            for watcher_quality in WATCHER_LEVELS:
                for stress_name, stress in STRESS_PROFILES.items():
                    for viability_name, viability in VIABILITY_DEFINITIONS.items():
                        params = {key: list(values) for key, values in base_params.items()}
                        params["watcher_rule"] = [rule]
                        params["q_watcher"] = [watcher_quality]
                        params["damage_rate"] = [stress["damage_rate"]]
                        params["challenge_supply_schedule"] = [
                            stress["challenge_supply_schedule"]
                        ]
                        raw_rows = Simulation(
                            model=build_model(params),
                            timesteps=args.timesteps,
                            runs=args.runs,
                        ).run()
                        rows = summarize_trajectories(
                            raw_rows,
                            [base_configuration],
                            **viability,
                        )
                        for row in rows:
                            row["base_seed"] = seed
                            row["watcher_rule"] = rule
                            row["q_watcher"] = watcher_quality
                            row["stress_profile"] = stress_name
                            row["viability_definition"] = viability_name
                            row["damage_rate"] = stress["damage_rate"]
                        summaries.extend(rows)

    destination = write_csv(summaries, args.output)
    print(f"Saved {len(summaries)} Watcher sensitivity trajectories to {destination}")


if __name__ == "__main__":
    main()
