"""
Home page for the OFIS‑Core Streamlit app.

This page introduces users to the application and outlines its key
functionalities. It draws on industry context regarding the challenges of
decision‑making in oil production control rooms【121855244438446†L117-L146】 and the benefits of structured triage
approaches【118500035086201†L92-L134】.
"""

import streamlit as st


def show_home() -> None:
    """Render the home page in Streamlit."""
    st.title("OFIS‑Core: Oil Field Intelligence Support - v1")

    st.markdown(
        """
        ## Welcome to OFIS‑Core

        OFIS‑Core is a decision‑support prototype designed to assist production
        engineers and operations teams in diagnosing production issues, prioritizing
        field interventions, and recommending actions. This initial version uses
        **rule‑based logic** and **synthetic data** to provide transparent,
        explainable outputs.

        **Key features:**

        - **Production Diagnosis:** Identify top causes of lost production along
          with impact scores and explanations.
        - **Field Triage:** Prioritize wells or fields based on the urgency and
          impact of detected issues, following a structured triage approach
          similar to those discussed in industry literature【118500035086201†L92-L134】.
        - **Action Recommendations:** Suggest operational actions tailored to
          each cause, with clear rationale.
        - **Validation Lab:** Experiment with synthetic scenarios to observe
          system behavior and validate rules.

        Use the navigation sidebar to explore each workflow. The system is
        modular and maintainable, reflecting the components of a
        decision‑support system: a knowledge base, rule engine, and user
        interface【320655668809964†L114-L162】.
        """,
        unsafe_allow_html=False,
    )