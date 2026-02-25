import unittest
import pandas as pd

from ofis_core.triage import prioritize_wells
from ofis_core.rules.triage_rules import get_priority_rules


class TestTriage(unittest.TestCase):
    """Unit tests for the triage engine."""

    def test_priority_ordering(self) -> None:
        """Check that wells are ordered by weighted lost production."""
        # Construct a dataset with four wells and two causes
        data = pd.DataFrame(
            {
                "well_id": ["W1", "W2", "W3", "W4"],
                "downtime_reason": [
                    "Pipeline Blockage",  # weight 1.0
                    "Reservoir Depletion",  # weight 0.3
                    "Pipeline Blockage",
                    "Reservoir Depletion",
                ],
                "lost_production": [100, 100, 50, 50],
                "expected_production": [1000, 1000, 1000, 1000],
                "current_production": [900, 900, 950, 950],
            }
        )

        # Determine expected ordering based on weight * lost_production
        rules = get_priority_rules()
        expected_scores = []
        for i, row in data.iterrows():
            weight = rules[row["downtime_reason"]]["weight"]
            expected_scores.append(row["lost_production"] * weight)
        # Sorting indexes by descending expected score
        expected_order = [x for x, _ in sorted(enumerate(expected_scores), key=lambda t: t[1], reverse=True)]

        triage = prioritize_wells(data, diagnoses=None)  # diagnoses not used
        # Compose actual order: find index of each prioritized well in original dataframe
        actual_order = [data.index[data["well_id"] == wid][0] for wid in triage["well_id"]]

        self.assertEqual(actual_order, expected_order)