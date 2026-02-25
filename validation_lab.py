"""
Validation lab for synthetic test cases.

This module orchestrates the execution of synthetic scenarios. It generates
baseline production data, applies scenario modifiers, runs the diagnosis,
triage, and recommendation engines, and returns the results for UI display.
"""

from __future__ import annotations

from typing import Dict, Any, List, Tuple

import pandas as pd

from ofis_core.data import generate_production_data, generate_synthetic_cases
from ofis_core.seed_registry import get_seed
from ofis_core.diagnosis import diagnose_production
from ofis_core.triage import prioritize_wells
from ofis_core.recommendations import generate_recommendations
from ofis_core.metrics import generate_validation_summary

_cases = generate_synthetic_cases()


def list_cases() -> List[str]:
    """Return a list of available synthetic case names."""
    return [case["name"] for case in _cases]


def run_case(
    case_name: str,
    *,
    seed: int | None = None,
    n_wells: int = 20,
    with_summary: bool = False,
) -> Dict[str, Any]:
    """Execute a synthetic case end‑to‑end.

    Parameters
    ----------
    case_name : str
        Name of the synthetic case to run.
    seed : int | None, optional
        Random seed for reproducible data generation.  If ``None``, a
        deterministic seed will be looked up from :mod:`ofis_core.seed_registry`.
    n_wells : int, optional
        Number of wells to simulate in the synthetic dataset.
    with_summary : bool, optional
        Whether to include a validation summary in the returned dictionary.

    Returns
    -------
    dict
        Dictionary containing the generated dataset (``data``), diagnostic
        summary (``diagnoses``), triage results (``triage``), recommendations
        (``recommendations``) and optionally a validation summary (``summary``).
    """
    # Find the case definition by name
    case_def = next((c for c in _cases if c["name"] == case_name), None)
    if case_def is None:
        raise ValueError(f"Case '{case_name}' not found")

    # Determine seed: use provided seed or fall back to registry
    effective_seed = seed if seed is not None else get_seed(case_name)

    # Generate base production dataset with fixed seed
    base_data = generate_production_data(n_wells=n_wells, seed=effective_seed)
    # Apply the modifier to simulate the scenario
    modified_data = case_def["modifier"](base_data)
    # Perform diagnosis with top 3 causes
    diagnoses = diagnose_production(modified_data, top_n=3)
    # Perform triage
    triage = prioritize_wells(modified_data, diagnoses)
    # Generate recommendations
    recommendations = generate_recommendations(modified_data)

    result = {
        "data": modified_data,
        "diagnoses": diagnoses,
        "triage": triage,
        "recommendations": recommendations,
    }
    if with_summary:
        summary = generate_validation_summary(modified_data, diagnoses, triage)
        # Include the seed used for transparency
        summary["seed"] = effective_seed
        result["summary"] = summary
    return result