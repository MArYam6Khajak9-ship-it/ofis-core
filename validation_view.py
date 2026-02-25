"""
Validation Lab page for the OFIS‑Core Streamlit app.

This page allows users to select synthetic scenarios and run the full
diagnosis, triage, and recommendation pipeline. The results are displayed
for inspection, enabling validation of rule logic across different cases.
"""

import streamlit as st

from ofis_core.validation import list_cases, run_case


def show_validation_lab() -> None:
    """Render the validation lab page."""
    st.header("Validation Lab")
    st.write(
        "Select a synthetic scenario to test the end‑to‑end decision support pipeline. "
        "The lab generates data, applies the scenario, and executes diagnosis, triage, and recommendations."
    )
    cases = list_cases()
    selected_case = st.selectbox("Select scenario", options=cases)
    if st.button("Run Scenario"):
        # Generate results including validation summary
        results = run_case(selected_case, with_summary=True)
        st.subheader(f"Scenario: {selected_case}")
        st.write("### Synthetic Data")
        st.dataframe(results["data"])
        st.write("### Diagnostic Summary")
        st.dataframe(results["diagnoses"])
        st.write("### Triage Prioritization")
        st.dataframe(results["triage"])
        st.write("### Action Recommendations")
        st.dataframe(results["recommendations"])
        st.write("### Validation Summary")
        summary = results.get("summary", {})
        st.json(summary)
    else:
        st.info("Select a scenario and click 'Run Scenario' to execute the validation pipeline.")