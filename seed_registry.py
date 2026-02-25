"""
Central registry for deterministic seeds used in demo scenarios.

Each synthetic scenario in OFIS‑Core should have a fixed seed to ensure
reproducible results during demos and testing.  The seeds defined here
serve as defaults when no specific seed is provided by the user.  See
`ofis_core/validation/validation_lab.py` for how these seeds are applied.
"""

from __future__ import annotations

from typing import Dict

SEED_REGISTRY: Dict[str, int] = {
    "Normal Operation": 100,
    "Widespread Blockage": 101,
    "Artificial Lift Failure": 102,
    "Power Outage": 103,
    "Maintenance Overload": 104,
    "Reservoir Decline": 105,
    "Mixed Failures A": 123,
    "Mixed Failures B": 124,
    "High Flow Assurance": 106,
    "Mechanical & Blockage": 107,
}


def get_seed(case_name: str, fallback: int = 42) -> int:
    """Return the default seed for a given case from the registry.

    Parameters
    ----------
    case_name : str
        Name of the synthetic case.
    fallback : int, optional
        Seed to return if the case name is not found, by default 42.

    Returns
    -------
    int
        Deterministic seed assigned to the case, or the fallback value.
    """
    return SEED_REGISTRY.get(case_name, fallback)
