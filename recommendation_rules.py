"""
Recommendation rules.

This module defines simple mappings from downtime reasons to recommended
actions. Each rule provides an ``action`` describing what should be done
and a ``reason`` giving context. These recommendations align with
industry practices for addressing common production issues.
"""

from typing import Dict, Any


def get_action_rules() -> Dict[str, Dict[str, Any]]:
    """Return mapping from downtime reasons to recommended actions.

    Returns
    -------
    dict
        Keys are downtime reasons and values are dictionaries with:
        - ``action``: short imperative action.
        - ``reason``: rationale behind the action.
    """
    return {
        "Pipeline Blockage": {
            "action": "Conduct pipeline pigging and remove obstruction",
            "reason": (
                "Pigging or chemical cleaning clears debris, scale, or wax to restore normal flow and prevent overpressure."
            ),
        },
        "Flow Assurance": {
            "action": "Inject flow assurance chemicals or heat the line",
            "reason": (
                "Chemical inhibitors or heating mitigate hydrate and wax formation, ensuring stable flow."
            ),
        },
        "Mechanical Failure": {
            "action": "Inspect and repair or replace failed equipment",
            "reason": (
                "Repairing or replacing malfunctioning pumps, valves, or other components restores mechanical integrity and production."
            ),
        },
        "Power Supply": {
            "action": "Restore power or switch to backup generators",
            "reason": (
                "Ensuring continuous power supply restarts halted equipment and minimizes production losses."
            ),
        },
        "Artificial Lift Issues": {
            "action": "Optimize or repair artificial lift system",
            "reason": (
                "Adjusting pump parameters or repairing artificial lift equipment improves reservoir drawdown and production."
            ),
        },
        "Maintenance": {
            "action": "Complete scheduled maintenance efficiently",
            "reason": (
                "Finishing maintenance tasks promptly returns the well to service and prevents extended downtime."
            ),
        },
        "Reservoir Depletion": {
            "action": "Evaluate enhanced recovery or stimulation",
            "reason": (
                "Implementing secondary recovery methods (e.g., waterflood, gas injection) or stimulation can counteract declining reservoir pressure."
            ),
        },
        "Unknown": {
            "action": "Investigate root cause with additional diagnostics",
            "reason": (
                "Collecting more data and conducting analysis helps identify unknown issues and determine appropriate interventions."
            ),
        },
    }