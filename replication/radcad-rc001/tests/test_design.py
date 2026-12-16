from __future__ import annotations

import unittest

from rc_study001.analysis import (
    clopper_pearson_interval,
    exact_mcnemar_pvalue,
    one_sided_binomial_upper,
    summarize_paired_mode_contrasts,
)
from rc_study001.model import p_environment, p_watcher
from rc_study001.sweeps import (
    ORGAN_FACTORS,
    build_factorial_parameters,
    build_mode_comparison_parameters,
)


class DesignTests(unittest.TestCase):
    def test_paired_mode_contrast_uses_shared_maintenance_outcome(self) -> None:
        rows = []
        modes = (
            "fixed_open_loop",
            "fixed_feedback",
            "unchecked_meta",
            "recursive_meta",
        )
        success_by_run = {
            1: {
                "fixed_open_loop": 0,
                "fixed_feedback": 1,
                "unchecked_meta": 1,
                "recursive_meta": 1,
            },
            2: {
                "fixed_open_loop": 0,
                "fixed_feedback": 0,
                "unchecked_meta": 1,
                "recursive_meta": 0,
            },
        }
        for run, outcomes in success_by_run.items():
            for mode in modes:
                success = outcomes[mode]
                rows.append(
                    {
                        "base_seed": "11",
                        "run": run,
                        "architecture_mode": mode,
                        "sustained_viability": success,
                        "identity_continuity": 1,
                        "regenerative_organization": 1,
                        "challenge_survival": 1,
                        "challenge_action_success": success,
                        "challenge_action_accuracy": 0.9 if success else 0.4,
                        "post_update_capacity": int(mode in ("unchecked_meta", "recursive_meta")),
                        "recursive_coherence_event": int(
                            success and mode in ("unchecked_meta", "recursive_meta")
                        ),
                    }
                )

        contrasts = summarize_paired_mode_contrasts(rows)
        overall = [row for row in contrasts if row["base_seed"] == "all"]
        by_candidate = {row["candidate_mode"]: row for row in overall}
        unchecked = by_candidate["unchecked_meta"]
        self.assertEqual(unchecked["n_pairs"], 2)
        self.assertEqual(unchecked["paired_maintenance_risk_difference"], 0.5)
        self.assertEqual(unchecked["candidate_only_maintenance_successes"], 1)
        self.assertEqual(unchecked["reference_only_maintenance_successes"], 0)
        self.assertEqual(unchecked["discordant_pairs"], 1)

    def test_exact_binomial_intervals_reflect_small_sample_uncertainty(self) -> None:
        lower, upper = clopper_pearson_interval(24, 24)
        self.assertAlmostEqual(lower, 0.8575, places=3)
        self.assertEqual(upper, 1.0)
        self.assertAlmostEqual(one_sided_binomial_upper(0, 24), 0.1173, places=3)
        self.assertEqual(exact_mcnemar_pvalue(0, 0), 1.0)
        self.assertEqual(exact_mcnemar_pvalue(1, 0), 1.0)
        self.assertEqual(exact_mcnemar_pvalue(8, 0), 0.0078125)

    def test_binary_design_has_64_unique_architectures(self) -> None:
        params, configurations = build_factorial_parameters()
        self.assertEqual(len(configurations), 64)
        self.assertEqual(len({tuple(row[name] for name in ORGAN_FACTORS) for row in configurations}), 64)
        for factor in ORGAN_FACTORS:
            self.assertEqual(len(params[factor]), 64)
            self.assertEqual(set(params[factor]), {0.0, 1.0})

    def test_mode_comparison_has_four_paired_arms(self) -> None:
        params, configurations = build_mode_comparison_parameters()
        self.assertEqual(len(configurations), 4)
        self.assertEqual(len(set(params["architecture_mode"])), 4)
        for factor in ORGAN_FACTORS:
            expected = 0.75 if factor == "q_spotlight" else 1.0
            self.assertEqual(params[factor], [expected] * 4)

    def test_environment_draw_is_repeatable_for_same_run_and_step(self) -> None:
        params, _ = build_factorial_parameters()
        scalar_params = {
            key: value[0] for key, value in params.items()
        }
        previous_state = {"step": 4, "run": 7}
        first = p_environment(scalar_params, 1, [], previous_state)
        second = p_environment(scalar_params, 1, [], previous_state)
        self.assertEqual(first, second)

    def test_environment_can_use_independent_per_step_challenge_schedules(self) -> None:
        params, _ = build_factorial_parameters()
        scalar_params = {key: value[0] for key, value in params.items()}
        scalar_params.update(
            {
                "challenge_start_step": 5,
                "challenge_shock_interval": 1,
                "challenge_hazard_schedule": (0.9, 0.1),
                "challenge_supply_schedule": (0.2, 0.8),
                "hazard_noise": 0.0,
                "supply_noise": 0.0,
            }
        )
        first = p_environment(
            scalar_params,
            1,
            [],
            {"step": 4, "run": 1},
        )
        second = p_environment(
            scalar_params,
            1,
            [],
            {"step": 5, "run": 1},
        )
        self.assertEqual((first["hazard"], first["supply"]), (0.9, 0.2))
        self.assertEqual((second["hazard"], second["supply"]), (0.1, 0.8))

    def test_watcher_uses_outcome_changes_without_evaluator_action_label(self) -> None:
        params, _ = build_factorial_parameters()
        scalar_params = {key: value[0] for key, value in params.items()}
        scalar_params["q_watcher"] = 1.0

        injury = p_watcher(
            scalar_params,
            1,
            [],
            {
                "integrity_change": -0.03,
                "resource_change": 0.10,
                "integrity_change_ema": 0.0,
                "resource_change_ema": 0.0,
                "hazard": 0.70,
                "prediction": 0.50,
                "action": 0,
                "step": 4,
                "run": 2,
            },
        )
        waste = p_watcher(
            scalar_params,
            1,
            [],
            {
                "integrity_change": 0.0,
                "resource_change": -0.40,
                "integrity_change_ema": 0.0,
                "resource_change_ema": 0.0,
                "hazard": 0.10,
                "prediction": 0.20,
                "action": 1,
                "step": 4,
                "run": 2,
            },
        )
        self.assertEqual(injury["verified_error"], 1.0)
        self.assertEqual(waste["verified_error"], -1.0)

        scalar_params["watcher_rule"] = "injury_only"
        injury_only = p_watcher(
            scalar_params,
            1,
            [],
            {
                "integrity_change": 0.0,
                "resource_change": -0.40,
                "integrity_change_ema": 0.0,
                "resource_change_ema": 0.0,
                "hazard": 0.10,
                "prediction": 0.20,
                "action": 1,
                "step": 4,
                "run": 2,
            },
        )
        self.assertEqual(injury_only["verified_error"], 0.0)

        scalar_params["watcher_rule"] = "trend"
        trend = p_watcher(
            scalar_params,
            1,
            [],
            {
                "integrity_change": -0.01,
                "resource_change": 0.10,
                "integrity_change_ema": -0.04,
                "resource_change_ema": 0.0,
                "hazard": 0.70,
                "prediction": 0.50,
                "action": 0,
                "step": 4,
                "run": 2,
            },
        )
        self.assertEqual(trend["verified_error"], 1.0)


if __name__ == "__main__":
    unittest.main()
