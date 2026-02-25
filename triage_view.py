"""
Triage page for the OFIS‑Core Streamlit app.

This page demonstrates how wells are prioritized based on lost production
and cause severity. Users can generate synthetic data and view the computed
priority scores.
"""

import streamlit as st

from ofis_core.data import generate_production_data
from ofis_core.diagnosis import diagnose_production
from ofis_core.triage import prioritize_wells


def show_triage() -> None:
    """Render the triage page."""
    st.header("Field Triage Prioritization")
    st.write(
        "Generate synthetic data, perform diagnosis, and rank wells based on "
        "priority scores. Higher scores indicate wells that should be addressed first."
    )

    n_wells = st.slider("Number of wells", min_value=5, max_value=50, value=20)
    top_n = st.slider("Number of wells to display", min_value=5, max_value=n_wells, value=10)
    if st.button("Generate Data & Prioritize"):
        data = generate_production_data(n_wells=n_wells)
        diagnoses = diagnose_production(data)
        triage = prioritize_wells(data, diagnoses, top_n=top_n)
        st.subheader("Triage Results")
        st.dataframe(triage)
        st.info(
            "Priority scores combine lost production with cause weights derived from structured triage criteria."
        )
    else:
        st.info("Adjust the parameters and click the button to compute prioritization.")