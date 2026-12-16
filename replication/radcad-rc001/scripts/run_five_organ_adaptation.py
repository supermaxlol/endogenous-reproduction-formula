"""Run the held-out RC-001 Five-Organ identity-preserving adaptation study."""

from __future__ import annotations

import argparse
import csv
import gc
from pathlib import Path
from typing import Any

from run_strong_drift_followup import run_cell


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.6_five_organ_adaptation"
SEEDS = tuple(range(660000001, 660000101))

ARMS = (
    {
        "architecture_mode": "fixed_feedback",
        "initial_action_threshold": 0.380,
        "arm": "fixed_full_path_calibrated",
    },
    {
        "architecture_mode": "recursive_meta",
        "initial_action_threshold": 0.375,
        "arm": "monitored_update",
    },
    {
        "architecture_mode": "five_organ_guarded",
        "initial_action_threshold": 0.375,
        "arm": "five_organ_guarded",
    },
)


def completed_seeds(path: Path) -> set[int]:
    if not path.exists() or path.stat().st_size == 0:
        return set()
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    grouped: dict[int, set[str]] = {}
    for row in rows:
        try:
            grouped.setdefault(int(row["seed"]), set()).add(row["arm"])
        except (KeyError, TypeError, ValueError):
            continue
    complete = {seed for seed, arms in grouped.items() if arms == {c["arm"] for c in ARMS}}
    if complete == set(grouped):
        return complete
    # Discard a partial final seed cell so resume cannot duplicate it.
    keep = [row for row in rows if int(row["seed"]) in complete]
    if rows:
        temporary = path.with_name(path.name + ".resume")
        with temporary.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(keep)
        temporary.replace(path)
    return complete


def run(seed_start: int | None = None, seed_count: int | None = None) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    destination = OUT / "heldout.csv"
    done = completed_seeds(destination)
    seeds = [s for s in SEEDS if s not in done and (seed_start is None or s >= seed_start)]
    if seed_count is not None:
        seeds = seeds[:seed_count]
    header_written = destination.exists() and destination.stat().st_size > 0
    for index, seed in enumerate(seeds, 1):
        summaries, _ = run_cell(seed, "strong_drift", [dict(c) for c in ARMS])
        for row in summaries:
            row["phase"] = "heldout_validation"
            row["identity_preserving_adaptation"] = int(
                row["arm"] == "five_organ_guarded"
                and int(row["challenge_architecture_updates"]) >= 1
                and int(row["identity_continuity"]) == 1
                and int(row["sustained_viability"]) == 1
                and int(row["regenerative_organization"]) == 1
                and int(row["challenge_survival"]) == 1
            )
            # Apply the same event definition to the ordinary monitored updater
            # so the guard's contribution can be compared directly.
            if row["arm"] == "monitored_update":
                row["identity_preserving_adaptation"] = int(
                    int(row["challenge_architecture_updates"]) >= 1
                    and int(row["identity_continuity"]) == 1
                    and int(row["sustained_viability"]) == 1
                    and int(row["regenerative_organization"]) == 1
                    and int(row["challenge_survival"]) == 1
                )
            if row["arm"] == "fixed_full_path_calibrated":
                row["identity_preserving_adaptation"] = 0
        if summaries:
            with destination.open(
                "w" if not header_written else "a", newline="", encoding="utf-8"
            ) as stream:
                writer = csv.DictWriter(stream, fieldnames=list(summaries[0]))
                if not header_written:
                    writer.writeheader()
                writer.writerows(summaries)
            header_written = True
        del summaries
        gc.collect()
        if index % 25 == 0:
            print(f"saved {index}/{len(seeds)} new paired seed cells", flush=True)
    print(f"saved held-out data to {destination}", flush=True)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed-start", type=int)
    parser.add_argument("--seed-count", type=int)
    args = parser.parse_args()
    run(args.seed_start, args.seed_count)


if __name__ == "__main__":
    main()
