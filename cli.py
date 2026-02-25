"""
Command‑line interface for running OFIS‑Core scenarios.

This script allows users to execute a synthetic scenario from the command
line, view a concise summary of the results, and export the diagnosis,
triage, recommendations and summary to CSV/Markdown files.  Use this
interface for demos when the Streamlit UI is unavailable or when a
scripted workflow is preferred.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from datetime import datetime

import pandas as pd

from ofis_core.validation import run_case, list_cases
from ofis_core.export_utils import export_results, generate_report_markdown


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an OFIS‑Core demo scenario.")
    parser.add_argument(
        "--case",
        type=str,
        required=True,
        help="Name of the synthetic scenario to run (see --list-cases).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed to override the default seed registry.",
    )
    parser.add_argument(
        "--n-wells",
        type=int,
        default=20,
        help="Number of wells to simulate in the dataset.",
    )
    parser.add_argument(
        "--export-dir",
        type=str,
        default=None,
        help=(
            "Directory to export results.  If provided, CSV files for diagnoses, "
            "triage, recommendations and a markdown report will be saved there."
        ),
    )
    parser.add_argument(
        "--list-cases",
        action="store_true",
        help="List available scenario names and exit.",
    )
    args = parser.parse_args()

    if args.list_cases:
        print("Available scenarios:")
        for name in list_cases():
            print(f"  - {name}")
        return

    case_name = args.case
    # Run the scenario with summary
    results = run_case(case_name, seed=args.seed, n_wells=args.n_wells, with_summary=True)
    summary = results.get("summary", {})

    # Display summary to console
    print(f"Scenario: {case_name}")
    for key, value in summary.items():
        print(f"{key}: {value}")

    # Export if directory provided
    if args.export_dir:
        export_path = Path(args.export_dir)
        export_path.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        prefix = f"{case_name.replace(' ', '_')}_{timestamp}_seed{summary.get('seed', 'NA')}"
        export_results(results, export_path, prefix=prefix)
        # Generate and write a markdown report
        report_md = generate_report_markdown(results, case_name)
        report_file = export_path / f"{prefix}_report.md"
        report_file.write_text(report_md, encoding="utf-8")
        print(f"Results exported to {export_path}")


if __name__ == "__main__":
    main()
