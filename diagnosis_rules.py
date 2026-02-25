"""
Diagnostic rule definitions.

Each rule corresponds to a known downtime reason and provides an explanation of
why the issue occurs and what it generally implies. Scores derived in the
diagnosis engine reflect the relative impact of each cause in terms of lost
production. The rules here are not used directly for inference; instead,
they supply explainability for the user interface and reports.
"""

from typing import Dict, Any


def get_rules() -> Dict[str, Dict[str, Any]]:
    """Return rule definitions for production diagnosis.

    Returns
    -------
    dict
        A mapping where keys are downtime reason strings and values are
        dictionaries containing at least an ``explanation`` field.
    """
    return {
        "Mechanical Failure": {
            "explanation": (
                "Mechanical failure indicates that equipment such as pumps, valves, or surface facilities "
                "are malfunctioning. These failures can drastically reduce production and often require immediate "
                "maintenance or replacement to restore normal operations."
            ),
        },
        "Reservoir Depletion": {
            "explanation": (
                "Reservoir depletion refers to the natural decline in reservoir pressure and production rate over time. "
                "Declining production may signal the need for secondary recovery methods or well stimulation to boost output."
            ),
        },
        "Pipeline Blockage": {
            "explanation": (
                "A pipeline blockage suggests flow is obstructed by debris, scale, wax, or hydrates. Such blockages reduce flow "
                "rates and pressure, and they must be cleared promptly to prevent production loss and potential safety hazards."
            ),
        },
        "Artificial Lift Issues": {
            "explanation": (
                "Artificial lift issues occur when artificial lift systems (e.g., pumps, gas lift) fail to maintain the required "
                "bottomhole pressure. Problems such as pump wear or gas lock cause significant production decline and require "
                "repair or optimization of lift parameters."
            ),
        },
        "Flow Assurance": {
            "explanation": (
                "Flow assurance problems involve the deposition of solids (wax, asphaltenes) or formation of hydrates that hinder "
                "fluid flow. Mitigation often involves chemical injection, heating, or pigging to maintain stable production."
            ),
        },
        "Maintenance": {
            "explanation": (
                "Scheduled or unscheduled maintenance events temporarily halt production to perform inspections, repairs, or upgrades. "
                "Although necessary, maintenance should be planned to minimize downtime and coordinated with field operations."
            ),
        },
        "Power Supply": {
            "explanation": (
                "Power supply interruptions cause equipment shutdowns and loss of production. Ensuring redundant power sources and "
                "quick recovery plans can reduce the impact of such events."
            ),
        },
        "Unknown": {
            "explanation": (
                "When the cause of lost production is unknown, further investigation is required. Gathering additional data and "
                "consulting field personnel may help identify underlying issues."
            ),
        },
    }