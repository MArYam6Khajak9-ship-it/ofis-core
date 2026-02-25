"""
Rule‑based diagnosis engine.

This module provides functions to perform production diagnosis on synthetic
data. It uses a simple rule‑based approach to identify the top causes of
production losses, compute scores, and generate human‑readable explanations.
Future versions may incorporate more sophisticated models, but v1 remains
transparent and deterministic.
"""

from __future__ import annotations

import pandas as pd
from typing import List, Dict, Any

from ofis_core.rules.diagnosis_rules import get_rules


def diagnose_production(df: pd.DataFrame, top_n: int = 3) -> pd.DataFrame:
    """Diagnose production issues using weighted, normalized scoring.

    The diagnosis engine aggregates lost production by downtime reason and
    computes **weighted scores** based on triage priority weights.  It
    identifies the top causes (default three) and normalizes their scores
    so that they sum to 1.  Explanations for each cause are taken from
    the diagnostic rule base.

    Parameters
    ----------
    df : pandas.DataFrame
        Input dataset containing at least ``downtime_reason`` and
        ``lost_production`` columns.
    top_n : int, optional
        Number of top causes to return, by default 3.

    Returns
    -------
    pandas.DataFrame
        DataFrame summarizing the top causes with columns:
        - ``cause``: downtime reason.
        - ``frequency``: number of wells affected.
        - ``total_lost_production``: sum of lost production (bbl/day).
        - ``weighted_loss``: lost production multiplied by triage weight.
        - ``score``: normalized score between 0 and 1 based on weighted loss.
        - ``explanation``: textual explanation sourced from the rule base.
    """
    if df.empty:
        return pd.DataFrame(columns=[
            "cause",
            "frequency",
            "total_lost_production",
            "weighted_loss",
            "score",
            "explanation",
        ])

    # Aggregate data by downtime reason
    agg = (
        df.groupby("downtime_reason")
        .agg(
            frequency=("well_id", "count"),
            total_lost_production=("lost_production", "sum"),
        )
        .reset_index()
    )

    # Retrieve triage weights to compute weighted losses
    try:
        from ofis_core.rules.triage_rules import get_priority_rules

        triage_rules = get_priority_rules()
    except Exception:
        triage_rules = {}

    def compute_weighted_loss(row: pd.Series) -> float:
        rule = triage_rules.get(row["downtime_reason"], {"weight": 1.0})
        weight = rule.get("weight", 1.0)
        return row["total_lost_production"] * weight

    agg["weighted_loss"] = agg.apply(compute_weighted_loss, axis=1)

    # Sort by weighted loss descending and select top causes
    agg = agg.sort_values(by="weighted_loss", ascending=False).head(top_n)

    # Normalize weighted_loss to get scores that sum to 1
    total_weighted = agg["weighted_loss"].sum()
    if total_weighted > 0:
        agg["score"] = agg["weighted_loss"] / total_weighted
    else:
        agg["score"] = 0.0

    # Map explanations from diagnostic rule base
    rules = get_rules()
    explanations: List[str] = []
    for cause in agg["downtime_reason"]:
        rule = rules.get(cause, {})
        explanations.append(rule.get("explanation", "No explanation available."))
    agg["explanation"] = explanations

    # Rename downtime_reason column for clarity
    agg = agg.rename(columns={"downtime_reason": "cause"})

    return agg.reset_index(drop=True)