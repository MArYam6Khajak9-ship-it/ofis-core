import unittest
import pandas as pd

from ofis_core.diagnosis import diagnose_production
from ofis_core.triage import prioritize_wells
from ofis_core.metrics import generate_validation_summary


class TestValidationMetrics(unittest.TestCase):
    """Tests for the validation summary metrics."""

    def test_metrics_consistency(self) -> None:
        """
        Validate that the summary produced by generate_validation_summary
        contains correct values and consistency checks.
        """
        # Create a simple dataset with three wells and distinct causes
        data = pd.DataFrame(
            {
                "well_id": ["W1", "W2", "W3"],
                "downtime_reason": [
                    "Pipeline Blockage",
                    "Reservoir Depletion",
                    "Mechanical Failure",
                ],
                "lost_production": [100.0, 50.0, 50.0],
                "expected_production": [1000.0, 1000.0, 1000.0],
                "current_production": [900.0, 950.0, 950.0],
            }
        )
        diagnoses = diagnose_production(data, top_n=3)
        triage_df = prioritize_wells(data, diagnoses)
        summary = generate_validation_summary(data, diagnoses, triage_df)

        # Check basic counts
        self.assertEqual(summary["total_wells"], 3)
        self.assertEqual(summary["total_lost_production"], 200)

        # Top1 cause should be Pipeline Blockage (highest weighted loss)
        self.assertEqual(summary["top1_cause"], "Pipeline Blockage")

        # Scores should sum to ~1 and be flagged consistent
        self.assertAlmostEqual(summary["scores_sum"], 1.0, places=5)
        self.assertTrue(summary["scores_consistent"])

        # Number of critical wells should match severity classification
        # Only W1 should be critical since its lost production is highest
        self.assertEqual(summary["num_critical_wells"], 1)

        # Cause shares should correspond to lost_production / total_lost_production
        shares = {entry["cause"]: entry["share"] for entry in summary["cause_shares"]}
        expected_shares = {
            "Pipeline Blockage": 100.0 / 200.0,
            "Reservoir Depletion": 50.0 / 200.0,
            "Mechanical Failure": 50.0 / 200.0,
        }
        for cause, expected_share in expected_shares.items():
            self.assertAlmostEqual(shares[cause], expected_share, places=5)
