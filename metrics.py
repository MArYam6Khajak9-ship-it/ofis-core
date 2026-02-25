"""
Validation and reporting utilities for OFIS‑Core.

This module defines functions to compute summary metrics for a validation
scenario.  The summary captures high‑level information such as total
wells, total lost production, leading causes and their scores, number of
critical wells and a consistency check on the diagnosis scores.
"""

from __future__ import annotations

from typing import Dict, Any, List
import pandas as pd


def generate_validation_summary(
    data: pd.DataFrame,
    diagnoses: pd.DataFrame,
    triage_df: pd.DataFrame,
) -> Dict[str, Any]:
    """Generate a compact summary for a validation scenario.

    Parameters
    ----------
    data : pandas.DataFrame
        The production dataset used for the scenario.
    diagnoses : pandas.DataFrame
        Diagnostic summary DataFrame produced by
        :func:`ofis_core.diagnosis.diagnose_production` with at least
        columns ``cause`` and ``score``.
    triage_df : pandas.DataFrame
        DataFrame returned by :func:`ofis_core.triage.prioritize_wells` containing a
        ``severity_band`` column.

    Returns
    -------
    dict
        Dictionary containing summary metrics:
        - ``total_wells``
        - ``total_lost_production`` (int)
        - ``top1_cause`` (str)
        - ``top3_causes``: list of dicts with ``cause`` and ``score``
        - ``num_critical_wells`` (int)
        - ``scores_sum`` (float)
        - ``scores_consistent`` (bool), True if scores sum ~1 within tolerance
    """
    total_wells = int(len(data))
    total_lost_production = int(data["lost_production"].sum())

    if diagnoses.empty:
        top1_cause = None
        top3 = []
        scores_sum = 0.0
    else:
        top1_cause = str(diagnoses.iloc[0]["cause"])
        top3 = [
            {"cause": str(row["cause"]), "score": float(row["score"])}
            for _, row in diagnoses.iterrows()
        ]
        scores_sum = float(diagnoses["score"].sum())

    num_critical_wells = int((triage_df["severity_band"] == "Critical").sum())
    scores_consistent = abs(scores_sum - 1.0) <= 0.01

    # Compute share of lost production for each top cause (unweighted).
    cause_shares: List[Dict[str, float]] = []
    if not diagnoses.empty:
        # Map cause to total lost production in the data
        lost_by_cause = (
            data.groupby("downtime_reason")["lost_production"].sum().to_dict()
        )
        for entry in top3:
            cause = entry["cause"]
            total_cause_loss = lost_by_cause.get(cause, 0.0)
            share = (
                float(total_cause_loss) / total_lost_production
                if total_lost_production > 0
                else 0.0
            )
            cause_shares.append({"cause": cause, "share": share})

    return {
        "total_wells": total_wells,
        "total_lost_production": total_lost_production,
        "top1_cause": top1_cause,
        "top3_causes": top3,
        "cause_shares": cause_shares,
        "num_critical_wells": num_critical_wells,
        "scores_sum": scores_sum,
        "scores_consistent": scores_consistent,
    }