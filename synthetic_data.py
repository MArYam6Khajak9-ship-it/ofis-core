"""
Synthetic data generation utilities.

This module provides functions to generate mock production data and test cases
for the OFIS‑Core system. The data are entirely synthetic and do not
represent any real operations. They include simplified features relevant to
production diagnosis, triage, and recommendations, such as production
rates, expected production, downtime causes, and reservoir characteristics.

The functions here return `pandas.DataFrame` objects and lists of cases to
support the validation lab. Using `seed` ensures reproducibility.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from typing import List, Dict, Any


def generate_production_data(n_wells: int = 20, seed: int | None = 42) -> pd.DataFrame:
    """Generate a synthetic production dataset.

    Parameters
    ----------
    n_wells : int, optional
        Number of wells to include in the dataset, by default 20.
    seed : int | None, optional
        Random seed for reproducibility, by default 42. If ``None``, the
        pseudo‑random number generator will be seeded unpredictably.

    Returns
    -------
    pandas.DataFrame
        DataFrame containing synthetic well production data. Columns include:
        - ``well_id``: unique identifier for each well.
        - ``field``: name of the field or asset.
        - ``reservoir``: reservoir identifier.
        - ``current_production``: current daily production rate (bbl/day).
        - ``expected_production``: expected production rate based on capacity.
        - ``lost_production``: difference between expected and current rates.
        - ``downtime_reason``: categorical string describing the primary cause of lost production.
        - ``days_since_last_downtime``: integer representing days since the last downtime event.
    """
    rng = np.random.default_rng(seed)
    well_ids = [f"WELL-{i:03d}" for i in range(1, n_wells + 1)]
    fields = rng.choice(["Alpha", "Beta", "Gamma"], size=n_wells)
    reservoirs = rng.choice(["R1", "R2", "R3"], size=n_wells)
    # Expected production between 500 and 2000 bbl/day
    expected_production = rng.integers(500, 2000, size=n_wells)
    # Actual production is expected production minus some random loss
    loss_fraction = rng.uniform(0.0, 0.5, size=n_wells)
    current_production = (expected_production * (1 - loss_fraction)).astype(int)
    lost_production = (expected_production - current_production).astype(int)
    downtime_reasons = [
        "Mechanical Failure",
        "Reservoir Depletion",
        "Pipeline Blockage",
        "Artificial Lift Issues",
        "Flow Assurance",
        "Maintenance",
        "Power Supply",
        "Unknown",
    ]
    downtime_reason = rng.choice(downtime_reasons, size=n_wells)
    days_since_last_downtime = rng.integers(0, 60, size=n_wells)

    df = pd.DataFrame(
        {
            "well_id": well_ids,
            "field": fields,
            "reservoir": reservoirs,
            "expected_production": expected_production,
            "current_production": current_production,
            "lost_production": lost_production,
            "downtime_reason": downtime_reason,
            "days_since_last_downtime": days_since_last_downtime,
        }
    )
    return df


def generate_synthetic_cases() -> List[Dict[str, Any]]:
    """Create a list of synthetic test cases.

    Each case is a dictionary containing a description and parameters that
    modify the base production dataset to simulate different scenarios. These
    cases are used in the validation lab to evaluate diagnostic, triage, and
    recommendation logic.

    Returns
    -------
    list of dict
        List of synthetic cases with keys ``name`` and ``modifier``. The
        ``modifier`` itself is a callable that accepts and returns a
        ``pandas.DataFrame`` with altered values.
    """

    cases: List[Dict[str, Any]] = []

    def normal_operation(df: pd.DataFrame) -> pd.DataFrame:
        # Return the dataset as-is to represent normal operation
        return df.copy()

    cases.append({
        "name": "Normal Operation",
        "description": "Baseline data with typical losses and no extreme events.",
        "modifier": normal_operation,
    })

    def widespread_blockage(df: pd.DataFrame) -> pd.DataFrame:
        # Simulate a pipeline blockage across all wells by increasing lost production and marking reason
        modified = df.copy()
        modified["downtime_reason"] = "Pipeline Blockage"
        modified["lost_production"] = (modified["expected_production"] * 0.4).astype(int)
        modified["current_production"] = modified["expected_production"] - modified["lost_production"]
        return modified

    cases.append({
        "name": "Widespread Blockage",
        "description": "A simulated pipeline blockage reduces production across all wells.",
        "modifier": widespread_blockage,
    })

    def artificial_lift_failure(df: pd.DataFrame) -> pd.DataFrame:
        # Target a subset of wells to simulate artificial lift issues
        modified = df.copy()
        mask = modified.index % 3 == 0
        modified.loc[mask, "downtime_reason"] = "Artificial Lift Issues"
        modified.loc[mask, "lost_production"] = (
            modified.loc[mask, "expected_production"] * 0.3
        ).astype(int)
        modified.loc[mask, "current_production"] = (
            modified.loc[mask, "expected_production"] - modified.loc[mask, "lost_production"]
        )
        return modified

    cases.append({
        "name": "Artificial Lift Failure",
        "description": "Every third well suffers an artificial lift issue.",
        "modifier": artificial_lift_failure,
    })

    # Additional synthetic scenarios to broaden validation coverage

    def power_outage(df: pd.DataFrame) -> pd.DataFrame:
        """Simulate a power supply interruption affecting half the wells."""
        modified = df.copy()
        mask = modified.index % 2 == 0
        modified.loc[mask, "downtime_reason"] = "Power Supply"
        # Increase lost production to 80% of expected for affected wells
        modified.loc[mask, "lost_production"] = (
            modified.loc[mask, "expected_production"] * 0.8
        ).astype(int)
        modified.loc[mask, "current_production"] = (
            modified.loc[mask, "expected_production"] - modified.loc[mask, "lost_production"]
        )
        return modified

    cases.append({
        "name": "Power Outage",
        "description": "Half the wells experience a major power supply interruption.",
        "modifier": power_outage,
    })

    def maintenance_overload(df: pd.DataFrame) -> pd.DataFrame:
        """Simulate scheduled maintenance on half the wells."""
        modified = df.copy()
        mask = modified.index % 2 == 1
        modified.loc[mask, "downtime_reason"] = "Maintenance"
        modified.loc[mask, "lost_production"] = (
            modified.loc[mask, "expected_production"] * 0.3
        ).astype(int)
        modified.loc[mask, "current_production"] = (
            modified.loc[mask, "expected_production"] - modified.loc[mask, "lost_production"]
        )
        return modified

    cases.append({
        "name": "Maintenance Overload",
        "description": "Half the wells are undergoing maintenance, reducing production.",
        "modifier": maintenance_overload,
    })

    def reservoir_decline(df: pd.DataFrame) -> pd.DataFrame:
        """Simulate reservoir depletion across all wells."""
        modified = df.copy()
        modified["downtime_reason"] = "Reservoir Depletion"
        modified["lost_production"] = (modified["expected_production"] * 0.2).astype(int)
        modified["current_production"] = modified["expected_production"] - modified["lost_production"]
        return modified

    cases.append({
        "name": "Reservoir Decline",
        "description": "All wells experience reduced output due to reservoir depletion.",
        "modifier": reservoir_decline,
    })

    def mixed_failures_a(df: pd.DataFrame) -> pd.DataFrame:
        """Apply mixed downtime reasons across the field."""
        modified = df.copy()
        causes = ["Mechanical Failure", "Flow Assurance", "Maintenance"]
        for i, cause in enumerate(causes):
            mask = (modified.index % len(causes)) == i
            modified.loc[mask, "downtime_reason"] = cause
            # Each cause has different severity
            if cause == "Mechanical Failure":
                frac = 0.35
            elif cause == "Flow Assurance":
                frac = 0.45
            else:  # Maintenance
                frac = 0.25
            modified.loc[mask, "lost_production"] = (
                modified.loc[mask, "expected_production"] * frac
            ).astype(int)
            modified.loc[mask, "current_production"] = (
                modified.loc[mask, "expected_production"] - modified.loc[mask, "lost_production"]
            )
        return modified

    cases.append({
        "name": "Mixed Failures A",
        "description": "A mix of mechanical failure, flow assurance issues and maintenance across wells.",
        "modifier": mixed_failures_a,
    })

    def mixed_failures_b(df: pd.DataFrame) -> pd.DataFrame:
        """Another mixed scenario with different causes."""
        modified = df.copy()
        causes = ["Pipeline Blockage", "Power Supply", "Artificial Lift Issues", "Unknown"]
        for i, cause in enumerate(causes):
            mask = (modified.index % len(causes)) == i
            modified.loc[mask, "downtime_reason"] = cause
            # Set lost production fractions for variety
            frac_map = {
                "Pipeline Blockage": 0.5,
                "Power Supply": 0.6,
                "Artificial Lift Issues": 0.3,
                "Unknown": 0.2,
            }
            frac = frac_map[cause]
            modified.loc[mask, "lost_production"] = (
                modified.loc[mask, "expected_production"] * frac
            ).astype(int)
            modified.loc[mask, "current_production"] = (
                modified.loc[mask, "expected_production"] - modified.loc[mask, "lost_production"]
            )
        return modified

    cases.append({
        "name": "Mixed Failures B",
        "description": "A combination of blockage, power issues, artificial lift and unknown causes.",
        "modifier": mixed_failures_b,
    })

    def high_flow_assurance(df: pd.DataFrame) -> pd.DataFrame:
        """Half the wells suffer severe flow assurance problems."""
        modified = df.copy()
        mask = modified.index < len(modified) // 2
        modified.loc[mask, "downtime_reason"] = "Flow Assurance"
        modified.loc[mask, "lost_production"] = (
            modified.loc[mask, "expected_production"] * 0.5
        ).astype(int)
        modified.loc[mask, "current_production"] = (
            modified.loc[mask, "expected_production"] - modified.loc[mask, "lost_production"]
        )
        return modified

    cases.append({
        "name": "High Flow Assurance",
        "description": "Severe flow assurance issues affect half of the wells.",
        "modifier": high_flow_assurance,
    })

    def mechanical_and_blockage(df: pd.DataFrame) -> pd.DataFrame:
        """First half wells suffer mechanical failure, second half pipeline blockage."""
        modified = df.copy()
        n = len(modified)
        half = n // 2
        # First half mechanical failures
        modified.loc[: half - 1, "downtime_reason"] = "Mechanical Failure"
        modified.loc[: half - 1, "lost_production"] = (
            modified.loc[: half - 1, "expected_production"] * 0.4
        ).astype(int)
        modified.loc[: half - 1, "current_production"] = (
            modified.loc[: half - 1, "expected_production"] - modified.loc[: half - 1, "lost_production"]
        )
        # Second half pipeline blockage
        modified.loc[half:, "downtime_reason"] = "Pipeline Blockage"
        modified.loc[half:, "lost_production"] = (
            modified.loc[half:, "expected_production"] * 0.45
        ).astype(int)
        modified.loc[half:, "current_production"] = (
            modified.loc[half:, "expected_production"] - modified.loc[half:, "lost_production"]
        )
        return modified

    cases.append({
        "name": "Mechanical & Blockage",
        "description": "First half wells experience mechanical failure; second half suffer pipeline blockages.",
        "modifier": mechanical_and_blockage,
    })

    return cases