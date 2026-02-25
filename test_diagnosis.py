import unittest
import pandas as pd

from ofis_core.diagnosis import diagnose_production
from ofis_core.rules.triage_rules import get_priority_rules


class TestDiagnosis(unittest.TestCase):
    """Unit tests for the diagnosis engine."""

    def test_weighted_normalized_scores(self) -> None:
        """Verify that weighted scores are computed and normalized correctly."""
        # Create a dataset with three distinct causes
        data = pd.DataFrame(
            {
                "well_id": ["W1", "W2", "W3"],
                "downtime_reason": [
                    "Pipeline Blockage",
                    "Reservoir Depletion",
                    "Mechanical Failure",
                ],
                "lost_production": [100, 50, 50],
                "expected_production": [1000, 1000, 1000],
                "current_production": [900, 950, 950],
            }
        )

        diag = diagnose_production(data, top_n=3)

        # Expected weighted losses using triage weights
        rules = get_priority_rules()
        expected_weighted = {
            "Pipeline Blockage": 100 * rules["Pipeline Blockage"]["weight"],
            "Reservoir Depletion": 50 * rules["Reservoir Depletion"]["weight"],
            "Mechanical Failure": 50 * rules["Mechanical Failure"]["weight"],
        }
        total = sum(expected_weighted.values())
        expected_scores = {
            cause: weight / total for cause, weight in expected_weighted.items()
        }

        # Check that the diagnosis output contains correct causes and scores
        self.assertEqual(len(diag), 3)
        for _, row in diag.iterrows():
            cause = row["cause"]
            # Weighted loss should match expected within tolerance
            self.assertAlmostEqual(
                row["weighted_loss"], expected_weighted[cause], places=5
            )
            # Score should match normalized value within tolerance
            self.assertAlmostEqual(row["score"], expected_scores[cause], places=5)

        # Ensure that scores sum to 1
        self.assertAlmostEqual(diag["score"].sum(), 1.0, places=5)
