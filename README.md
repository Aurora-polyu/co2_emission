# Vehicle CO2 Emission Analysis

**Reproducible linear-regression, residual-diagnostic, and fuel-type stratification pipeline for vehicle CO2 emissions.**

**Technical Paper:** [Compiled PDF](paper/report.pdf) | [LaTeX Source](paper/main.tex) | **Dataset Contract:** [data/README.md](data/README.md)

This repository implements a deterministic, tested Python pipeline analyzing the relationship between vehicle characteristics, fuel consumption, fuel type, and CO2 emissions across **7,385 vehicle records**. Originally developed as a notebook-based study, the workflow has been refactored into modular source code, machine-readable outputs (`outputs/metrics.json`), reproducible composite paper figures (`paper/report_figures/`), and automated fidelity tests.

---

## Motivation

- **Aggregate accuracy hides subgroup structure:** A high overall $R^2$ can still mask distinct physical relationships across fuel types (such as ethanol-blend `E` vs. gasoline/diesel/natural-gas vehicles) unless residuals are inspected explicitly.
- **Collinear fuel-use predictors complicate interpretation:** City, highway, and combined fuel consumption share pairwise Pearson correlations above $0.95$, requiring careful separation between predictive performance and individual coefficient interpretation.
- **Reproducibility over notebook-only scripts:** Converting exploratory coursework into a schema-validated, seed-fixed, CI-tested package ensures every reported metric and figure can be verified deterministically.

---

## Key Findings

### 1. Fuel consumption dominates physical engine specs, with strong multicollinearity

Across the 7,385 vehicle records (mean CO2 = `250.58 g/km`, range `96.0–522.0 g/km`), direct fuel-consumption measures correlate most strongly with emissions (`r = 0.92` for city and combined L/100 km; `r = -0.91` for combined mpg), ahead of engine size (`r = 0.85`) and cylinders (`r = 0.83`). Fuel-consumption variables are also tightly intercorrelated (`r = 0.95–0.99`).

![Pearson correlation matrix for the six numerical predictors and CO2 emissions](paper/report_figures/fig03_correlation_heatmap.png)

### 2. Six-feature regression reaches held-out $R^2 = 0.8943$, outperforming every single predictor

Evaluated on a fixed 70/30 train–test split (`random_state = 0`), the six-feature multiple linear regression achieves held-out **$R^2 = 0.8943$** and **$\text{MSE} = 359.04$**. Among single predictors, combined and city fuel consumption perform nearly identically ($R^2 \approx 0.838$), far ahead of engine size and cylinder count—yet their residual plots expose clearly separated bands.

| Model (Held-Out 70/30 Split) | Test $R^2$ | Test MSE |
| :--- | ---: | ---: |
| **Six-feature multiple regression** | **0.8943** | **359.04** |
| Combined fuel consumption (L/100 km) | 0.8379 | 550.56 |
| City fuel consumption (L/100 km) | 0.8377 | 551.17 |
| Highway fuel consumption (L/100 km) | 0.7827 | 738.02 |
| Engine size (L) | 0.7163 | 963.41 |
| Cylinders | 0.6754 | 1102.33 |

![Comparison of fitted relationships and residuals for engine size and combined fuel consumption](paper/report_figures/fig05_single_feature_comparison.png)

### 3. Residual bands are explained by fuel type (`E` vs. non-`E`)

Coloring consumption-versus-emission scatter plots by fuel type reveals that ethanol-blend vehicles (`E`) follow a distinct, lower-slope emission line relative to the non-`E` group (`Z`, `D`, `X`, `N`), explaining the multi-band residual structure seen in the aggregate models.

![Fuel-type structure in city and combined fuel consumption](paper/report_figures/fig06_fuel_type_discovery.png)

### 4. Fuel-type stratification tightens within-group linear fits ($R^2 > 0.98$ for combined fuel use)

Fitting separate within-group linear regressions for `E` and non-`E` raises in-sample $R^2$ for combined fuel consumption to **$0.9815$ (`E`)** and **$0.9905$ (non-`E`)**, with residual spread collapsing sharply compared to the pooled fit.

| Predictor (In-Sample Within-Group Fit) | `E` $R^2$ | `E` MSE | Non-`E` $R^2$ | Non-`E` MSE |
| :--- | ---: | ---: | ---: | ---: |
| **Combined fuel consumption (L/100 km)** | **0.9815** | **40.84** | **0.9905** | **32.81** |
| City fuel consumption (L/100 km) | 0.9645 | 78.49 | 0.9763 | 81.78 |
| Highway fuel consumption (L/100 km) | 0.9434 | 125.23 | 0.9336 | 229.37 |
| Engine size (L) | 0.6992 | 665.32 | 0.7248 | 950.55 |
| Cylinders | 0.6322 | 813.44 | 0.6924 | 1062.39 |

![Fuel-type subgroup regressions and residuals for highway, city, and combined fuel consumption](paper/report_figures/fig07_fuel_type_subgroup_results.png)

---

## Methodology

- **Schema Validation (`src/co2_analysis/data.py`):** Loads the source CSV and enforces all 12 required columns before modeling.
- **Exploratory Analysis (`src/co2_analysis/exploratory.py`):** Computes descriptive statistics (`outputs/descriptive_statistics.csv`) and the Pearson correlation matrix across the six numerical predictors and target.
- **Regression Suite (`src/co2_analysis/models.py`):** Fits the six-feature multiple linear regression and five single-feature models on a deterministic 70/30 split (`random_state = 0`), performs `E` vs. non-`E` fuel-type subgroup regressions, and retains the historical uncentered `statsmodels` OLS check (`R² = 0.9931`, adjusted `R² = 0.9930`) for methodological fidelity.
- **Visualization & Report Figures (`src/co2_analysis/plots.py`, `scripts/create_fig0*.py`):** Generates the complete 40-plot diagnostic suite under `outputs/figures/` and composes the 7 publication figures in `paper/report_figures/`.

---

## Quickstart

Requires **Python 3.12+**.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### Run the analysis pipeline

Place an authorized copy of the dataset at `data/co2_emission.csv` (see [data/README.md](data/README.md)), then run:

```bash
PYTHONPATH=src python3 scripts/run_analysis.py \
  --data data/co2_emission.csv \
  --output outputs
```

### Rebuild the composite paper figures

```bash
for script in scripts/create_fig0*.py; do
  python3 "$script"
done
```

### Run the test suite

```bash
PYTHONPATH=src python3 -m pytest -v
```

---

## Repository Structure

```text
co2_emission/
├── .github/workflows/          # GitHub Actions CI running pytest on Python 3.12
├── data/
│   └── README.md               # Local CSV placement instructions and 12-column schema
├── legacy/
│   └── Group 8 CO2 Emission.ipynb  # Historical coursework notebook retained for reference
├── outputs/
│   ├── descriptive_statistics.csv  # Summary statistics across all 7,385 records
│   ├── metrics.json                # Machine-readable R2 and MSE results for all models
│   └── figures/                    # Complete 40-figure diagnostic set generated by the pipeline
├── paper/
│   ├── main.tex                # IEEE-style LaTeX technical paper source
│   ├── report.pdf              # Compiled technical paper PDF
│   └── report_figures/         # 7 curated composite figures used in the paper and README
├── scripts/
│   ├── run_analysis.py         # End-to-end CLI analysis runner
│   └── create_fig01..07_*.py   # Reproducible presentation scripts for paper/report_figures/
├── src/co2_analysis/
│   ├── data.py                 # CSV loading and schema validation
│   ├── exploratory.py          # Descriptive statistics and Pearson correlations
│   ├── models.py               # Holdout, single-feature, OLS, and subgroup regressions
│   └── plots.py                # Diagnostic histogram, scatter, fitted-line, and residual plots
├── tests/                      # Schema, model-fidelity, and CLI runner tests (pytest)
├── .gitattributes              # Linguist rules keeping repo language stats on Python
├── CITATION.cff                # Machine-readable software citation metadata
├── LICENSE                     # MIT License
└── requirements.txt            # Pinned minimum Python dependencies
```

---

## Limitations

- **In-sample subgroup metrics:** Fuel-type subgroup regressions (`E` vs. non-`E`) are evaluated in-sample to characterize within-group linear fit and are not directly comparable to the held-out 70/30 metrics of the principal and single-feature models.
- **Multicollinearity:** High correlation among city, highway, and combined fuel consumption prevents interpreting individual multiple-regression slopes as independent effects.
- **Scope & diagnostics:** Models are purely linear and observational (no causal claims); formal normality, leverage, and heteroscedasticity tests are outside the preserved baseline workflow.
- **Dataset redistribution:** The source CSV is locally supplied and excluded from version control; all published outputs (`outputs/` and `paper/report_figures/`) are retained for direct inspection.

---

## Licensing and Citation

- **Code & Documentation License:** Released under the [MIT License](LICENSE).
- **Citation:** If you use this pipeline or analytical workflow, please cite it using GitHub's *"Cite this repository"* button or [CITATION.cff](CITATION.cff).
