from __future__ import annotations

import argparse

from radcad import Simulation

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import build_model
from rc_study001.sweeps import build_mode_comparison_parameters


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run a small paired comparison of four controller modes."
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
        default="results/pilot/v0.9/mode_comparison.csv",
        help="Trajectory-level CSV destination.",
    )
    args = parser.parse_args()

    seeds = [int(value.strip()) for value in args.seeds.split(",") if value.strip()]
    if not seeds:
        parser.error("--seeds must contain at least one integer seed")

    summaries = []
    for seed in seeds:
        params, configurations = build_mode_comparison_parameters(base_seed=seed)
        simulation = Simulation(
            model=build_model(params),
            timesteps=args.timesteps,
            runs=args.runs,
        )
        raw_rows = simulation.run()
        seed_summaries = summarize_trajectories(raw_rows, configurations)
        for row in seed_summaries:
            row["base_seed"] = seed
        summaries.extend(seed_summaries)
    destination = write_csv(summaries, args.output)
    print(f"Saved {len(summaries)} trajectory summaries to {destination}")


if __name__ == "__main__":
    main()
