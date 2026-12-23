import math
import random
import unittest

from culture_study.core import (
    COMPONENTS,
    DEMO_BUDGET,
    ENV_A,
    ENV_B,
    GENERATIONS,
    LEARNERS,
    POLICIES,
    SEEDS,
    SHIFT_GENERATION,
    choose_demo,
    flip_one_bit,
    known_discovery_loss_trace,
    payoff,
    run_all_populations,
    simulate_population,
    weights_for_generation,
)


class CultureCoreTests(unittest.TestCase):
    def test_payoff_and_environment_optima(self):
        self.assertEqual(payoff((1, 1, 1, 0, 0, 0), ENV_A), 12.0)
        self.assertEqual(payoff((0, 0, 0, 1, 1, 1), ENV_B), 12.0)
        self.assertEqual(payoff((1, 1, 1, 0, 0, 0), ENV_B), -6.0)
        self.assertEqual(weights_for_generation(SHIFT_GENERATION), ENV_A)
        self.assertEqual(weights_for_generation(SHIFT_GENERATION + 1), ENV_B)
        self.assertEqual(ENV_A[:3], (5.0, 4.0, 3.0))
        self.assertEqual(ENV_B[3:], (5.0, 4.0, 3.0))
        with self.assertRaises(ValueError):
            payoff((1, 1), ENV_A)

    def test_flip_one_bit_is_deterministic_and_changes_one_bit(self):
        first = flip_one_bit((0, 0, 0, 0, 0, 0), random.Random(7))
        second = flip_one_bit((0, 0, 0, 0, 0, 0), random.Random(7))
        self.assertEqual(first, second)
        self.assertEqual(sum(first), 1)
        self.assertEqual(len(first), COMPONENTS)

    def test_demo_choosers(self):
        demos = [
            {"artifact": (1, 0, 0, 0, 0, 0), "prestige": 2.0, "owner": 0},
            {"artifact": (0, 1, 1, 0, 0, 0), "prestige": 0.5, "owner": 1},
        ]
        prestige_choice = choose_demo(demos, "prestige_bias", ENV_A)
        payoff_choice = choose_demo(demos, "payoff_biased_copying", ENV_A)
        self.assertEqual(prestige_choice["owner"], 0)
        self.assertEqual(payoff_choice["owner"], 1)
        demos[1]["artifact"] = (1, 1, 0, 0, 0, 0)
        self.assertEqual(choose_demo(demos, "payoff_biased_copying", ENV_A)["owner"], 1)
        self.assertEqual(choose_demo(demos, "prestige_bias", ENV_A)["owner"], 0)
        with self.assertRaises(ValueError):
            choose_demo(demos, "individual_search", ENV_A)

    def test_known_discovery_loss_trace(self):
        trace = known_discovery_loss_trace()
        self.assertTrue(trace["checks"]["known_discovery_and_loss_replayed"])
        self.assertTrue(trace["checks"]["discovery_increases_payoff"])
        self.assertTrue(trace["checks"]["retained_improvement_kept"])
        self.assertTrue(trace["checks"]["prestige_loss_decreases_payoff"])
        self.assertTrue(trace["checks"]["loss_chosen_by_higher_prestige"])
        self.assertEqual([event["payoff_env_a"] for event in trace["events"]], [0.0, 5.0, 5.0, 3.0])
        self.assertEqual(trace, known_discovery_loss_trace())

    def test_population_determinism_and_demo_budget(self):
        for policy in POLICIES:
            first = simulate_population(policy, 0)
            second = simulate_population(policy, 0)
            self.assertEqual(first, second)
            self.assertEqual(first["demonstrations_per_learner"], DEMO_BUDGET)
            self.assertEqual(first["demonstration_events"], LEARNERS * GENERATIONS * DEMO_BUDGET)
            self.assertTrue(math.isfinite(first["final_env_b_mean_payoff"]))
            self.assertGreaterEqual(first["independent_rediscoveries"], 0)
            self.assertEqual(first["shift_generation"], SHIFT_GENERATION)
        with self.assertRaises(ValueError):
            simulate_population("unknown", 0)

    def test_all_populations_schema(self):
        rows = run_all_populations()
        self.assertEqual(len(rows), len(POLICIES) * SEEDS)
        self.assertEqual({row["policy"] for row in rows}, set(POLICIES))
        self.assertTrue(all(row["demonstration_events"] == LEARNERS * GENERATIONS * DEMO_BUDGET for row in rows))


if __name__ == "__main__":
    unittest.main()
