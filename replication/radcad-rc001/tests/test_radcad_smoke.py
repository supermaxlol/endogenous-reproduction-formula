from __future__ import annotations

import unittest

from radcad import Simulation

from rc_study001.analysis import summarize_trajectories
from rc_study001.model import STATE_UPDATE_BLOCKS, build_model
from rc_study001.sweeps import build_mode_comparison_parameters


class RadCADSmokeTests(unittest.TestCase):
    def test_small_simulation_returns_finite_state_and_summary(self) -> None:
        params, configurations = build_mode_comparison_parameters(base_seed=17)
        raw_rows = Simulation(
            model=build_model(params),
            timesteps=63,
            runs=2,
        ).run()

        self.assertGreater(len(raw_rows), 0)
        self.assertTrue(all("resources" in row for row in raw_rows))
        self.assertTrue(all("run" in row and "subset" in row for row in raw_rows))

        summaries = summarize_trajectories(
            raw_rows,
            configurations,
            substeps=len(STATE_UPDATE_BLOCKS),
        )
        self.assertEqual(len(summaries), 4 * 2)
        for summary in summaries:
            self.assertGreaterEqual(summary["minimum_resources"], 0.0)
            self.assertGreaterEqual(summary["minimum_integrity"], 0.0)
            self.assertLessEqual(summary["minimum_integrity"], 1.0)
            self.assertEqual(summary["challenge_steps"], 3)
            self.assertGreaterEqual(summary["challenge_action_accuracy"], 0.0)
            self.assertLessEqual(summary["challenge_action_accuracy"], 1.0)


if __name__ == "__main__":
    unittest.main()
