"""
Triage engine for prioritizing wells or fields.

This module implements a rule‑based prioritization of production assets. It
consumes diagnostic results and production data to compute a priority score
for each well. The score combines the severity of the diagnostic cause
(defined by priority weights in :mod:`ofis_core.rules.triage_rules`) with the
lost production magnitude. Higher scores indicate higher urgency for
intervention.
"""

from __future__ import annotations

import pandas as pd
from typing import List, Dict, Any

from ofis_core.rules.triage_rules import get_priority_rules


def prioritize_wells(
    data: pd.DataFrame,
    diagnoses: pd.DataFrame | None = None,
    top_n: int | None = None,
) -> pd.DataFrame:
    """Prioritize wells for operational triage.

    This implementation calculates a priority score for each well by
    multiplying its lost production by the triage weight associated with its
    downtime reason.  It then assigns a severity band based on the score
    relative to the maximum score in the dataset and composes a
    well‑specific reason that includes the lost production amount.  The
    returned DataFrame contains the columns ``well_id``, ``cause``,
    ``lost_prod_bbl_d``, ``priority_score``, ``severity_band`` and
    ``priority_reason``.

    Parameters
    ----------
    data : pandas.DataFrame
        Production dataset containing ``well_id``, ``lost_production`` and ``downtime_reason``.
    diagnoses : pandas.DataFrame | None, optional
        Not currently used but accepted for future extensions.  Pass ``None`` if
        unavailable.
    top_n : int | None, optional
        Number of top wells to return. If ``None``, all wells are included.

    Returns
    -------
    pandas.DataFrame
        DataFrame with triage details for each well.
    """
    if data.empty:
        return pd.DataFrame(
            columns=[
                "well_id",
                "cause",
                "lost_prod_bbl_d",
                "priority_score",
                "severity_band",
                "priority_reason",
            ]
        )

    rules = get_priority_rules()

    # Compute priority score and base reason for each well
    def compute_priority(row: pd.Series) -> pd.Series:
        rule = rules.get(
            row["downtime_reason"], {"weight": 1.0, "reason": "No rule defined."}
        )
        weight = rule.get("weight", 1.0)
        base_reason = rule.get("reason", "No rule defined.")
        lost = row["lost_production"]
        score = lost * weight
        # Compose a well‑specific rationale including the lost production value
        specific_reason = (
            f"Well {row['well_id']} has lost {lost:.1f} bbl/d due to {row['downtime_reason']}. {base_reason}"
        )
        return pd.Series({
            "priority_score": score,
            "priority_reason": specific_reason,
        })

    priorities = data.apply(compute_priority, axis=1)
    # Combine with original identifiers and cause/lost production
    result = pd.concat(
        [
            data[["well_id", "downtime_reason", "lost_production"]].rename(
                columns={
                    "downtime_reason": "cause",
                    "lost_production": "lost_prod_bbl_d",
                }
            ),
            priorities,
        ],
        axis=1,
    )
    # Determine maximum score to assign severity bands
    max_score = result["priority_score"].max()

    def classify_severity(score: float) -> str:
        if max_score == 0:
            return "Low"
        ratio = score / max_score
        if ratio >= 0.8:
            return "Critical"
        elif ratio >= 0.5:
            return "High"
        elif ratio >= 0.2:
            return "Medium"
        else:
            return "Low"

    result["severity_band"] = result["priority_score"].apply(classify_severity)

    # Sort by score descending and truncate if needed
    result = result.sort_values(by="priority_score", ascending=False)
    if top_n is not None:
        result = result.head(top_n)

    # Reorder columns for clarity
    result = result[
        [
            "well_id",
            "cause",
            "lost_prod_bbl_d",
            "priority_score",
            "severity_band",
            "priority_reason",
        ]
    ]

    return result.reset_index(drop=True)