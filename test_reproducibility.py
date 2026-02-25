import unittest

import pandas as pd

from ofis_core.validation import run_case
from ofis_core.seed_registry import get_seed


class TestReproducibility(unittest.TestCase):
    """Tests ensuring deterministic reproducibility across runs with the same seed."""

    def test_run_case_determinism(self) -> None:
        """
        Running the same scenario twice with the same seed should yield identical
        diagnostic and triage results.  This ensures reproducibility required for
        operator demos.
        """
        case_name = "Normal Operation"
        seed = get_seed(case_name)
        res1 = run_case(case_name, seed=seed, n_wells=10, with_summary=True)
        res2 = run_case(case_name, seed=seed, n_wells=10, with_summary=True)
        # Compare diagnosis and triage dataframes for equality
        self.assertTrue(res1["diagnoses"].equals(res2["diagnoses"]))
        self.assertTrue(res1["triage"].equals(res2["triage"]))
        # Summary should also match
        self.assertEqual(res1["summary"], res2["summary"])