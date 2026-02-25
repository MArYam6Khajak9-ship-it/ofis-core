import unittest
import tempfile
from pathlib import Path
import pandas as pd

from ofis_core.validation import run_case
from ofis_core.export_utils import export_results


class TestExportSchema(unittest.TestCase):
    """Tests verifying the schema of exported CSV files."""

    def test_export_columns(self) -> None:
        """
        Exported diagnosis, triage and recommendations CSV files should contain
        the expected columns matching the corresponding DataFrames.
        """
        # Run a simple scenario
        case_name = "Normal Operation"
        res = run_case(case_name, seed=100, n_wells=5, with_summary=True)
        # Export to a temporary directory
        with tempfile.TemporaryDirectory() as tmpdir:
            export_results(res, Path(tmpdir), prefix="test")
            # Read exported CSVs and compare column names
            diag_path = Path(tmpdir) / "test_diagnoses.csv"
            triage_path = Path(tmpdir) / "test_triage.csv"
            rec_path = Path(tmpdir) / "test_recommendations.csv"
            # Ensure files exist
            self.assertTrue(diag_path.exists())
            self.assertTrue(triage_path.exists())
            self.assertTrue(rec_path.exists())
            diag_df = pd.read_csv(diag_path)
            triage_df = pd.read_csv(triage_path)
            rec_df = pd.read_csv(rec_path)
            # Columns should match the original results
            self.assertListEqual(list(diag_df.columns), list(res["diagnoses"].columns))
            self.assertListEqual(list(triage_df.columns), list(res["triage"].columns))
            self.assertListEqual(list(rec_df.columns), list(res["recommendations"].columns))