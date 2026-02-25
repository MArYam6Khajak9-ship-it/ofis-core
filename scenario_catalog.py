"""
Scenario Catalog page.

This page lists all synthetic scenarios available in OFIS‑Core along with
their descriptions, deterministic seeds and the expected top cause when
running with the default number of wells.  The catalog helps operators
select scenarios and understand their purpose before running analyses.
"""

import streamlit as st
import pandas as pd

from ofis_core.data import generate_synthetic_cases
from ofis_core.validation import run_case
from ofis_core.seed_registry import get_seed


def show_scenario_catalog() -> None:
    """Render the scenario catalog page."""
    st.title("Scenario Catalog")
    st.markdown(
        """
        The following table lists all synthetic scenarios included in OFIS‑Core.
        Each scenario has a predefined seed ensuring deterministic results.
        Running a scenario with the default seed should produce the expected
        top cause listed here.
        """
    )
    cases = generate_synthetic_cases()
    rows = []
    for case in cases:
        name = case["name"]
        description = case.get("description", "")
        seed = get_seed(name)
        # Run once with default seed and 20 wells to determine expected top cause
        try:
            res = run_case(name, seed=seed, n_wells=20, with_summary=True)
            expected_top = res["summary"].get("top1_cause")
        except Exception:
            expected_top = "Error"
        rows.append({
            "Scenario": name,
            "Description": description,
            "Seed": seed,
            "Expected Top Cause": expected_top,
        })
    df = pd.DataFrame(rows)
    st.dataframe(df)
    st.markdown(
        "\n**Note:** The seeds listed here are defined in the central seed registry. "
        "Adjusting the seed will change the dataset but maintain reproducibility when rerun with the same seed."
    )