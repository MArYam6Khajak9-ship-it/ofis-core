import unittest

from ofis_core.data import generate_synthetic_cases


class TestSyntheticCases(unittest.TestCase):
    """Ensure the synthetic case generator returns a diverse set of scenarios."""

    def test_case_count(self) -> None:
        cases = generate_synthetic_cases()
        # There should be at least 10 cases for validation lab
        self.assertGreaterEqual(len(cases), 10)
