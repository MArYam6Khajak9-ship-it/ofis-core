"""
Export utilities for OFIS‑Core.

These functions support exporting diagnostic results, triage tables,
recommendations and validation summaries to CSV files for stakeholder
demos.  They also generate concise markdown reports that summarize the
analysis for a scenario.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime

import pandas as pd


def export_results(results: Dict[str, Any], export_path: Path, prefix: str = "") -> None:
    """Export diagnosis, triage, recommendations and summary to CSV files.

    Parameters
    ----------
    results : dict
        Dictionary returned by :func:`ofis_core.validation.run_case` with keys
        ``data``, ``diagnoses``, ``triage``, ``recommendations`` and optionally ``summary``.
    export_path : Path
        Directory where files will be saved.
    prefix : str, optional
        Prefix for file names; typically includes scenario name, timestamp and seed.

    Notes
    -----
    DataFrames are written as CSV using UTF‑8 encoding.  The summary is
    written as a JSON file for structured consumption.
    """
    # Ensure export directory exists
    export_path.mkdir(parents=True, exist_ok=True)
    # Helper to build file name
    def _fname(name: str) -> Path:
        return export_path / f"{prefix}_{name}.csv"

    # Export DataFrames
    for key in ["diagnoses", "triage", "recommendations"]:
        df = results.get(key)
        if isinstance(df, pd.DataFrame):
            df.to_csv(_fname(key), index=False)

    # Export summary as JSON
    summary = results.get("summary")
    if summary:
        import json
        summary_file = export_path / f"{prefix}_summary.json"
        summary_file.write_text(json.dumps(summary, indent=2), encoding="utf-8")


def generate_report_markdown(results: Dict[str, Any], case_name: str) -> str:
    """Generate a concise markdown report for a scenario.

    Parameters
    ----------
    results : dict
        The full results dictionary from :func:`ofis_core.validation.run_case`.
    case_name : str
        Name of the scenario being reported.

    Returns
    -------
    str
        Markdown string summarizing the scenario results, including key
        metrics, the top three causes and a table of the top ten wells by
        priority score.  The report includes the seed and a timestamp.
    """
    summary: Dict[str, Any] = results.get("summary", {})
    diagnoses: pd.DataFrame = results.get("diagnoses")
    triage: pd.DataFrame = results.get("triage")
    seed = summary.get("seed", "NA")
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    # Compose metric lines
    lines = []
    lines.append(f"## OFIS‑Core Demo Report – {case_name}\n")
    lines.append(f"**Timestamp:** {timestamp}\n")
    lines.append(f"**Seed:** {seed}\n")
    total_wells = summary.get("total_wells")
    total_loss = summary.get("total_lost_production")
    top1_cause = summary.get("top1_cause")
    top3_causes = summary.get("top3_causes", [])
    cause_shares = summary.get("cause_shares", [])
    num_critical = summary.get("num_critical_wells")
    lines.append("\n### Key Metrics\n")
    lines.append(f"- **Total wells:** {total_wells}")
    lines.append(f"- **Total lost production:** {total_loss} bbl/d")
    lines.append(f"- **Top‑1 cause:** {top1_cause}")
    if top3_causes:
        top3_str = ", ".join(
            [f"{c['cause']} – {c['score']:.3f}" for c in top3_causes]
        )
        lines.append(f"- **Top‑3 causes & scores:** {top3_str}")
    if cause_shares:
        share_str = ", ".join(
            [f"{c['cause']} – {c['share']*100:.2f}%" for c in cause_shares]
        )
        lines.append(f"- **Cause shares:** {share_str}")
    lines.append(f"- **Critical wells:** {num_critical}\n")
    # Top 10 wells table
    lines.append("\n### Top 10 Wells by Priority\n")
    top_n = triage.head(10)
    # Build a markdown table
    header = "| Well ID | Cause | Lost Prod (bbl/d) | Priority Score | Severity |"
    sep = "|---|---|---|---|---|"
    lines.append(header)
    lines.append(sep)
    for _, row in top_n.iterrows():
        lines.append(
            f"| {row['well_id']} | {row['cause']} | {row['lost_prod_bbl_d']} | "
            f"{row['priority_score']:.1f} | {row['severity_band']} |"
        )
    lines.append("")
    return "\n".join(lines)
