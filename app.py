"""
Streamlit entrypoint for OFIS‑Core.

This script wires together the different UI components into a cohesive
multipage application. Users can navigate between pages from the sidebar.
"""

import streamlit as st

from ofis_core.ui import (
    show_home,
    show_diagnosis,
    show_triage,
    show_recommendations,
    show_validation_lab,
)
from ofis_core.ui.workflow_view import show_workflow
from ofis_core.ui.scenario_catalog import show_scenario_catalog


def main() -> None:
    st.set_page_config(page_title="OFIS‑Core", layout="wide")
    pages = {
        "Home": show_home,
        "Demo Workflow": show_workflow,
        "Scenario Catalog": show_scenario_catalog,
        "Diagnosis": show_diagnosis,
        "Triage": show_triage,
        "Recommendations": show_recommendations,
        "Validation Lab": show_validation_lab,
    }
    st.sidebar.title("Navigation")
    choice = st.sidebar.radio("Go to", list(pages.keys()))
    page_func = pages[choice]
    page_func()


if __name__ == "__main__":
    main()