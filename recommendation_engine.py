"""
Action recommendation engine for OFIS‑Core.

This module maps diagnosed production issues to recommended actions. The
mapping is defined in :mod:`ofis_core.rules.recommendation_rules`. For each
well, the recommendation engine determines the primary downtime cause and
returns an actionable suggestion with a rationale.
"""

from __future__ import annotations

import pandas as pd
from typing import List, Dict, Any

from ofis_core.rules.recommendation_rules import get_action_rules


def generate_recommendations(data: pd.DataFrame) -> pd.DataFrame:
    """Generate action recommendations for each well.

    Parameters
    ----------
    data : pandas.DataFrame
        Production dataset containing at least ``well_id`` and ``downtime_reason``.

    Returns
    -------
    pandas.DataFrame
        DataFrame with columns:
        - ``well_id``
        - ``cause``
        - ``recommendation``
        - ``reason``
    """
    if data.empty:
        return pd.DataFrame(columns=["well_id", "cause", "recommendation", "reason"])

    rules = get_action_rules()
    recommendations = []
    for _, row in data.iterrows():
        cause = row["downtime_reason"]
        rule = rules.get(cause, {
            "action": "Investigate further",
            "reason": "No specific recommendation available. Collect more data.",
        })
        recommendations.append({
            "well_id": row["well_id"],
            "cause": cause,
            "recommendation": rule["action"],
            "reason": rule["reason"],
        })
    return pd.DataFrame(recommendations)