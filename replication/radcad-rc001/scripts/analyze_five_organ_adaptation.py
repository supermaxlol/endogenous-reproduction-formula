"""Summarize the held-out Five-Organ identity-preserving adaptation study."""

from __future__ import annotations

import csv
import hashlib
from collections import defaultdict
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/validation/v1.6_five_organ_adaptation"
INPUT = OUT / "heldout.csv"
BOOTSTRAP_REPS = 20_000
BOOTSTRAP_SEED = 20261119
ARMS = (
    "fixed_full_path_calibrated",
    "monitored_update",
    "five_organ_guarded",
)
METRICS = (
    "challenge_viable_fraction",
    "challenge_survival",
    "identity_continuity",
    "sustained_viability",
    "regenerative_organization",
    "challenge_action_accuracy",
    "identity_preserving_adaptation",
    "challenge_architecture_updates",
    "challenge_architecture_update_blocks",
    "challenge_maximum_identity_distance",
    "final_action_threshold",
)


def load_rows() -> list[dict[str, str]]:
    with INPUT.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    grouped: dict[int, set[str]] = defaultdict(set)
    for row in rows:
        grouped[int(row["seed"])].add(row["arm"])
    expected = set(ARMS)
    bad = {seed: arms for seed, arms in grouped.items() if arms != expected}
    if len(grouped) != 100 or bad:
        raise ValueError(f"Expected 100 complete paired seed clusters; got {len(grouped)}, invalid={len(bad)}")
    return rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def summarize(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    by_arm: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_arm[row["arm"]].append(row)
    summaries = []
    for arm in ARMS:
        cell = by_arm[arm]
        item: dict[str, object] = {"arm": arm, "n_seed_clusters": len(cell)}
        for metric in METRICS:
            values = [float(row[metric]) for row in cell]
            item[f"mean_{metric}"] = float(np.mean(values))
        for metric in (
            "challenge_survival",
            "identity_continuity",
            "sustained_viability",
            "regenerative_organization",
            "identity_preserving_adaptation",
        ):
            item[f"count_{metric}"] = sum(int(row[metric]) for row in cell)
        item["mean_architecture_update_count"] = float(
            np.mean([float(row["architecture_update_count"]) for row in cell])
        )
        summaries.append(item)
    return summaries


def paired_contrasts(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    by_seed: dict[int, dict[str, dict[str, str]]] = defaultdict(dict)
    for row in rows:
        by_seed[int(row["seed"])][row["arm"]] = row
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    output = []
    comparisons = (
        ("five_organ_guarded", "monitored_update"),
        ("five_organ_guarded", "fixed_full_path_calibrated"),
        ("monitored_update", "fixed_full_path_calibrated"),
    )
    seeds = sorted(by_seed)
    for candidate, reference in comparisons:
        for metric in METRICS:
            differences = np.asarray(
                [
                    float(by_seed[s][candidate][metric])
                    - float(by_seed[s][reference][metric])
                    for s in seeds
                ],
                dtype=float,
            )
            draws = rng.integers(0, len(differences), size=(BOOTSTRAP_REPS, len(differences)))
            boot_means = differences[draws].mean(axis=1)
            low, high = np.quantile(boot_means, [0.025, 0.975])
            output.append(
                {
                    "candidate": candidate,
                    "reference": reference,
                    "metric": metric,
                    "n_seed_clusters": len(differences),
                    "candidate_minus_reference": float(differences.mean()),
                    "cluster_bootstrap_95_low": float(low),
                    "cluster_bootstrap_95_high": float(high),
                    "bootstrap_replicates": BOOTSTRAP_REPS,
                }
            )
    return output


def render_report(
    summaries: list[dict[str, object]], contrasts: list[dict[str, object]]
) -> str:
    cells = {str(row["arm"]): row for row in summaries}
    contrasts_by_metric = {
        (str(row["candidate"]), str(row["reference"]), str(row["metric"])): row
        for row in contrasts
    }
    lines = [
        "# RC-001 Five-Organ identity-preserving adaptation: held-out results",
        "",
        "**Status:** exploratory, model-specific simulation. The internal analysis plan was frozen before the 100-seed run; it was not publicly preregistered.",
        "",
        "## Design",
        "",
        "The test uses a 60-step training phase and the 5,000-step strong-drift challenge from v1.5. The evaluator's action boundary, hazard, supply, resource cap, and reserve decay all move together. Three paired arms were run on 100 fresh seeds (660000001-660000100): full-path-calibrated fixed feedback at threshold 0.380, monitored updating from 0.375, and Five-Organ guarded updating from 0.375. All arms use the same Skin, fast and slow Memory, Spotlight, Brake, and Watcher qualities as v1.5.",
        "",
        "The new Skin guard permits a controller update only when a conservative one-step projection, ignoring incoming supply and repair, remains within the model's existing resource, integrity, damage, identity-distance, and regenerative-capacity limits. It can update controller gain and action threshold only. Two Memories and the other modeled state are not rewritten by a meta-update.",
        "",
        "## Outcomes",
        "",
        "Identity-preserving adaptation means at least one challenge-phase architecture update plus identity continuity, sustained viability, regenerative organization, and full challenge survival. The event is reported separately from action accuracy so the components are visible. Viable fraction is the proportion of challenge steps meeting the existing resource, integrity, and damage limits.",
        "",
        "| Controller | Seeds | Viable fraction | Full challenge survival | Identity continuity | Regenerative organization | Action accuracy | Identity-preserving adaptation | Mean challenge updates | Mean guard blocks | Mean final threshold |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    labels = {
        "fixed_full_path_calibrated": "Full-path-calibrated fixed",
        "monitored_update": "Monitored update",
        "five_organ_guarded": "Five-Organ guarded update",
    }
    for arm in ARMS:
        row = cells[arm]
        lines.append(
            f"| {labels[arm]} | {row['n_seed_clusters']} | "
            f"{float(row['mean_challenge_viable_fraction']):.3f} | "
            f"{int(row['count_challenge_survival'])}/100 | "
            f"{int(row['count_identity_continuity'])}/100 | "
            f"{int(row['count_regenerative_organization'])}/100 | "
            f"{float(row['mean_challenge_action_accuracy']):.3f} | "
            f"{int(row['count_identity_preserving_adaptation'])}/100 | "
            f"{float(row['mean_challenge_architecture_updates']):.1f} | "
            f"{float(row['mean_challenge_architecture_update_blocks']):.1f} | "
            f"{float(row['mean_final_action_threshold']):.3f} |"
        )
    lines.extend(
        [
            "",
            "## Paired contrasts",
            "",
            "Intervals resample 100 seed clusters (20,000 bootstrap replicates); timesteps are not treated as independent. Positive values favor the first-listed candidate for rates and viable fraction. These are descriptive contrasts, not confirmatory tests.",
            "",
            "| Candidate | Reference | Outcome | Difference | Seed-bootstrap 95% interval |",
            "|---|---|---|---:|---:|",
        ]
    )
    for candidate, reference in (
        ("five_organ_guarded", "monitored_update"),
        ("five_organ_guarded", "fixed_full_path_calibrated"),
        ("monitored_update", "fixed_full_path_calibrated"),
    ):
        for metric in (
            "challenge_viable_fraction",
            "challenge_survival",
            "identity_continuity",
            "challenge_action_accuracy",
            "identity_preserving_adaptation",
            "challenge_architecture_updates",
            "challenge_architecture_update_blocks",
        ):
            row = contrasts_by_metric[(candidate, reference, metric)]
            lines.append(
                f"| {labels[candidate]} | {labels[reference]} | {metric} | "
                f"{float(row['candidate_minus_reference']):+.3f} | "
                f"[{float(row['cluster_bootstrap_95_low']):+.3f}, "
                f"{float(row['cluster_bootstrap_95_high']):+.3f}] |"
            )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "This experiment tests whether one implementation adapts while preserving the model's own identity and viability proxies. The guard constrains when architecture updates occur; it does not guarantee survival when the environment's resource dynamics make continued operation impossible. The stress schedule combines several changing variables, so this experiment cannot attribute failure to any single one. Results do not establish or refute a universal Five-Organ Principle, biological identity, or adaptation in people or deployed AI systems.",
            "",
            "The complete per-seed outcomes, paired contrasts, cell summary, and pre-run plan accompany this report.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = load_rows()
    cells = summarize(rows)
    contrasts = paired_contrasts(rows)
    write_csv(OUT / "cell_summary.csv", cells)
    write_csv(OUT / "paired_contrasts.csv", contrasts)
    report = render_report(cells, contrasts)
    (OUT / "analysis_report.md").write_text(report, encoding="utf-8")
    manifest_paths = (
        INPUT,
        OUT / "cell_summary.csv",
        OUT / "paired_contrasts.csv",
        OUT / "analysis_report.md",
        ROOT / "docs/FIVE_ORGAN_ADAPTATION_PLAN_2026-11-19.md",
    )
    manifest = "".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT)}\n"
        for path in manifest_paths
    )
    (OUT / "SHA256SUMS.txt").write_text(manifest, encoding="utf-8")
    print(f"analyzed {len(rows)} trajectories across {len(ARMS)} arms and 100 paired seeds")
    print(f"saved report to {OUT / 'analysis_report.md'}")


if __name__ == "__main__":
    main()
