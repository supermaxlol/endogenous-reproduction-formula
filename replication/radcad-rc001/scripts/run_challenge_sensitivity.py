from __future__ import annotations

import argparse

from radcad import Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import build_model
from rc_study001.sweeps import MODEL_MODES, build_mode_comparison_parameters


CHALLENGE_INTERVALS = (2, 5, 10)
INITIAL_THRESHOLDS = (0.30, 0.38, 0.50)
MODES = ("fixed_feedback", "unchecked_meta", "recursive_meta")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Test RC-001 across challenge speeds and initial action thresholds."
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
        default="results/pilot/v0.9/challenge_sensitivity.csv",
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
        for mode in MODES:
            mode_index = MODEL_MODES.index(mode)
            mode_params = {
                key: [values[mode_index] if len(values) > 1 else values[0]]
                for key, values in all_mode_params.items()
            }
            for interval in CHALLENGE_INTERVALS:
                mode_params["challenge_shock_interval"] = [interval]
                for threshold in INITIAL_THRESHOLDS:
                    simulation = Simulation(
                        model=build_model(
                            mode_params,
                            initial_state_overrides={
                                "action_threshold": threshold,
                            },
                        ),
                        timesteps=args.timesteps,
                        runs=args.runs,
                    )
                    raw_rows = simulation.run()
                    rows = summarize_trajectories(
                        raw_rows,
                        [configurations[mode_index]],
                    )
                    for row in rows:
                        row["base_seed"] = seed
                        row["challenge_shock_interval"] = interval
                        row["initial_action_threshold"] = threshold
                    summaries.extend(rows)

    destination = write_csv(summaries, args.output)
    print(f"Saved {len(summaries)} sensitivity trajectories to {destination}")


if __name__ == "__main__":
    main()
