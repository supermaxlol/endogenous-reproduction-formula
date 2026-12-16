from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from rc_study001.analysis import summarize_trajectories, write_csv
from rc_study001.model import build_model

from run_review_followup import INTERVALS, THRESHOLD_GRID, _parameter_rows, _run


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.7_threshold_range"
# Fresh held-out block, disjoint from calibration (410...) and validation (420...).
SEEDS = tuple(range(470000001, 470000101))


def run(seeds: tuple[int, ...], runs: int) -> Path:
    rows: list[dict[str, Any]] = []
    for index, seed in enumerate(seeds, 1):
        design = [("fixed_feedback", threshold) for threshold in THRESHOLD_GRID]
        # Same-seed updating references at the calibrated start.
        design += [("recursive_meta", 0.38), ("unchecked_meta", 0.38)]
        params, configs = _parameter_rows(seed, design)
        for interval in INTERVALS:
            params["challenge_shock_interval"] = [interval] * len(design)
            result = _run(build_model(params), runs)
            summaries = summarize_trajectories(result, configs)
            for item in summaries:
                item.update(
                    base_seed=seed,
                    challenge_shock_interval=interval,
                    sample_role="heldout_threshold_range",
                )
            rows.extend(summaries)
        if index % 10 == 0:
            print(f"seeds complete: {index}/{len(seeds)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    destination = write_csv(rows, OUT / "heldout_threshold_range.csv")
    print(f"saved {len(rows)} trajectories to {destination}", flush=True)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sweep the fixed-threshold grid on fresh held-out seeds."
    )
    parser.add_argument("--seeds", type=int, default=len(SEEDS))
    parser.add_argument("--runs", type=int, default=1)
    args = parser.parse_args()
    if not 1 <= args.seeds <= len(SEEDS):
        parser.error(f"--seeds must be between 1 and {len(SEEDS)}")
    run(SEEDS[: args.seeds], args.runs)


if __name__ == "__main__":
    main()
