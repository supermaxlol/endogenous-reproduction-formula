from __future__ import annotations

import argparse

from radcad import Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import build_model
from rc_study001.sweeps import MODEL_MODES, build_mode_comparison_parameters


INTEGRITY_THRESHOLDS = (0.010, 0.030)
RESOURCE_THRESHOLDS = (0.15, 0.45)
EMA_ALPHAS = (0.15, 0.60)
WATCHER_LEVELS = (0.0, 1.0)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Test Watcher thresholds and smoothing under nominal environmental stress."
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
        default="results/pilot/v0.9/watcher_threshold_sensitivity.csv",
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

        settings = []
        for watcher_quality in WATCHER_LEVELS:
            for integrity_threshold in INTEGRITY_THRESHOLDS:
                settings.append(
                    {
                        "watcher_rule": "injury_only",
                        "q_watcher": watcher_quality,
                        "watcher_integrity_loss_threshold": integrity_threshold,
                        "watcher_resource_loss_threshold": 0.30,
                        "watcher_ema_alpha": 0.30,
                    }
                )
                for resource_threshold in RESOURCE_THRESHOLDS:
                    settings.append(
                        {
                            "watcher_rule": "instant",
                            "q_watcher": watcher_quality,
                            "watcher_integrity_loss_threshold": integrity_threshold,
                            "watcher_resource_loss_threshold": resource_threshold,
                            "watcher_ema_alpha": 0.30,
                        }
                    )
                    for alpha in EMA_ALPHAS:
                        settings.append(
                            {
                                "watcher_rule": "trend",
                                "q_watcher": watcher_quality,
                                "watcher_integrity_loss_threshold": integrity_threshold,
                                "watcher_resource_loss_threshold": resource_threshold,
                                "watcher_ema_alpha": alpha,
                            }
                        )

        for setting in settings:
            params = {key: list(values) for key, values in base_params.items()}
            for key, value in setting.items():
                params[key] = [value]
            params["damage_rate"] = [0.20]
            params["challenge_supply_schedule"] = [(0.30, 0.70)]
            raw_rows = Simulation(
                model=build_model(params),
                timesteps=args.timesteps,
                runs=args.runs,
            ).run()
            rows = summarize_trajectories(raw_rows, [base_configuration])
            for row in rows:
                row.update(setting)
                row["base_seed"] = seed
                row["stress_profile"] = "nominal"
            summaries.extend(rows)

    destination = write_csv(summaries, args.output)
    print(f"Saved {len(summaries)} threshold-sensitivity trajectories to {destination}")


if __name__ == "__main__":
    main()
