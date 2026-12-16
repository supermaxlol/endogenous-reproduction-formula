"""Trajectory-level outcomes; no single composite score hides trade-offs."""

from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable


RADCAD_SUBSTEPS = 6


def clopper_pearson_interval(
    successes: int,
    trials: int,
    *,
    confidence: float = 0.95,
) -> tuple[float, float]:
    """Return a two-sided exact binomial interval without third-party deps."""
    if trials <= 0 or not 0 <= successes <= trials:
        raise ValueError("Require trials > 0 and 0 <= successes <= trials")
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must be between 0 and 1")
    alpha = 1.0 - confidence

    def binomial_cdf(k: int, probability: float) -> float:
        if k < 0:
            return 0.0
        if k >= trials:
            return 1.0
        return sum(
            math.comb(trials, value)
            * probability**value
            * (1.0 - probability) ** (trials - value)
            for value in range(k + 1)
        )

    def bisect_for_tail(target: float, predicate) -> float:
        low, high = 0.0, 1.0
        for _ in range(80):
            mid = (low + high) / 2.0
            if predicate(mid, target):
                high = mid
            else:
                low = mid
        return (low + high) / 2.0

    lower = 0.0
    if successes:
        # Solve P(X >= successes | p) = alpha/2.
        lower = bisect_for_tail(
            alpha / 2.0,
            lambda probability, target: 1.0
            - binomial_cdf(successes - 1, probability)
            >= target,
        )

    upper = 1.0
    if successes < trials:
        # Solve P(X <= successes | p) = alpha/2.
        upper = bisect_for_tail(
            alpha / 2.0,
            lambda probability, target: binomial_cdf(successes, probability)
            <= target,
        )
    return lower, upper


def one_sided_binomial_upper(successes: int, trials: int, *, confidence: float = 0.95) -> float:
    """Exact one-sided Clopper-Pearson upper bound for a binomial rate."""
    if trials <= 0 or not 0 <= successes <= trials:
        raise ValueError("Require trials > 0 and 0 <= successes <= trials")
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must be between 0 and 1")
    if successes == trials:
        return 1.0
    alpha = 1.0 - confidence

    def cdf(probability: float) -> float:
        return sum(
            math.comb(trials, value)
            * probability**value
            * (1.0 - probability) ** (trials - value)
            for value in range(successes + 1)
        )

    low, high = 0.0, 1.0
    for _ in range(80):
        mid = (low + high) / 2.0
        if cdf(mid) <= alpha:
            high = mid
        else:
            low = mid
    return (low + high) / 2.0


def exact_mcnemar_pvalue(candidate_only: int, reference_only: int) -> float:
    """Two-sided exact McNemar p-value from the discordant matched pairs."""
    if candidate_only < 0 or reference_only < 0:
        raise ValueError("Discordant-pair counts cannot be negative")
    discordant = candidate_only + reference_only
    if discordant == 0:
        return 1.0
    lower_tail = sum(
        math.comb(discordant, value) for value in range(min(candidate_only, reference_only) + 1)
    ) / 2**discordant
    return min(1.0, 2.0 * lower_tail)


def summarize_binomial_outcomes(
    rows: Iterable[dict[str, Any]],
    *,
    group_keys: tuple[str, ...],
    outcome: str = "maintenance_success",
) -> list[dict[str, Any]]:
    """Summarize a binary outcome by design cell with exact 95% intervals."""
    groups: dict[tuple[Any, ...], list[int]] = defaultdict(list)
    for row in rows:
        groups[tuple(row[key] for key in group_keys)].append(int(row[outcome]))
    summaries = []
    for values, outcomes in sorted(groups.items(), key=lambda item: item[0]):
        n = len(outcomes)
        successes = sum(outcomes)
        lower, upper = clopper_pearson_interval(successes, n)
        summary = dict(zip(group_keys, values))
        summary.update(
            {
                "outcome": outcome,
                "successes": successes,
                "trials": n,
                "rate": successes / n,
                "exact_95_lower": lower,
                "exact_95_upper": upper,
            }
        )
        summaries.append(summary)
    return summaries


def summarize_trajectories(
    rows: Iterable[dict[str, Any]],
    configurations: list[dict[str, Any]],
    *,
    substeps: int = RADCAD_SUBSTEPS,
    min_resources: float = 0.45,
    min_integrity: float = 0.25,
    max_damage: float = 3.0,
    max_identity_distance: float = 0.75,
    min_regenerative_capacity: float = 0.10,
    min_challenge_action_accuracy: float = 0.80,
) -> list[dict[str, Any]]:
    """Summarize final-PSUB rows per trajectory and keep outcomes separate."""
    trajectories: dict[tuple[int, int, int], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        if int(row.get("substep", -1)) != substeps:
            continue
        if int(row.get("timestep", 0)) <= 0:
            continue
        key = (
            int(row.get("simulation", 0)),
            int(row.get("subset", 0)),
            int(row.get("run", 1)),
        )
        trajectories[key].append(row)

    summaries: list[dict[str, Any]] = []
    for (simulation, subset, run), trajectory in sorted(trajectories.items()):
        trajectory.sort(key=lambda row: int(row["timestep"]))
        if subset >= len(configurations):
            raise ValueError(f"radCAD subset {subset} has no configuration row")
        config = configurations[subset]

        viable_steps = [
            float(row["resources"]) >= min_resources
            and float(row["integrity"]) >= min_integrity
            and float(row["damage"]) <= max_damage
            for row in trajectory
        ]
        identity_steps = [
            float(row["identity_distance"]) <= max_identity_distance
            for row in trajectory
        ]
        regenerative_steps = [
            float(row["regenerative_capacity"]) >= min_regenerative_capacity
            for row in trajectory
        ]

        final = trajectory[-1]
        challenge_trajectory = [
            row for row in trajectory if int(row.get("challenge", 0)) == 1
        ]
        update_count = int(final["architecture_updates"])
        challenge_steps = int(final["challenge_steps"])
        challenge_viable_steps = int(final["challenge_viable_steps"])
        challenge_correct_actions = int(final["challenge_correct_actions"])
        pre_challenge_updates = int(final["pre_challenge_architecture_updates"])
        challenge_updates = int(final["challenge_architecture_updates"])
        sustained_viability = bool(viable_steps) and all(viable_steps)
        identity_continuity = bool(identity_steps) and all(identity_steps)
        regenerative_organization = (
            bool(regenerative_steps) and all(regenerative_steps)
        )
        post_update_capacity = pre_challenge_updates >= 1 and challenge_updates >= 1
        challenge_survival = (
            challenge_steps > 0 and challenge_viable_steps == challenge_steps
        )
        challenge_action_accuracy = (
            challenge_correct_actions / challenge_steps if challenge_steps else 0.0
        )
        challenge_action_success = (
            challenge_action_accuracy >= min_challenge_action_accuracy
        )
        maintenance_success = (
            sustained_viability
            and identity_continuity
            and regenerative_organization
            and challenge_survival
            and challenge_action_success
        )
        recursive_adaptation_success = maintenance_success and post_update_capacity
        mean_challenge_hazard = (
            sum(float(row["hazard"]) for row in challenge_trajectory)
            / len(challenge_trajectory)
            if challenge_trajectory
            else 0.0
        )
        mean_challenge_supply = (
            sum(float(row["supply"]) for row in challenge_trajectory)
            / len(challenge_trajectory)
            if challenge_trajectory
            else 0.0
        )
        high_hazard_low_supply_fraction = (
            sum(
                float(row["hazard"]) >= 0.50
                and float(row["supply"]) <= 0.30
                for row in challenge_trajectory
            )
            / len(challenge_trajectory)
            if challenge_trajectory
            else 0.0
        )
        verified_errors = [float(row["verified_error"]) for row in trajectory]
        challenge_verified_errors = [
            float(row["verified_error"]) for row in challenge_trajectory
        ]

        def extrema(rows_: list[dict[str, Any]], key: str) -> tuple[float, float]:
            values = [float(row[key]) for row in rows_]
            return min(values), max(values)

        challenge_min_resources, challenge_max_resources = extrema(
            challenge_trajectory, "resources"
        )
        challenge_min_integrity, challenge_max_integrity = extrema(
            challenge_trajectory, "integrity"
        )
        challenge_min_damage, challenge_max_damage = extrema(
            challenge_trajectory, "damage"
        )
        challenge_min_identity, challenge_max_identity = extrema(
            challenge_trajectory, "identity_distance"
        )
        challenge_min_regenerative, challenge_max_regenerative = extrema(
            challenge_trajectory, "regenerative_capacity"
        )

        summary = {
            "simulation": simulation,
            "subset": subset,
            "run": run,
            "timesteps": len(trajectory),
            "sustained_viability": int(sustained_viability),
            "identity_continuity": int(identity_continuity),
            "regenerative_organization": int(regenerative_organization),
            "architecture_update_count": update_count,
            "architecture_update_blocks": int(final.get("architecture_update_blocks", 0)),
            "challenge_architecture_update_blocks": int(
                final.get("challenge_architecture_update_blocks", 0)
            ),
            "pre_challenge_architecture_updates": pre_challenge_updates,
            "challenge_architecture_updates": challenge_updates,
            "post_update_capacity": int(post_update_capacity),
            "challenge_steps": challenge_steps,
            "mean_challenge_hazard": mean_challenge_hazard,
            "mean_challenge_supply": mean_challenge_supply,
            "high_hazard_low_supply_fraction": high_hazard_low_supply_fraction,
            "challenge_viable_fraction": (
                challenge_viable_steps / challenge_steps if challenge_steps else 0.0
            ),
            "challenge_survival": int(challenge_survival),
            "challenge_action_accuracy": challenge_action_accuracy,
            "challenge_action_success": int(challenge_action_success),
            "maintenance_success": int(maintenance_success),
            "recursive_adaptation_success": int(recursive_adaptation_success),
            # Kept as a compatibility field; this event is not comparable to
            # fixed-feedback modes because it requires architecture updates.
            "recursive_coherence_event": int(recursive_adaptation_success),
            "viable_fraction": sum(viable_steps) / len(viable_steps),
            "minimum_resources": min(float(row["resources"]) for row in trajectory),
            "minimum_integrity": min(float(row["integrity"]) for row in trajectory),
            "maximum_damage": max(float(row["damage"]) for row in trajectory),
            "maximum_identity_distance": max(
                float(row["identity_distance"]) for row in trajectory
            ),
            "minimum_regenerative_capacity": min(
                float(row["regenerative_capacity"]) for row in trajectory
            ),
            "challenge_minimum_resources": challenge_min_resources,
            "challenge_maximum_resources": challenge_max_resources,
            "challenge_minimum_integrity": challenge_min_integrity,
            "challenge_maximum_integrity": challenge_max_integrity,
            "challenge_minimum_damage": challenge_min_damage,
            "challenge_maximum_damage": challenge_max_damage,
            "challenge_minimum_identity_distance": challenge_min_identity,
            "challenge_maximum_identity_distance": challenge_max_identity,
            "challenge_minimum_regenerative_capacity": challenge_min_regenerative,
            "challenge_maximum_regenerative_capacity": challenge_max_regenerative,
            "mean_verified_error": sum(verified_errors) / len(verified_errors),
            "mean_absolute_verified_error": sum(abs(x) for x in verified_errors)
            / len(verified_errors),
            "challenge_mean_verified_error": (
                sum(challenge_verified_errors) / len(challenge_verified_errors)
                if challenge_verified_errors
                else 0.0
            ),
            "challenge_mean_absolute_verified_error": (
                sum(abs(x) for x in challenge_verified_errors)
                / len(challenge_verified_errors)
                if challenge_verified_errors
                else 0.0
            ),
            "final_regenerative_capacity": float(final["regenerative_capacity"]),
            "final_controller_gain": float(final["controller_gain"]),
            "final_action_threshold": float(final["action_threshold"]),
            "repair_events": int(final["repair_events"]),
            "protected_steps": int(final["protected_steps"]),
            "mean_hazard": sum(float(row["hazard"]) for row in trajectory)
            / len(trajectory),
        }
        summary.update(config)
        summaries.append(summary)
    return summaries


def summarize_paired_mode_contrasts(
    rows: Iterable[dict[str, Any]],
    *,
    reference_mode: str = "fixed_feedback",
    candidate_modes: tuple[str, ...] = (
        "fixed_open_loop",
        "unchecked_meta",
        "recursive_meta",
    ),
) -> list[dict[str, Any]]:
    """Compare modes on a shared maintenance outcome using paired seed/run rows.

    The adaptive-only composite is included as a descriptive candidate rate,
    never as the primary contrast against a mode that cannot update.
    """
    by_pair: dict[tuple[str, int], dict[str, dict[str, Any]]] = defaultdict(dict)
    for row in rows:
        mode = str(row["architecture_mode"])
        seed = str(row.get("base_seed", "1"))
        run = int(row["run"])
        pair = (seed, run)
        if mode in by_pair[pair]:
            raise ValueError(f"Duplicate mode {mode} for seed/run {pair}")
        by_pair[pair][mode] = row

    complete_pairs = {
        key: modes
        for key, modes in by_pair.items()
        if reference_mode in modes
        and all(candidate in modes for candidate in candidate_modes)
    }
    if not complete_pairs:
        raise ValueError("No complete paired mode-comparison rows found")

    strata: list[tuple[str, list[tuple[tuple[str, int], dict[str, dict[str, Any]]]]]] = [
        ("all", sorted(complete_pairs.items()))
    ]
    for seed in sorted({key[0] for key in complete_pairs}):
        strata.append(
            (seed, sorted((key, modes) for key, modes in complete_pairs.items() if key[0] == seed))
        )

    def maintenance(row: dict[str, Any]) -> int:
        keys = (
            "sustained_viability",
            "identity_continuity",
            "regenerative_organization",
            "challenge_survival",
            "challenge_action_success",
        )
        return int(all(int(row[key]) == 1 for key in keys))

    contrasts: list[dict[str, Any]] = []
    for seed_label, pairs in strata:
        for candidate_mode in candidate_modes:
            reference_rows = [modes[reference_mode] for _, modes in pairs]
            candidate_rows = [modes[candidate_mode] for _, modes in pairs]
            reference_success = [maintenance(row) for row in reference_rows]
            candidate_success = [maintenance(row) for row in candidate_rows]
            differences = [c - r for c, r in zip(candidate_success, reference_success)]
            contrasts.append(
                {
                    "base_seed": seed_label,
                    "reference_mode": reference_mode,
                    "candidate_mode": candidate_mode,
                    "n_pairs": len(pairs),
                    "reference_maintenance_successes": sum(reference_success),
                    "candidate_maintenance_successes": sum(candidate_success),
                    "reference_maintenance_rate": sum(reference_success) / len(pairs),
                    "candidate_maintenance_rate": sum(candidate_success) / len(pairs),
                    "reference_maintenance_exact_95_lower": clopper_pearson_interval(
                        sum(reference_success), len(pairs)
                    )[0],
                    "reference_maintenance_exact_95_upper": clopper_pearson_interval(
                        sum(reference_success), len(pairs)
                    )[1],
                    "candidate_maintenance_exact_95_lower": clopper_pearson_interval(
                        sum(candidate_success), len(pairs)
                    )[0],
                    "candidate_maintenance_exact_95_upper": clopper_pearson_interval(
                        sum(candidate_success), len(pairs)
                    )[1],
                    "paired_maintenance_risk_difference": sum(differences) / len(pairs),
                    "candidate_only_maintenance_successes": sum(d == 1 for d in differences),
                    "reference_only_maintenance_successes": sum(d == -1 for d in differences),
                    "discordant_pairs": sum(d != 0 for d in differences),
                    "paired_exact_mcnemar_two_sided_p": exact_mcnemar_pvalue(
                        sum(d == 1 for d in differences),
                        sum(d == -1 for d in differences),
                    ),
                    "discordance_probability_one_sided_95_upper": one_sided_binomial_upper(
                        sum(d != 0 for d in differences), len(pairs)
                    ),
                    "reference_challenge_survival_rate": sum(
                        int(row["challenge_survival"]) for row in reference_rows
                    )
                    / len(pairs),
                    "candidate_challenge_survival_rate": sum(
                        int(row["challenge_survival"]) for row in candidate_rows
                    )
                    / len(pairs),
                    "reference_action_accuracy_mean": sum(
                        float(row["challenge_action_accuracy"]) for row in reference_rows
                    )
                    / len(pairs),
                    "candidate_action_accuracy_mean": sum(
                        float(row["challenge_action_accuracy"]) for row in candidate_rows
                    )
                    / len(pairs),
                    "reference_post_update_capacity_rate": sum(
                        int(row["post_update_capacity"]) for row in reference_rows
                    )
                    / len(pairs),
                    "candidate_post_update_capacity_rate": sum(
                        int(row["post_update_capacity"]) for row in candidate_rows
                    )
                    / len(pairs),
                    "candidate_recursive_adaptation_rate": sum(
                        int(row.get("recursive_coherence_event", 0))
                        for row in candidate_rows
                    )
                    / len(pairs),
                }
            )
    return contrasts


def write_csv(rows: list[dict[str, Any]], path: str | Path) -> Path:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise ValueError("No trajectory summaries to write")
    fieldnames = list(rows[0].keys())
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return destination
