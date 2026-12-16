#!/usr/bin/env python3
"""Study 111 (T8): mixed-timescale environments (frozen).

Registration: formula repo PREREGISTRATION_MEMORY_MIXED.md (committed
with this script's SHA-256 BEFORE this run). Studies 109-110 closed
the dual-rate line in single-timescale environments (fixed equal
weights and expert weights both lost to single EMA where regimes
persist). This study tests the timescale-separation claim on its
home turf: episodes whose regime persistence itself alternates
between fast and slow blocks. Policies are IDENTICAL to Study 110
(adaptive expert weighting unchanged -- no retuning).

Environment per episode (T=2000, burn-in 100):
  4 blocks of 500 steps; block types alternate fast (mean regime
  duration D=5) / slow (D=250); starting block type drawn per
  episode (coin flip). Regime value carries across block boundaries;
  within a block switches w.p. 1/D_block per step.
  Hidden arm: cue accuracy q=0.75. Observable arm: exact cues.
  reward = match - upkeep (single 0.02, duals 0.04 per step active).
Policies (paired streams): reactive; single EMA alpha=0.1;
fixeddual (fast 0.3/slow 0.02, weights 0.5/0.5);
adaptdual (Study 110 expert weighting verbatim: accuracy EMAs
decay 0.99 init 0.5, w_slow = sigmoid((a_slow-a_fast)/0.02)).
200 episodes per arm (hidden/observable); master seed 20261219.
Per-policy net scores split by block type (fast/slow steps,
post burn-in) for descriptive reading.

REGISTERED CRITERIA (computed exactly here):
  C1: hidden mixed: adaptdual net benefit vs reactive >
      single net benefit, paired 95% CI of (adaptdual-single)
      excludes 0 above.
  C2: hidden mixed: adaptdual net > fixeddual net, paired 95% CI
      of (adaptdual-fixeddual) excludes 0 above.
  C3: observable mixed: adaptdual net benefit <= 0.005 (point est).
VERDICT = C1 and C2 and C3. All cells reported regardless.

Usage: memory_mixed_sweep.py <out.json>
       memory_mixed_sweep.py --self-test <out.json>
"""
import json
import math
import random
import sys

T_STEPS = 2000
BLOCK_LEN = 500
D_FAST = 5
D_SLOW = 250
BURN = 100
EPISODES = 200
Q_HIDDEN = 0.75
UPKEEP_SINGLE = 0.02
UPKEEP_DUAL = 0.04
ALPHA_SINGLE = 0.1
ALPHA_FAST = 0.3
ALPHA_SLOW = 0.02
ACC_DECAY = 0.99
TEMP = 0.02
MASTER_SEED = 20261219


def gen_episode(rng, observable):
    """Return (R, X, block) with block[t] in {0=fast,1=slow}."""
    start_slow = rng.random() < 0.5
    R = []
    r = rng.randint(0, 1)
    for b in range(T_STEPS // BLOCK_LEN):
        is_slow = start_slow if b % 2 == 0 else (not start_slow)
        D = D_SLOW if is_slow else D_FAST
        p = 1.0 / D
        for _ in range(BLOCK_LEN):
            if rng.random() < p:
                r = 1 - r
            R.append(r)
    block = []
    for b in range(T_STEPS // BLOCK_LEN):
        is_slow = start_slow if b % 2 == 0 else (not start_slow)
        block.extend([1 if is_slow else 0] * BLOCK_LEN)
    X = []
    for r_t in R:
        if observable:
            X.append(r_t)
        else:
            X.append(r_t if rng.random() < Q_HIDDEN else 1 - r_t)
    return R, X, block


def run_policies(R, X, block):
    """Return dict policy -> dict with net/gross sums and fast/slow splits."""
    T = len(R)
    def blank():
        return {"net": 0.0, "gross": 0.0, "net_fast": 0.0, "net_slow": 0.0,
                "n_fast": 0, "n_slow": 0}
    out = {"reactive": blank(), "single": blank(), "fixeddual": blank(), "adaptdual": blank()}
    # reactive
    o = out["reactive"]
    for t in range(BURN, T):
        rew = 1.0 if X[t] == R[t] else 0.0
        o["net"] += rew; o["gross"] += rew
        if block[t] == 0:
            o["net_fast"] += rew; o["n_fast"] += 1
        else:
            o["net_slow"] += rew; o["n_slow"] += 1
    # single EMA
    o = out["single"]; m = float(X[0])
    for t in range(T):
        m = (1 - ALPHA_SINGLE) * m + ALPHA_SINGLE * X[t]
        if t >= BURN:
            a = 1 if m >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            o["gross"] += rew; o["net"] += rew - UPKEEP_SINGLE
            if block[t] == 0:
                o["net_fast"] += rew - UPKEEP_SINGLE; o["n_fast"] += 1
            else:
                o["net_slow"] += rew - UPKEEP_SINGLE; o["n_slow"] += 1
    # fixed dual
    o = out["fixeddual"]; mf = float(X[0]); ms = float(X[0])
    for t in range(T):
        mf = (1 - ALPHA_FAST) * mf + ALPHA_FAST * X[t]
        ms = (1 - ALPHA_SLOW) * ms + ALPHA_SLOW * X[t]
        if t >= BURN:
            a = 1 if 0.5 * mf + 0.5 * ms >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            o["gross"] += rew; o["net"] += rew - UPKEEP_DUAL
            if block[t] == 0:
                o["net_fast"] += rew - UPKEEP_DUAL; o["n_fast"] += 1
            else:
                o["net_slow"] += rew - UPKEEP_DUAL; o["n_slow"] += 1
    # adaptive dual (Study 110 verbatim)
    o = out["adaptdual"]; mf = float(X[0]); ms = float(X[0])
    af = aslow = 0.5; prev_f = prev_s = None
    w_fast_sum = w_slow_sum = 0.0
    for t in range(T):
        mf = (1 - ALPHA_FAST) * mf + ALPHA_FAST * X[t]
        ms = (1 - ALPHA_SLOW) * ms + ALPHA_SLOW * X[t]
        fa = 1 if mf >= 0.5 else 0
        sa = 1 if ms >= 0.5 else 0
        if t >= 1 and prev_f is not None:
            af = ACC_DECAY * af + (1 - ACC_DECAY) * (1.0 if prev_f == X[t] else 0.0)
            aslow = ACC_DECAY * aslow + (1 - ACC_DECAY) * (1.0 if prev_s == X[t] else 0.0)
        prev_f, prev_s = fa, sa
        w_slow = 1.0 / (1.0 + math.exp(-max(-35.0, min(35.0, (aslow - af) / TEMP))))
        if t >= BURN:
            m = (1 - w_slow) * mf + w_slow * ms
            a = 1 if m >= 0.5 else 0
            rew = 1.0 if a == R[t] else 0.0
            o["gross"] += rew; o["net"] += rew - UPKEEP_DUAL
            if block[t] == 0:
                o["net_fast"] += rew - UPKEEP_DUAL; o["n_fast"] += 1; w_fast_sum += w_slow
            else:
                o["net_slow"] += rew - UPKEEP_DUAL; o["n_slow"] += 1; w_slow_sum += w_slow
    out["_w_slow_by_block"] = {
        "fast_mean": (w_fast_sum / o["n_fast"]) if o["n_fast"] else None,
        "slow_mean": (w_slow_sum / o["n_slow"]) if o["n_slow"] else None,
    }
    return out


def _paired_ci(diffs):
    md = sum(diffs) / len(diffs)
    var = sum((x - md) ** 2 for x in diffs) / (len(diffs) - 1)
    se = math.sqrt(var / len(diffs))
    return md, [md - 1.96 * se, md + 1.96 * se]


def analyse():
    arms = {}
    for observable in (False, True):
        seed_int = MASTER_SEED * 1000 + (1 if observable else 0)
        rng = random.Random(seed_int)
        scores = {"reactive": [], "single": [], "fixeddual": [], "adaptdual": []}
        gross = {"reactive": [], "single": [], "fixeddual": [], "adaptdual": []}
        block_net = {p: {"fast": [], "slow": []} for p in scores}
        w_by_block = {"fast": [], "slow": []}
        for _ in range(EPISODES):
            R, X, block = gen_episode(rng, observable)
            res = run_policies(R, X, block)
            n = T_STEPS - BURN
            for pol in scores:
                scores[pol].append(res[pol]["net"] / n)
                gross[pol].append(res[pol]["gross"] / n)
                o = res[pol]
                block_net[pol]["fast"].append(o["net_fast"] / o["n_fast"] if o["n_fast"] else 0.0)
                block_net[pol]["slow"].append(o["net_slow"] / o["n_slow"] if o["n_slow"] else 0.0)
            w_by_block["fast"].append(res["_w_slow_by_block"]["fast_mean"])
            w_by_block["slow"].append(res["_w_slow_by_block"]["slow_mean"])
        arm = {"reactive_mean_net": sum(scores["reactive"]) / EPISODES,
               "mean_w_slow_by_block": {k: sum(v) / len(v) for k, v in w_by_block.items()}}
        for pol in ("single", "fixeddual", "adaptdual"):
            diffs = [a - b for a, b in zip(scores[pol], scores["reactive"])]
            md, ci = _paired_ci(diffs)
            gdiffs = [a - b for a, b in zip(gross[pol], gross["reactive"])]
            arm[pol] = {"net_benefit": md, "net_benefit_ci95": ci,
                        "gross_benefit": sum(gdiffs) / len(gdiffs),
                        "mean_net_fast_blocks": sum(block_net[pol]["fast"]) / EPISODES,
                        "mean_net_slow_blocks": sum(block_net[pol]["slow"]) / EPISODES}
        for other in ("single", "fixeddual"):
            dd = [a - b for a, b in zip(scores["adaptdual"], scores[other])]
            md, ci = _paired_ci(dd)
            arm[f"adapt_minus_{other}_net"] = md
            arm[f"adapt_minus_{other}_ci95"] = ci
        # reactive block means for context
        arm["reactive_mean_net_fast_blocks"] = sum(block_net["reactive"]["fast"]) / EPISODES
        arm["reactive_mean_net_slow_blocks"] = sum(block_net["reactive"]["slow"]) / EPISODES
        arms["obs" if observable else "hid"] = arm
    hid = arms["hid"]
    C1 = hid["adapt_minus_single_net"] > 0 and hid["adapt_minus_single_ci95"][0] > 0
    C2 = hid["adapt_minus_fixeddual_net"] > 0 and hid["adapt_minus_fixeddual_ci95"][0] > 0
    C3 = arms["obs"]["adaptdual"]["net_benefit"] <= 0.005
    return {
        "config": {"T": T_STEPS, "block_len": BLOCK_LEN, "D_fast": D_FAST, "D_slow": D_SLOW,
                   "burn": BURN, "episodes": EPISODES, "q_hidden": Q_HIDDEN,
                   "alpha_single": ALPHA_SINGLE, "alpha_fast": ALPHA_FAST,
                   "alpha_slow": ALPHA_SLOW, "acc_decay": ACC_DECAY, "temp": TEMP,
                   "upkeep_single": UPKEEP_SINGLE, "upkeep_dual": UPKEEP_DUAL,
                   "master_seed": MASTER_SEED},
        "arms": arms,
        "criteria": {"C1_adapt_gt_single_hidden": bool(C1),
                     "C2_adapt_gt_fixeddual_hidden": bool(C2),
                     "C3_observable_redundancy": bool(C3),
                     "verdict_C1_and_C2_and_C3": bool(C1 and C2 and C3)},
    }


def self_test(out_path):
    # (a) persistent bursty cues, all-slow labels: w_slow tail > 0.5,
    #     adaptive gross > reactive (as Study 110 synthetic a).
    R = [1] * 400
    pat = [1, 1, 0, 1, 0, 0, 1, 1]
    X = [pat[i % 8] for i in range(400)]
    block_slow = [1] * 400
    res = run_policies(R, X, block_slow)
    n = 400 - BURN
    react = res["reactive"]["gross"] / n
    adapt_gross = res["adaptdual"]["gross"] / n
    assert adapt_gross > react, (react, adapt_gross)
    assert res["_w_slow_by_block"]["slow_mean"] > 0.5, res["_w_slow_by_block"]
    # (b) block-2 exact regimes, all-fast labels: w_slow(fast) < 0.5 (as 110b).
    R2 = [(i // 2) % 2 for i in range(400)]
    res2 = run_policies(R2, R2, [0] * 400)
    assert res2["_w_slow_by_block"]["fast_mean"] < 0.5, res2["_w_slow_by_block"]
    with open(out_path, "w") as fh:
        json.dump({"self_test": "PASS", "persistent_reactive_gross": react,
                   "persistent_adapt_gross": adapt_gross,
                   "persistent_w_slow": res["_w_slow_by_block"]["slow_mean"],
                   "block2_w_slow_faststeps": res2["_w_slow_by_block"]["fast_mean"]}, fh)
    print("SELF-TEST PASS", react, adapt_gross,
          res["_w_slow_by_block"], res2["_w_slow_by_block"])


def main():
    args = sys.argv[1:]
    if args and args[0] == "--self-test":
        self_test(args[1]); return
    res = analyse()
    with open(args[0], "w") as fh:
        json.dump(res, fh, indent=2)
    for arm_name in ("hid", "obs"):
        c = res["arms"][arm_name]
        print(arm_name, "react=%.4f" % c["reactive_mean_net"],
              "single=%.4f" % c["single"]["net_benefit"],
              "fixeddual=%.4f" % c["fixeddual"]["net_benefit"],
              "adapt=%.4f" % c["adaptdual"]["net_benefit"],
              "w_slow_by_block=", {k: round(v, 3) for k, v in c["mean_w_slow_by_block"].items()})
    print("CRITERIA", res["criteria"])
    print("WROTE", args[0])


if __name__ == "__main__":
    main()
