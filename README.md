# CO2 Emission Coursework Pipeline

This repository makes the original CO2-emission coursework analysis
reproducible from a local copy of the course dataset. It is a preservation and
execution package, not an analytical upgrade.

## Run locally

Use Python 3.12 or newer. Create and activate an environment, then install the
analysis dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Place the user-provided CSV at `data/co2_emission.csv`. The file stays local:
all CSV files under `data/` are ignored and must not be committed or
redistributed.

Run the preserved analysis from the repository root:

```bash
PYTHONPATH=src python scripts/run_analysis.py --data data/co2_emission.csv --output outputs
```

The command writes `outputs/metrics.json` plus the original histogram,
scatter, correlation-heatmap, fitted-line, residual, and fuel-type figures.
`outputs/` is generated locally and ignored by Git.

To run the reproducibility checks:

```bash
PYTHONPATH=src python -m pytest -v
```

## Original-work boundaries

`legacy/Group 8 CO2 Emission.ipynb` is the byte-for-byte historical copy of
the supplied notebook. The root notebook, supplied CSV, original DOCX report,
and declaration form remain local source artifacts and are not tracked or
published by this repository.

The runnable pipeline preserves the coursework's predictors, target, 70/30
split, random seed, regression types, and plot families. It omits only the
notebook's unexecuted duplicate plotting cell that references undefined
variables. This phase makes no analytical upgrade: it adds no models, feature
engineering, revised statistical claims, or altered findings.
