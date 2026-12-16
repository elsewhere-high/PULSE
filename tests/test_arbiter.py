import tempfile
from pathlib import Path
import unittest

from pulse.arbiter_report import evaluate_policy_arbitration, write_arbiter_bundle


class ArbiterReportTests(unittest.TestCase):
    def test_arbitration_selects_non_spillback_winner(self) -> None:
        scorecard = evaluate_policy_arbitration()
        self.assertEqual(scorecard["demand"], 1000)
        self.assertEqual(len(scorecard["policies"]), 3)
        self.assertGreater(scorecard["queue_reduction_vs_baseline"], 100.0)
        self.assertGreater(scorecard["oscillation_reduction_vs_baseline"], 0.05)

    def test_write_arbiter_bundle_creates_report_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            write_arbiter_bundle(out)
            for name in (
                "arbiter_scorecard.json",
                "arbiter_report.md",
                "index.html",
                "queue_response.svg",
                "demand_boundary.svg",
            ):
                self.assertTrue((out / name).is_file(), f"missing {name}")


if __name__ == "__main__":
    unittest.main()
