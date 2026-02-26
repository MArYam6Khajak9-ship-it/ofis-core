# OFIS‑Core Operator Demo (v1.5)

OFIS‑Core is a rule‑based decision‑support prototype for oil and gas production operations.  Version 1.5 introduces a demo workflow suitable for operators and stakeholders, with deterministic scenarios, exportable outputs and an improved user interface.  It remains fully synthetic and explainable — no machine learning or real data are used.

## Setup

1. **Create a virtual environment (recommended)**

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**

   Use the provided `requirements.txt` to install all required packages (Streamlit, pandas, numpy, etc.):

   ```sh
   pip install -r requirements.txt
   ```

3. **Verify installation**

   After installation, you should be able to run `streamlit` from the command line.  The following command should output the Streamlit version:

   ```sh
   python -c "import streamlit; print(streamlit.__version__)"
   ```

## Running the Operator Demo UI

Launch the Streamlit application using:

```sh
streamlit run ofis_core/app.py
```

This will open a web application in your browser.  Navigate to the **Demo Workflow** page to select a scenario, choose the number of wells and run the analysis.  Each step of the workflow is presented as a tab: Diagnosis, Triage, Recommendations, Summary and Export.  Use the **Scenario Catalog** page to view descriptions, seeds and expected top causes for all available scenarios.

## Command‑Line Interface

For scripted demos or environments where Streamlit is unavailable, use the CLI provided in `ofis_core/cli.py`:

```sh
python -m ofis_core.cli --case "Mixed Failures A" --seed 123 --n-wells 20 --export-dir outputs
```

This command runs the **Mixed Failures A** scenario with seed 123, prints a summary to the console and writes CSV files and a markdown report into the `outputs` directory.  Run `python -m ofis_core.cli --list-cases` to list available scenarios.

## Deterministic Seeds

A central registry defines default seeds for all synthetic scenarios to ensure reproducibility.  You can override the seed in the UI or CLI, but using the same seed will always produce the same results.  See `ofis_core/seed_registry.py` for the complete mapping.

## How to Demo OFIS‑Core in 5 Minutes

1. **Start the UI**: `streamlit run ofis_core/app.py` and open the browser.
2. **Explore the Scenario Catalog** to understand the available scenarios, their descriptions, default seeds and expected top causes.
3. **Run a Scenario**: Go to **Demo Workflow**, select a scenario (e.g., *Mixed Failures A*) and click **Run Analysis**.  Inspect the diagnostic summary, triage ranking and recommendations in the tabs.
4. **Review the Summary** to see key metrics (total wells, total lost production, top causes, critical wells) and verify the seed used for reproducibility.
5. **Export Results**: In the *Export* tab, download CSV files for the diagnosis, triage and recommendations, or download a markdown report summarizing the scenario.  Share these outputs with stakeholders for discussion.

## Contributing

   This project is intentionally simple to emphasize explainability and modularity.  Feel free to extend the rules, add new synthetic scenarios or improve the user interface.  Please avoid adding machine‑learning components or real data to this repository.
pip install -r requirements.txt
   pip install streamlit
