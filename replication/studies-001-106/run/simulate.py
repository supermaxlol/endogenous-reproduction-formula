#!/usr/bin/env python3
"""Stage 1 simulation ablation. See PREREGISTRATION.md (frozen first)."""
import itertools, json, math, os
import numpy as np

SEED = 20261215
N, T = 400, 200
CAPS = ["skin", "memory", "spotlight", "brake", "watcher"]
ENVS = ["benign", "shock", "drift", "delayed", "lying", "burst",
        "scarcity", "regime"]
HOSTILE = ["shock", "drift", "delayed", "lying", "burst", "regime"]
INTERMITTENT = ["shock", "burst", "regime"]


def streams(env, rng):
    """Disturbance d, sensor bias b, observation noise unit draws."""
    d = rng.normal(0, 0.15, (N, T))
    b = np.zeros((N, T))
    if env == "shock":
        m = rng.random((N, T)) < 0.02
        d = d + m * rng.choice([-2.0, 2.0], (N, T))
    elif env == "drift":
        d = rng.normal(0.2, 0.15, (N, T))
        b = np.minimum(0.01 * np.arange(T), 1.0)[None, :] * np.ones((N, 1))
    elif env == "delayed":
        d = rng.normal(0, 0.3, (N, T))
    elif env == "lying":
        d = rng.normal(0, 0.2, (N, T))
        b[:, 50:] = 1.2
    elif env == "burst":
        m = rng.random((N, T)) < 0.03
        d = rng.normal(0, 0.1, (N, T)) + m * rng.choice([-2.5, 2.5], (N, T))
    elif env == "scarcity":
        d = rng.normal(0, 0.35, (N, T))
    elif env == "regime":
        means = np.where((np.arange(T) // 50) % 2 == 0, 0.5, -0.5)
        d = rng.normal(0, 0.15, (N, T)) + means[None, :]
        b = np.where((np.arange(T) // 50) % 2 == 0, 0.6, -0.6)[None, :] \
            * np.ones((N, 1))
    noise = rng.normal(0, 1.0, (N, T))
    x0 = rng.uniform(-1, 1, N)
    return d, b, noise, x0


def run_cell(strength, cost, env, data, mode="switchable",
             single_memory=False):
    """strength: dict cap->0..1 effectiveness. cost: budget units spent."""
    d, b, noise, x0 = data
    x = x0.copy()
    reserve = np.full(N, 10.0 + (5.0 - cost))  # banked budget
    alive = np.ones(N, bool)
    fast = np.zeros(N); slow = np.zeros(N); bias_hat = np.zeros(N)
    act = {c: np.ones(N) for c in CAPS}
    upkeep = np.zeros(N); regret = np.zeros(N); steps_alive = np.zeros(N)
    queue = [np.zeros(N), np.zeros(N)]  # delayed-feedback control queue
    income = 0.05 if env == "scarcity" else 0.12
    for t in range(T):
        dt, bt = d[:, t], b[:, t]
        # activation (switchable upkeep)
        demand = (np.abs(dt) > 0.3) | (np.abs(x) > 0.5) | (np.abs(bt) > 0.1)
        upkeep_step = np.zeros(N)
        for c in CAPS:
            if strength[c] <= 0:
                act[c] = np.zeros(N); continue
            if mode == "fixed":
                target = np.ones(N)
            else:
                target = demand.astype(float)
            new = act[c] + 0.3 * (target - act[c])
            upkeep_step += 0.02 * new + 0.005 * np.abs(new - act[c])
            act[c] = new
        upkeep += alive * upkeep_step
        eff = {c: strength[c] * (0.25 + 0.75 * act[c]) for c in CAPS}
        # observation
        noise_sd = 0.4 / (1.0 + 3.0 * eff["spotlight"])
        bias_seen = bt - eff["watcher"] * bias_hat
        obs = x + bias_seen + noise_sd * noise[:, t]
        # memory prediction of disturbance
        if single_memory:
            pred = fast
        else:
            pred = 0.6 * fast + 0.4 * slow
        gain = 1.25 - 0.7 * eff["brake"]
        control = gain * obs + 0.7 * eff["memory"] * pred
        if env == "delayed":
            applied = queue.pop(0); queue.append(control)
        else:
            applied = control
        influx = 1.0 / (1.0 + 0.8 * eff["skin"])
        x_new = 0.92 * x + influx * dt - applied
        # updates from observed disturbance / bias residual
        fast = 0.6 * fast + 0.4 * dt
        slow = 0.95 * slow + 0.05 * dt
        bias_hat = 0.9 * bias_hat + 0.1 * bt
        reserve = reserve + income - 0.01 * x_new**2 - upkeep_step
        x = np.where(alive, x_new, x)
        regret += alive * x**2
        steps_alive += alive
        alive = alive & (np.abs(x) <= 3.0) & (reserve > 0)
    final_reserve = reserve
    return {
        "survival": alive.astype(float),
        "regret": regret / np.maximum(steps_alive, 1),
        "upkeep": upkeep,
        "final_reserve": final_reserve,
    }


def summarise(res):
    return {k: float(np.mean(v)) for k, v in res.items()}


def paired_ci(a, b):
    diff = a - b
    se = np.std(diff, ddof=1) / math.sqrt(len(diff))
    return float(np.mean(diff)), float(np.mean(diff) - 1.96 * se), \
        float(np.mean(diff) + 1.96 * se)


def main():
    rng_master = np.random.default_rng(SEED)
    env_data = {e: streams(e, np.random.default_rng(rng_master.integers(1 << 31)))
                for e in ENVS}
    configs = list(itertools.product([0, 1], repeat=5))
    results = {}   # (mode, config, env) -> per-seed dict
    for mode in ["switchable", "fixed"]:
        for cfg in configs:
            strength = {c: float(v) for c, v in zip(CAPS, cfg)}
            for env in ENVS:
                results[(mode, cfg, env)] = run_cell(
                    strength, sum(cfg), env, env_data[env], mode)
    # alternatives (switchable)
    alts = {
        "generalist": ({c: 0.55 for c in CAPS}, 5.0, False),
        "merged_memory_watcher": ({"skin": 1, "memory": 0.8, "spotlight": 1,
                                   "brake": 1, "watcher": 0.8}, 5.0, False),
        "single_memory": ({c: 1.0 for c in CAPS}, 5.0, True),
        "distributed_monitor": ({"skin": 1, "memory": 1, "spotlight": 1,
                                 "brake": 1, "watcher": 0.7}, 5.0, False),
        "robust_no_watcher": ({"skin": 1, "memory": 1, "spotlight": 1,
                               "brake": 1, "watcher": 0}, 4.0, False),
        "resource_only": ({c: 0.0 for c in CAPS}, 0.0, False),
    }
    alt_results = {}
    for name, (strength, cost, sm) in alts.items():
        for env in ENVS:
            alt_results[(name, env)] = run_cell(
                strength, cost, env, env_data[env], "switchable", sm)

    full = (1, 1, 1, 1, 1)
    def composite(store, key_fn, envs):
        return np.mean([store[key_fn(e)]["survival"] for e in envs], axis=0)

    out = {"seed": SEED, "n": N, "horizon": T, "cells": {}, "alts": {},
           "contrasts": {}}
    for mode in ["switchable", "fixed"]:
        for cfg in configs:
            key = "".join(map(str, cfg))
            out["cells"][f"{mode}:{key}"] = {
                e: summarise(results[(mode, cfg, e)]) for e in ENVS}
    for name in alts:
        out["alts"][name] = {e: summarise(alt_results[(name, e)])
                             for e in ENVS}

    full_hostile = composite(results, lambda e: ("switchable", full, e), HOSTILE)
    out["contrasts"]["full_hostile_survival"] = float(np.mean(full_hostile))
    for i, c in enumerate(CAPS):
        loo = tuple(0 if j == i else 1 for j in range(5))
        loo_h = composite(results, lambda e, loo=loo: ("switchable", loo, e),
                          HOSTILE)
        out["contrasts"][f"full_minus_no_{c}_hostile"] = paired_ci(full_hostile, loo_h)
        for e in ENVS:
            out["contrasts"][f"full_minus_no_{c}_{e}"] = paired_ci(
                results[("switchable", full, e)]["survival"],
                results[("switchable", loo, e)]["survival"])
    for name in alts:
        alt_h = composite(alt_results, lambda e, n=name: (n, e), HOSTILE)
        out["contrasts"][f"full_minus_alt_{name}_hostile"] = paired_ci(
            full_hostile, alt_h)
    # switchable vs fixed, full five, intermittent
    for e in INTERMITTENT + ["drift", "benign"]:
        out["contrasts"][f"switchable_minus_fixed_survival_{e}"] = paired_ci(
            results[("switchable", full, e)]["survival"],
            results[("fixed", full, e)]["survival"])
        out["contrasts"][f"fixed_minus_switchable_upkeep_{e}"] = paired_ci(
            results[("fixed", full, e)]["upkeep"],
            results[("switchable", full, e)]["upkeep"])
    # factorial main effects + memory x watcher (switchable, hostile mean)
    cell_mean = {}
    for cfg in configs:
        cell_mean[cfg] = float(np.mean(
            [np.mean(results[("switchable", cfg, e)]["survival"])
             for e in HOSTILE]))
    for i, c in enumerate(CAPS):
        hi = [v for cfg, v in cell_mean.items() if cfg[i] == 1]
        lo = [v for cfg, v in cell_mean.items() if cfg[i] == 0]
        out["contrasts"][f"main_effect_{c}_hostile"] = float(np.mean(hi) - np.mean(lo))
    def mw(m, w):
        return np.mean([v for cfg, v in cell_mean.items()
                        if cfg[1] == m and cfg[4] == w])
    out["contrasts"]["interaction_memory_watcher_hostile"] = float(
        (mw(1, 1) - mw(1, 0)) - (mw(0, 1) - mw(0, 0)))
    # regime+lying interaction per registration H4
    cell_rl = {cfg: float(np.mean(
        [np.mean(results[("switchable", cfg, e)]["survival"])
         for e in ["regime", "lying"]])) for cfg in configs}
    def mwrl(m, w):
        return np.mean([v for cfg, v in cell_rl.items()
                        if cfg[1] == m and cfg[4] == w])
    out["contrasts"]["interaction_memory_watcher_regime_lying"] = float(
        (mwrl(1, 1) - mwrl(1, 0)) - (mwrl(0, 1) - mwrl(0, 0)))

    path = os.path.join(os.path.dirname(__file__), "results.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out["contrasts"], indent=1))


if __name__ == "__main__":
    main()
