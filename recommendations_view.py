"""
Recommendations page for the OFIS‑Core Streamlit app.

This page demonstrates how the system suggests actions based on the
diagnosed causes. Users can generate synthetic data and see
recommendations for each well.
"""

import streamlit as st

from ofis_core.data import generate_production_data
from ofis_core.recommendations import generate_recommendations


def show_recommendations() -> None:
    """Render the recommendations page."""
    st.header("Action Recommendations")
    st.write(
        "Generate synthetic data and view recommended actions for each well. "
        "Recommendations are mapped from downtime causes to standard interventions."
    )

    n_wells = st.slider("Number of wells", min_value=5, max_value=50, value=20)
    if st.button("Generate Data & Recommend"):
        data = generate_production_data(n_wells=n_wells)
        recs = generate_recommendations(data)
        st.subheader("Recommendations")
        st.dataframe(recs)
        st.info("Each recommendation includes a concise action and rationale.")
    else:
        st.info("Adjust the number of wells and click the button to generate recommendations.")