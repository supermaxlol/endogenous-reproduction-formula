"""Six-stage radCAD model for the RC-001 artificial-organism analogue.

This is an abstract, non-biological simulation. Its equations are explicit
experimental assumptions, not a molecular model and not evidence for the
Five-Organ Principle.
"""

from __future__ import annotations

import hashlib
import random
from copy import deepcopy
from typing import Any

from radcad import Model


INITIAL_STATE: dict[str, Any] = {
    "step": 0,
    "hazard": 0.0,
    "supply": 0.0,
    "challenge": 0,
    "observation": 0.15,
    "fast_memory": 0.15,
    "slow_memory": 0.15,
    "prediction": 0.15,
    "action": 0,
    "target_action": 0,
    "action_correct": 1,
    "action_hazard_threshold": 0.50,
    "resources": 5.0,
    "integrity": 1.0,
    "resource_change": 0.0,
    "integrity_change": 0.0,
    "resource_change_ema": 0.0,
    "integrity_change_ema": 0.0,
    "damage": 0.0,
    "identity_distance": 0.0,
    "regenerative_capacity": 1.0,
    "repair_events": 0,
    "protected_steps": 0,
    "prediction_error": 0.0,
    "verified_error": 0.0,
    "controller_gain": 0.8,
    "action_threshold": 0.38,
    "architecture_updates": 0,
    "architecture_version": 0,
    "pre_challenge_architecture_updates": 0,
    "challenge_architecture_updates": 0,
    "architecture_update_blocks": 0,
    "challenge_architecture_update_blocks": 0,
    "challenge_steps": 0,
    "challenge_viable_steps": 0,
    "challenge_correct_actions": 0,
}

DEFAULT_MODEL_PARAMETERS: dict[str, Any] = {
    "base_seed": 20261116,
    "hazard_schedule": (0.15, 0.80, 0.35),
    "supply_schedule": (0.75, 0.38, 0.65),
    "shock_interval": 20,
    "challenge_start_step": 61,
    "challenge_shock_interval": 5,
    "challenge_hazard_schedule": (0.90, 0.10),
    "challenge_supply_schedule": (0.30, 0.70),
    "resource_supply_multiplier": 1.0,
    "action_hazard_threshold": 0.50,
    "watcher_integrity_loss_threshold": 0.015,
    "watcher_resource_loss_threshold": 0.30,
    "watcher_rule": "instant",
    "watcher_ema_alpha": 0.30,
    "hazard_noise": 0.035,
    "supply_noise": 0.025,
    "base_maintenance": 0.36,
    "protection_cost": 0.22,
    "repair_rate": 0.045,
    "repair_energy_cost": 1.4,
    "resource_floor": 0.45,
    "resource_reference": 2.0,
    "damage_rate": 0.20,
    "protection_efficiency": 0.75,
    "boundary_leak_rate": 0.045,
    "identity_leak_weight": 0.65,
    "identity_integrity_threshold": 0.40,
    "identity_integrity_weight": 0.035,
    "fast_memory_rate": 0.72,
    "slow_memory_rate": 0.09,
    "learning_rate": 0.60,
    "unbraked_update_cap": 0.50,
    "braked_update_cap": 0.05,
    "min_resources": 0.45,
    "min_integrity": 0.25,
    "max_damage": 3.0,
    "max_identity_distance": 0.75,
    "min_regenerative_capacity": 0.10,
}


def _clip(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, float(value)))


def _rng(
    params: dict[str, Any],
    previous_state: dict[str, Any],
    stream: str,
) -> random.Random:
    """Create a deterministic, run-keyed random stream.

    Each process and timestep receives its own stream. This keeps the same
    exogenous disturbance draws paired across parameter subsets even when an
    intervention changes the number of other random calls.
    """
    run_id = int(previous_state.get("run", 1))
    timestep = int(previous_state.get("step", 0)) + 1
    token = f"{int(params['base_seed'])}:{run_id}:{timestep}:{stream}".encode()
    seed = int.from_bytes(hashlib.blake2b(token, digest_size=8).digest(), "big")
    return random.Random(seed)


def p_environment(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
) -> dict[str, Any]:
    next_step = int(previous_state["step"]) + 1
    challenge = next_step >= int(params["challenge_start_step"])
    if challenge:
        interval = max(1, int(params["challenge_shock_interval"]))
        phase = (
            (next_step - int(params["challenge_start_step"])) // interval
        ) % len(params["challenge_hazard_schedule"])
        hazard_schedule = params["challenge_hazard_schedule"]
        supply_schedule = params["challenge_supply_schedule"]
    else:
        interval = max(1, int(params["shock_interval"]))
        phase = ((next_step - 1) // interval) % len(params["hazard_schedule"])
        hazard_schedule = params["hazard_schedule"]
        supply_schedule = params["supply_schedule"]
    rng = _rng(params, previous_state, "environment")
    hazard = _clip(
        float(hazard_schedule[phase])
        + rng.gauss(0.0, float(params["hazard_noise"])),
        0.0,
        1.0,
    )
    supply = max(
        0.0,
        float(supply_schedule[phase])
        + rng.gauss(0.0, float(params["supply_noise"])),
    )
    supply *= max(0.0, float(params.get("resource_supply_multiplier", 1.0)))
    task_threshold = float(params["action_hazard_threshold"])
    if challenge:
        drift_steps = int(params.get("challenge_action_hazard_drift_steps", 0))
        end_threshold = float(
            params.get("challenge_action_hazard_threshold_end", task_threshold)
        )
        if drift_steps > 1:
            elapsed = next_step - int(params["challenge_start_step"])
            fraction = _clip(elapsed / (drift_steps - 1), 0.0, 1.0)
            task_threshold += fraction * (end_threshold - task_threshold)
    return {
        "step": next_step,
        "hazard": hazard,
        "supply": supply,
        "challenge": int(challenge),
        "action_hazard_threshold": task_threshold,
        # Optional swept initial threshold. On later steps preserve the
        # current, potentially updated threshold rather than resetting it.
        "action_threshold": (
            float(params.get("initial_action_threshold", previous_state["action_threshold"]))
            if int(previous_state["step"]) == 0
            else float(previous_state["action_threshold"])
        ),
    }


def s_step(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "step", int(policy_input["step"])


def s_hazard(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "hazard", float(policy_input["hazard"])


def s_supply(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "supply", float(policy_input["supply"])


def s_challenge(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "challenge", int(policy_input["challenge"])


def s_action_hazard_threshold(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "action_hazard_threshold", float(
        policy_input["action_hazard_threshold"]
    )


def p_sensing(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
) -> dict[str, float]:
    rng = _rng(params, previous_state, "sensor")
    q_spotlight = _clip(float(params["q_spotlight"]), 0.0, 1.0)
    distractor = rng.random()
    observation = _clip(
        q_spotlight * float(previous_state["hazard"])
        + (1.0 - q_spotlight) * distractor,
        0.0,
        1.0,
    )

    q_fast = _clip(float(params["q_fast_memory"]), 0.0, 1.0)
    q_slow = _clip(float(params["q_slow_memory"]), 0.0, 1.0)
    fast = float(previous_state["fast_memory"]) + (
        float(params["fast_memory_rate"]) * q_fast
    ) * (observation - float(previous_state["fast_memory"]))
    slow = float(previous_state["slow_memory"]) + (
        float(params["slow_memory_rate"]) * q_slow
    ) * (observation - float(previous_state["slow_memory"]))

    # The prediction is formed from the prior memory state, before this
    # timestep's observation is incorporated.
    prior_prediction = (
        0.65 * float(previous_state["fast_memory"])
        + 0.35 * float(previous_state["slow_memory"])
    )
    return {
        "observation": observation,
        "fast_memory": _clip(fast, 0.0, 1.0),
        "slow_memory": _clip(slow, 0.0, 1.0),
        "prediction": _clip(prior_prediction, 0.0, 1.0),
    }


def s_observation(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "observation", float(policy_input["observation"])


def s_fast_memory(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "fast_memory", float(policy_input["fast_memory"])


def s_slow_memory(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "slow_memory", float(policy_input["slow_memory"])


def s_prediction(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "prediction", float(policy_input["prediction"])


def p_action(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
) -> dict[str, int]:
    mode = str(params["architecture_mode"])
    if mode == "fixed_open_loop":
        action = 0
    else:
        risk_estimate = (
            0.65 * float(previous_state["fast_memory"])
            + 0.35 * float(previous_state["slow_memory"])
        )
        action = int(
            float(previous_state["controller_gain"]) * risk_estimate
            >= float(previous_state["action_threshold"])
        )
    target_action = int(
        float(previous_state["hazard"])
        >= float(previous_state["action_hazard_threshold"])
    )
    return {
        "action": action,
        "target_action": target_action,
        "action_correct": int(action == target_action),
    }


def s_action(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "action", int(policy_input["action"])


def s_action_correct(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "action_correct", int(policy_input["action_correct"])


def s_target_action(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "target_action", int(policy_input["target_action"])


def p_productive_engine(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
) -> dict[str, Any]:
    q_skin = _clip(float(params["q_skin"]), 0.0, 1.0)
    action = int(previous_state["action"])
    boundary_leak = float(params["boundary_leak_rate"]) * (1.0 - q_skin)
    effective_supply = float(previous_state["supply"]) * (0.70 + 0.30 * q_skin)

    resources_before_repair = max(
        0.0,
        float(previous_state["resources"])
        * (1.0 - _clip(float(params.get("resource_decay_rate", 0.0)), 0.0, 1.0))
        + effective_supply
        - float(params["base_maintenance"])
        - float(params["protection_cost"]) * action
        - boundary_leak,
    )
    resource_capacity = params.get("resource_capacity")
    if resource_capacity is not None:
        resources_before_repair = min(
            float(resource_capacity), resources_before_repair
        )

    repair = 0.0
    available_for_repair = max(
        0.0,
        resources_before_repair - float(params["resource_floor"]),
    )
    if (
        float(previous_state["integrity"]) < 1.0
        and available_for_repair > 0.0
    ):
        repair = min(
            float(params["repair_rate"]),
            1.0 - float(previous_state["integrity"]),
            available_for_repair / float(params["repair_energy_cost"]),
        )

    resources = max(
        0.0,
        resources_before_repair
        - repair * float(params["repair_energy_cost"]),
    )
    hazard_damage = (
        float(previous_state["hazard"])
        * float(params["damage_rate"])
        * (1.0 - float(params["protection_efficiency"]) * action)
    )
    boundary_damage = boundary_leak * 0.20
    integrity = _clip(
        float(previous_state["integrity"])
        + repair
        - hazard_damage
        - boundary_damage,
        0.0,
        1.0,
    )
    damage = max(
        0.0,
        float(previous_state["damage"])
        + hazard_damage
        + boundary_damage
        - repair,
    )
    identity_distance = max(
        0.0,
        float(previous_state["identity_distance"])
        + boundary_leak * float(params["identity_leak_weight"])
        + max(
            0.0,
            float(params["identity_integrity_threshold"]) - integrity,
        )
        * float(params["identity_integrity_weight"]),
    )
    regenerative_capacity = _clip(
        min(
            integrity,
            resources / max(1e-9, float(params["resource_reference"])),
        ),
        0.0,
        1.0,
    )
    in_challenge = int(previous_state["challenge"])
    challenge_viable = int(
        resources >= float(params["min_resources"])
        and integrity >= float(params["min_integrity"])
        and damage <= float(params["max_damage"])
    )
    return {
        "resources": resources,
        "integrity": integrity,
        "resource_change": resources - float(previous_state["resources"]),
        "integrity_change": integrity - float(previous_state["integrity"]),
        "damage": damage,
        "identity_distance": identity_distance,
        "regenerative_capacity": regenerative_capacity,
        "repair_event": int(repair > 1e-9),
        "protected_step": action,
        "challenge_step": in_challenge,
        "challenge_viable_step": in_challenge * challenge_viable,
        "challenge_correct_action": in_challenge
        * int(previous_state["action_correct"]),
    }


def s_resources(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "resources", float(policy_input["resources"])


def s_integrity(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "integrity", float(policy_input["integrity"])


def s_resource_change(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "resource_change", float(policy_input["resource_change"])


def s_integrity_change(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "integrity_change", float(policy_input["integrity_change"])


def s_damage(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "damage", float(policy_input["damage"])


def s_identity_distance(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "identity_distance", float(policy_input["identity_distance"])


def s_regenerative_capacity(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "regenerative_capacity", float(policy_input["regenerative_capacity"])


def s_repair_events(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "repair_events", int(previous_state["repair_events"]) + int(
        policy_input["repair_event"]
    )


def s_protected_steps(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "protected_steps", int(previous_state["protected_steps"]) + int(
        policy_input["protected_step"]
    )


def s_challenge_steps(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "challenge_steps", int(previous_state["challenge_steps"]) + int(
        policy_input["challenge_step"]
    )


def s_challenge_viable_steps(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "challenge_viable_steps", int(
        previous_state["challenge_viable_steps"]
    ) + int(policy_input["challenge_viable_step"])


def s_challenge_correct_actions(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "challenge_correct_actions", int(
        previous_state["challenge_correct_actions"]
    ) + int(policy_input["challenge_correct_action"])


def p_watcher(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
) -> dict[str, float]:
    # These outcome-based rules avoid access to an evaluator-supplied target
    # action. The model-design script compares distinct signal policies.
    integrity_change = float(previous_state["integrity_change"])
    resource_change = float(previous_state["resource_change"])
    integrity_loss = float(params["watcher_integrity_loss_threshold"])
    resource_loss = float(params["watcher_resource_loss_threshold"])
    alpha = _clip(float(params["watcher_ema_alpha"]), 0.0, 1.0)
    integrity_ema = alpha * integrity_change + (1.0 - alpha) * float(
        previous_state["integrity_change_ema"]
    )
    resource_ema = alpha * resource_change + (1.0 - alpha) * float(
        previous_state["resource_change_ema"]
    )
    rule = str(params["watcher_rule"])
    if rule == "instant":
        monitored_integrity_change = integrity_change
        monitored_resource_change = resource_change
    elif rule == "injury_only":
        monitored_integrity_change = integrity_change
        monitored_resource_change = 0.0
    elif rule == "trend":
        monitored_integrity_change = integrity_ema
        monitored_resource_change = resource_ema
    else:
        raise ValueError(f"Unknown watcher_rule: {rule}")

    if monitored_integrity_change <= -integrity_loss:
        outcome_error = 1.0
    elif (
        rule != "injury_only"
        and int(previous_state["action"]) == 1
        and monitored_resource_change <= -resource_loss
        and monitored_integrity_change > -integrity_loss
    ):
        outcome_error = -1.0
    else:
        outcome_error = 0.0
    q_watcher = _clip(float(params["q_watcher"]), 0.0, 1.0)
    rng = _rng(params, previous_state, "watcher_noise")
    unverified_noise = rng.gauss(0.0, 0.25)
    verified_error = q_watcher * outcome_error + (1.0 - q_watcher) * unverified_noise
    return {
        "prediction_error": abs(
            float(previous_state["hazard"])
            - float(previous_state["prediction"])
        ),
        "verified_error": _clip(verified_error, -1.0, 1.0),
        "integrity_change_ema": integrity_ema,
        "resource_change_ema": resource_ema,
    }


def s_prediction_error(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "prediction_error", float(policy_input["prediction_error"])


def s_verified_error(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "verified_error", float(policy_input["verified_error"])


def s_integrity_change_ema(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "integrity_change_ema", float(policy_input["integrity_change_ema"])


def s_resource_change_ema(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "resource_change_ema", float(policy_input["resource_change_ema"])


def p_architecture_update(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
) -> dict[str, Any]:
    mode = str(params["architecture_mode"])
    gain = float(previous_state["controller_gain"])
    threshold = float(previous_state["action_threshold"])
    delta = 0.0
    update_blocked = 0

    if mode == "unchecked_meta":
        # This arm estimates the desired action from its raw observation,
        # without the Watcher's task-error signal or Brake update bound.
        observed_target = int(
            float(previous_state["observation"])
            >= float(previous_state["action_hazard_threshold"])
        )
        error = float(observed_target - int(previous_state["action"]))
        delta = float(params["learning_rate"]) * error
    elif mode in {"recursive_meta", "five_organ_guarded"}:
        # Watcher reliability controls the error signal; Brake strength
        # controls the maximum architecture update in one timestep.
        error = float(previous_state["verified_error"])
        raw_delta = float(params["learning_rate"]) * error
        q_brake = _clip(float(params["q_brake"]), 0.0, 1.0)
        cap = (
            float(params["braked_update_cap"]) * q_brake
            + float(params["unbraked_update_cap"]) * (1.0 - q_brake)
        )
        delta = _clip(raw_delta, -cap, cap)

    new_gain = _clip(gain + delta, 0.20, 2.00)
    new_threshold = _clip(threshold - 0.40 * delta, 0.10, 0.80)
    changed = int(
        abs(new_gain - gain) > 1e-12
        or abs(new_threshold - threshold) > 1e-12
    )
    if mode == "five_organ_guarded" and changed:
        # The Skin guard permits an architecture change only if the current
        # state can absorb a conservative one-step worst-case disturbance
        # without crossing any existing identity or viability boundary.
        # Incoming supply and repair are ignored in this projection.
        q_skin = _clip(float(params["q_skin"]), 0.0, 1.0)
        boundary_leak = float(params["boundary_leak_rate"]) * (1.0 - q_skin)
        resource_capacity = float(
            params.get("resource_capacity", previous_state["resources"])
        )
        max_resource_loss = (
            float(params["base_maintenance"])
            + float(params["protection_cost"])
            + float(params["repair_rate"])
            * float(params["repair_energy_cost"])
            + _clip(float(params.get("resource_decay_rate", 0.0)), 0.0, 1.0)
            * resource_capacity
        )
        max_integrity_loss = (
            float(params["damage_rate"]) + boundary_leak * 0.20
        )
        projected_resources = max(
            0.0, float(previous_state["resources"]) - max_resource_loss
        )
        projected_integrity = _clip(
            float(previous_state["integrity"]) - max_integrity_loss, 0.0, 1.0
        )
        projected_damage = (
            float(previous_state["damage"]) + max_integrity_loss
        )
        projected_identity_distance = (
            float(previous_state["identity_distance"])
            + boundary_leak * float(params["identity_leak_weight"])
            + max(
                0.0,
                float(params["identity_integrity_threshold"])
                - projected_integrity,
            )
            * float(params["identity_integrity_weight"])
        )
        projected_regenerative_capacity = min(
            projected_integrity,
            projected_resources / max(1e-9, float(params["resource_reference"])),
        )
        inside_guard = (
            projected_resources >= float(params["min_resources"])
            and projected_integrity >= float(params["min_integrity"])
            and projected_damage <= float(params["max_damage"])
            and projected_identity_distance
            <= float(params["max_identity_distance"])
            and projected_regenerative_capacity
            >= float(params["min_regenerative_capacity"])
        )
        if not inside_guard:
            new_gain = gain
            new_threshold = threshold
            changed = 0
            update_blocked = 1
    return {
        "controller_gain": new_gain,
        "action_threshold": new_threshold,
        "architecture_update": changed,
        "architecture_update_blocked": update_blocked,
    }


def s_controller_gain(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "controller_gain", float(policy_input["controller_gain"])


def s_action_threshold(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, float]:
    return "action_threshold", float(policy_input["action_threshold"])


def s_architecture_updates(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "architecture_updates", int(previous_state["architecture_updates"]) + int(
        policy_input["architecture_update"]
    )


def s_architecture_version(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "architecture_version", int(
        previous_state["architecture_version"]
    ) + int(policy_input["architecture_update"])


def s_architecture_update_blocks(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "architecture_update_blocks", int(
        previous_state["architecture_update_blocks"]
    ) + int(policy_input["architecture_update_blocked"])


def s_challenge_architecture_update_blocks(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "challenge_architecture_update_blocks", int(
        previous_state["challenge_architecture_update_blocks"]
    ) + int(previous_state["challenge"]) * int(
        policy_input["architecture_update_blocked"]
    )


def s_pre_challenge_architecture_updates(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    in_training = int(not previous_state["challenge"])
    return "pre_challenge_architecture_updates", int(
        previous_state["pre_challenge_architecture_updates"]
    ) + in_training * int(policy_input["architecture_update"])


def s_challenge_architecture_updates(
    params: dict[str, Any],
    substep: int,
    state_history: list[Any],
    previous_state: dict[str, Any],
    policy_input: dict[str, Any],
) -> tuple[str, int]:
    return "challenge_architecture_updates", int(
        previous_state["challenge_architecture_updates"]
    ) + int(previous_state["challenge"]) * int(
        policy_input["architecture_update"]
    )


STATE_UPDATE_BLOCKS = [
    {
        "policies": {"environment": p_environment},
        "variables": {
            "step": s_step,
            "hazard": s_hazard,
            "supply": s_supply,
            "challenge": s_challenge,
            "action_hazard_threshold": s_action_hazard_threshold,
            "action_threshold": s_action_threshold,
        },
    },
    {
        "policies": {"sensing_and_memory": p_sensing},
        "variables": {
            "observation": s_observation,
            "fast_memory": s_fast_memory,
            "slow_memory": s_slow_memory,
            "prediction": s_prediction,
        },
    },
    {
        "policies": {"action_selection": p_action},
        "variables": {
            "action": s_action,
            "target_action": s_target_action,
            "action_correct": s_action_correct,
        },
    },
    {
        "policies": {"productive_engine": p_productive_engine},
        "variables": {
            "resources": s_resources,
            "integrity": s_integrity,
            "resource_change": s_resource_change,
            "integrity_change": s_integrity_change,
            "damage": s_damage,
            "identity_distance": s_identity_distance,
            "regenerative_capacity": s_regenerative_capacity,
            "repair_events": s_repair_events,
            "protected_steps": s_protected_steps,
            "challenge_steps": s_challenge_steps,
            "challenge_viable_steps": s_challenge_viable_steps,
            "challenge_correct_actions": s_challenge_correct_actions,
        },
    },
    {
        "policies": {"watcher": p_watcher},
        "variables": {
            "prediction_error": s_prediction_error,
            "verified_error": s_verified_error,
            "integrity_change_ema": s_integrity_change_ema,
            "resource_change_ema": s_resource_change_ema,
        },
    },
    {
        "policies": {"architecture_update": p_architecture_update},
        "variables": {
            "controller_gain": s_controller_gain,
            "action_threshold": s_action_threshold,
            "architecture_updates": s_architecture_updates,
            "architecture_version": s_architecture_version,
            "architecture_update_blocks": s_architecture_update_blocks,
            "challenge_architecture_update_blocks": (
                s_challenge_architecture_update_blocks
            ),
            "pre_challenge_architecture_updates": (
                s_pre_challenge_architecture_updates
            ),
            "challenge_architecture_updates": s_challenge_architecture_updates,
        },
    },
]


def build_model(
    params: dict[str, Any],
    *,
    initial_state_overrides: dict[str, Any] | None = None,
) -> Model:
    """Create a Model with a fresh initial state and optional design overrides."""
    initial_state = deepcopy(INITIAL_STATE)
    if initial_state_overrides:
        initial_state.update(initial_state_overrides)
    return Model(
        initial_state=initial_state,
        state_update_blocks=STATE_UPDATE_BLOCKS,
        params=params,
    )
