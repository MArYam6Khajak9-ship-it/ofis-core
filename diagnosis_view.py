"""
Diagnosis page for the OFIS‑Core Streamlit app.

This page allows users to generate synthetic production data and view
diagnostic summaries. It demonstrates the rule‑based diagnosis engine.
"""

import streamlit as st
import pandas as pd

from ofis_core.data import generate_production_data
from ofis_core.diagnosis import diagnose_production


def show_diagnosis() -> None:
    """Render the diagnosis page."""
    st.header("Production Diagnosis")
    st.write(
        "Generate a synthetic production dataset and identify top causes of lost production."
    )

    n_wells = st.slider("Number of wells", min_value=5, max_value=50, value=20)
    if st.button("Generate Data & Diagnose"):
        data = generate_production_data(n_wells=n_wells)
        diagnoses = diagnose_production(data)
        st.subheader("Synthetic Data")
        st.dataframe(data)
        st.subheader("Diagnostic Summary")
        st.dataframe(diagnoses)
        st.info("Diagnoses computed using rule‑based logic with explanations for each cause.")
    else:
        st.info("Adjust the number of wells and click the button to run a diagnosis.")