"""Parameter designs for paired model comparisons and the six-factor sweep."""

from __future__ import annotations

from itertools import product
from typing import Any

from .model import DEFAULT_MODEL_PARAMETERS


ORGAN_FACTORS = (
    "q_skin",
    "q_fast_memory",
    "q_slow_memory",
    "q_spotlight",
    "q_brake",
    "q_watcher",
)

MODEL_MODES = (
    "fixed_open_loop",
    "fixed_feedback",
    "unchecked_meta",
    "recursive_meta",
)


def _base_parameter_lists(
    subset_count: int,
    *,
    base_seed: int,
) -> dict[str, list[Any]]:
    params: dict[str, list[Any]] = {
        key: [value] for key, value in DEFAULT_MODEL_PARAMETERS.items()
    }
    params["base_seed"] = [int(base_seed)]
    # One-element lists are intentionally broadcast by radCAD across the
    # positional sweep. All varying columns below have equal length.
    params["architecture_mode"] = ["recursive_meta"] * subset_count
    return params


def build_factorial_parameters(
    *,
    levels: tuple[float, ...] = (0.0, 1.0),
    base_seed: int = 20261116,
) -> tuple[dict[str, list[Any]], list[dict[str, Any]]]:
    """Return a full product over the six independently manipulated capacities.

    radCAD's documented parameter sweep is positional, so this function builds
    the product with itertools.product and places each combination in an
    aligned row across all six parameter lists.
    """
    combinations = [
        dict(zip(ORGAN_FACTORS, values))
        for values in product(levels, repeat=len(ORGAN_FACTORS))
    ]
    params = _base_parameter_lists(len(combinations), base_seed=base_seed)
    for factor in ORGAN_FACTORS:
        params[factor] = [float(row[factor]) for row in combinations]
    return params, combinations


def build_mode_comparison_parameters(
    *,
    base_seed: int = 20261116,
) -> tuple[dict[str, list[Any]], list[dict[str, Any]]]:
    """Compare modes under a shared, moderately noisy Spotlight signal."""
    configs = [
        {
            factor: (0.75 if factor == "q_spotlight" else 1.0)
            for factor in ORGAN_FACTORS
        }
        | {"architecture_mode": mode}
        for mode in MODEL_MODES
    ]
    params = _base_parameter_lists(len(configs), base_seed=base_seed)
    for factor in ORGAN_FACTORS:
        value = 0.75 if factor == "q_spotlight" else 1.0
        params[factor] = [value] * len(configs)
    params["architecture_mode"] = [mode for mode in MODEL_MODES]
    return params, configs
