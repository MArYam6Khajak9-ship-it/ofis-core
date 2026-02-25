"""
Triage prioritization rules.

These rules assign a priority weight to each downtime reason and provide a
short justification. The weight reflects the urgency with which field staff
should address the issue, considering factors such as environmental impact,
recoverability, controllability, and alignment with strategic objectives【118500035086201†L115-L134】. A higher
weight indicates a more urgent issue.
"""

from typing import Dict, Any


def get_priority_rules() -> Dict[str, Dict[str, Any]]:
    """Return triage rules mapping downtime reasons to weights and reasons.

    Returns
    -------
    dict
        Mapping where keys are downtime reasons and values include:
        - ``weight``: a float in the range [0, 1] representing urgency.
        - ``reason``: a brief explanation for the assigned weight.
    """
    return {
        "Pipeline Blockage": {
            "weight": 1.0,
            "reason": (
                "Pipeline blockages pose immediate risks to production and may have environmental consequences. "
                "Addressing them quickly prevents spills and restores flow."
            ),
        },
        "Flow Assurance": {
            "weight": 0.9,
            "reason": (
                "Flow assurance problems (hydrates, wax, asphaltenes) can lead to reduced flow and potential pipeline damage. "
                "Swift mitigation helps maintain production and avoids costly repairs."
            ),
        },
        "Mechanical Failure": {
            "weight": 0.8,
            "reason": (
                "Mechanical failures in pumps or valves significantly reduce output but are typically controllable through maintenance "
                "or equipment replacement."
            ),
        },
        "Power Supply": {
            "weight": 0.8,
            "reason": (
                "Power supply interruptions stop equipment and require prompt resolution or backup power to minimize downtime."
            ),
        },
        "Artificial Lift Issues": {
            "weight": 0.7,
            "reason": (
                "Artificial lift issues reduce reservoir drawdown efficiency; addressing them restores production but may not pose immediate "
                "environmental risk."
            ),
        },
        "Maintenance": {
            "weight": 0.6,
            "reason": (
                "Maintenance events are necessary but planned; prioritization should ensure critical assets return to service quickly while "
                "balancing resource availability."
            ),
        },
        "Unknown": {
            "weight": 0.5,
            "reason": (
                "Unknown causes warrant investigation, but urgency depends on additional context. Monitoring and data collection should be prioritized."
            ),
        },
        "Reservoir Depletion": {
            "weight": 0.3,
            "reason": (
                "Reservoir depletion is a natural decline that can be addressed through long‑term optimization rather than immediate action."
            ),
        },
    }