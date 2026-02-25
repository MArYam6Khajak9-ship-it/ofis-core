import unittest
import pandas as pd

from ofis_core.triage import prioritize_wells


class TestSeverityBands(unittest.TestCase):
    """Tests for severity band assignment in triage results."""

    def test_severity_band_assignment(self) -> None:
        """
        Ensure wells are classified into Critical, High, Medium, and Low bands
        based on their priority scores relative to the maximum score.
        """
        # Construct data with identical cause weight (assume rule weight=1.0)
        data = pd.DataFrame(
            {
                "well_id": ["W1", "W2", "W3", "W4"],
                "downtime_reason": [
                    "Pipeline Blockage",
                    "Pipeline Blockage",
                    "Pipeline Blockage",
                    "Pipeline Blockage",
                ],
                # Lost production such that priority_score ratios are
                # 1.0, 0.6, 0.2, 0.05 relative to max
                "lost_production": [100.0, 60.0, 20.0, 5.0],
                "expected_production": [1000.0, 1000.0, 1000.0, 1000.0],
                "current_production": [900.0, 940.0, 980.0, 995.0],
            }
        )
        triage_df = prioritize_wells(data, diagnoses=None)
        # Triage sorts descending by priority_score, so order corresponds to scores
        expected_bands = ["Critical", "High", "Medium", "Low"]
        actual_bands = list(triage_df["severity_band"])
        self.assertEqual(actual_bands, expected_bands)
