import json
import tempfile
import unittest
from pathlib import Path

from culture_study import study
from culture_study.core import DEMO_BUDGET, GENERATIONS, LEARNERS, POLICIES, SEEDS


class CultureStudyTests(unittest.TestCase):
    def test_protocol_declares_equal_demo_budget_and_boundary(self):
        protocol = study.collect_protocol()
        self.assertEqual(protocol["pinned_design"]["learners"], LEARNERS)
        self.assertEqual(protocol["pinned_design"]["generations"], GENERATIONS)
        self.assertEqual(protocol["pinned_design"]["demo_budget"], DEMO_BUDGET)
        self.assertEqual(protocol["comparison"]["policies"], list(POLICIES))
        joined = " ".join(protocol["limitations"])
        self.assertIn("Synthetic", joined)
        self.assertIn("transmission", joined)
        self.assertIn("No remote", protocol["release_boundary"])

    def test_generate_and_verify_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "evidence"
            study.generate_all(target)
            analysis = json.loads((target / "analysis.json").read_text())
            rows = json.loads((target / "population-results.json").read_text())
            gate = analysis["gate_checks"]
            self.assertTrue(gate["pilot_gate_satisfied"])
            self.assertTrue(gate["equal_demonstration_budgets"])
            self.assertTrue(gate["all_metrics_finite"])
            self.assertTrue(gate["known_discovery_and_loss_replayed"])
            self.assertTrue(gate["independent_rediscoveries_tracked"])
            self.assertEqual(gate["rows"], len(POLICIES) * SEEDS)
            self.assertEqual(len(rows), gate["rows"])
            self.assertEqual(set(analysis["policies"]), set(POLICIES))
            self.assertIn("payoff_biased_copying_minus_individual_search", analysis["pairwise_mean_differences"])
            old = study.EVIDENCE_DIR
            try:
                study.EVIDENCE_DIR = target
                result = study.verify_existing()
                self.assertTrue(result["ok"])
                self.assertEqual(result["replayed_files"], 5)
            finally:
                study.EVIDENCE_DIR = old


if __name__ == "__main__":
    unittest.main()
