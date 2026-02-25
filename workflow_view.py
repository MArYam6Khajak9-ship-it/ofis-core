"""
Workflow page for operator demo.

This page provides a professional step‑by‑step workflow for running
synthetic scenarios in OFIS‑Core.  Users select a scenario and seed,
execute the analysis, and then proceed through sections showing the
diagnostic summary, triage results, action recommendations and a
validation summary.  Export buttons allow saving outputs for stakeholder
demos.
"""

import streamlit as st
import pandas as pd

from ofis_core.validation import list_cases, run_case
from ofis_core.seed_registry import get_seed
from ofis_core.export_utils import generate_report_markdown


def show_workflow() -> None:
    """Render the operator demo workflow page."""
    st.title("Operator Demo Workflow")
    st.markdown(
        """
        This workflow guides you through selecting a synthetic scenario, running the
        analysis and inspecting the results.  All scenarios use deterministic
        seeds for reproducibility; you can override the seed if desired.
        """
    )
    # Scenario selection and seed input
    cases = list_cases()
    case_name = st.selectbox("Select scenario", options=cases)
    default_seed = get_seed(case_name)
    seed = st.number_input(
        "Random seed (for reproducibility)",
        min_value=0,
        max_value=10**6,
        value=int(default_seed),
    )
    n_wells = st.slider(
        "Number of wells", min_value=5, max_value=50, value=20, step=1
    )
    if st.button("Run Analysis"):
        with st.spinner("Running scenario..."):
            results = run_case(case_name, seed=int(seed), n_wells=n_wells, with_summary=True)
            st.session_state["ofis_results"] = (case_name, results)

    # Display results if available
    if "ofis_results" in st.session_state:
        case_name_run, results = st.session_state["ofis_results"]
        diagnoses = results["diagnoses"]
        triage = results["triage"]
        recs = results["recommendations"]
        summary = results.get("summary", {})
        # Tabs for each section
        tabs = st.tabs(["Diagnosis", "Triage", "Recommendations", "Summary", "Export"])
        # Diagnosis tab
        with tabs[0]:
            st.subheader("Diagnostic Summary")
            st.dataframe(diagnoses)
            st.info("Top causes with scores and explanations.")
        # Triage tab
        with tabs[1]:
            st.subheader("Triage Prioritization")
            st.dataframe(triage)
            st.info("Wells ranked by priority score with severity bands and specific reasons.")
        # Recommendations tab
        with tabs[2]:
            st.subheader("Action Recommendations")
            st.dataframe(recs)
        # Summary tab
        with tabs[3]:
            st.subheader("Validation Summary")
            st.json(summary)
            st.markdown(
                "\n**Reproducibility:** The seed used for this run is ``%s``. Running the same scenario with this seed will produce identical results." % summary.get(
                    "seed", "NA"
                )
            )
        # Export tab
        with tabs[4]:
            st.subheader("Export Outputs")
            # Provide CSV download for each DataFrame
            st.download_button(
                label="Download Diagnosis CSV",
                data=diagnoses.to_csv(index=False),
                file_name=f"{case_name_run.replace(' ', '_').lower()}_diagnoses.csv",
                mime="text/csv",
            )
            st.download_button(
                label="Download Triage CSV",
                data=triage.to_csv(index=False),
                file_name=f"{case_name_run.replace(' ', '_').lower()}_triage.csv",
                mime="text/csv",
            )
            st.download_button(
                label="Download Recommendations CSV",
                data=recs.to_csv(index=False),
                file_name=f"{case_name_run.replace(' ', '_').lower()}_recommendations.csv",
                mime="text/csv",
            )
            # Generate report markdown on demand
            report_md = generate_report_markdown(results, case_name_run)
            st.download_button(
                label="Download Markdown Report",
                data=report_md,
                file_name=f"{case_name_run.replace(' ', '_').lower()}_report.md",
                mime="text/markdown",
            )