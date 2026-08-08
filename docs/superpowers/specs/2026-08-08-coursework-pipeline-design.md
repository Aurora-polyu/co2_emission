# Coursework Pipeline Design

## Goal

Turn the original CO2-emission coursework analysis into a small, runnable Python repository while preserving the original analytical methods and keeping the source dataset out of version control.

## Scope

- Create a Git repository and the approved project layout.
- Preserve every supplied original file byte-for-byte.
- Retain the original predictors, target, 70/30 split, random seed, regressions, exploratory plots, and fuel-type exploration.
- Add a single command that reads a local dataset and recreates the analyses and outputs.
- Add lightweight tests for data loading and the fixed analysis configuration.

## Non-goals

- No new models, feature engineering, statistical claims, or changed metrics.
- No corrections to the original OLS specification, multicollinearity treatment, or report content in this phase.
- Do not publish, redistribute, or commit the course-provided CSV.
- Do not publish the original group report or declaration form.

## Layout

```text
data/README.md                 Dataset placement and provenance boundary
legacy/                        Unchanged original notebook
src/co2_analysis/data.py       Dataset path and column validation
src/co2_analysis/exploratory.py Descriptive statistics and correlations
src/co2_analysis/models.py     Original regression configurations and metrics
src/co2_analysis/plots.py      Original plot families
scripts/run_analysis.py        Command-line analysis entry point
tests/                         Lightweight reproducibility checks
```

## Data Flow

`scripts/run_analysis.py` loads `data/co2_emission.csv`, validates the columns, runs descriptive/correlation analysis, executes the original regression configurations, and writes figures and machine-readable metrics under `outputs/`. The ignored dataset stays local; source code, tests, and dataset instructions are suitable for publication.

## Operational Repair

The original notebook has one incomplete duplicate plotting cell using undefined `y1`, `y1_pred`, `y2`, and `y2_pred`. The runnable pipeline will not include that dead cell. All executed notebook analyses and their original parameters remain represented.

## Verification

- Tests confirm the expected input schema and fixed train/test configuration.
- A local run confirms figures and metrics are emitted from the user-supplied local CSV.
- Git status confirms the CSV, original reports, notebook outputs, and generated results are not tracked.
