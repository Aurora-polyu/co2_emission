# Coursework Pipeline Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a small, reproducible Python repository that reruns the original CO2-emission coursework analysis from a local, untracked CSV.

**Architecture:** A narrow package separates file loading, original calculations, and figure production. `scripts/run_analysis.py` coordinates those functions and writes only derived artifacts under `outputs/`; the original notebook is preserved unchanged under `legacy/`.

**Tech Stack:** Python 3.12+, pandas, numpy, matplotlib, seaborn, scikit-learn, statsmodels, pytest.

## Global Constraints

- Preserve the supplied CSV, notebook, DOCX report, and declaration byte-for-byte.
- Do not commit or redistribute the CSV, original report, declaration, or generated outputs.
- Preserve the original six predictors, CO2 target, 70/30 split, `random_state=0`, regression types, and plot families.
- Omit only the approved unexecuted duplicate notebook cell that references undefined `y1`, `y1_pred`, `y2`, and `y2_pred`.
- Do not change model design, feature choices, or reported findings in this phase.

---

### Task 1: Repository boundary and local-data contract

**Files:**
- Create: `.gitignore`
- Create: `README.md`
- Create: `requirements.txt`
- Create: `data/README.md`
- Create: `src/co2_analysis/__init__.py`
- Create: `tests/test_data.py`
- Test: `tests/test_data.py`

**Interfaces:**
- Consumes: a user-provided `data/co2_emission.csv` with the original twelve columns.
- Produces: a documented, ignored local-data boundary and a pytest collection baseline.

- [ ] **Step 1: Write the failing schema test**

```python
from co2_analysis.data import REQUIRED_COLUMNS


def test_required_columns_include_original_target_and_predictors():
    assert "CO2 Emissions(g/km)" in REQUIRED_COLUMNS
    assert len(REQUIRED_COLUMNS) == 12
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `python -m pytest tests/test_data.py -v`

Expected: FAIL because `co2_analysis.data` does not exist.

- [ ] **Step 3: Add the minimum repository files**

Create a `.gitignore` that excludes `data/*.csv`, `outputs/`, Jupyter checkpoints, Python caches, and `.DS_Store`; retain `data/README.md`. Document the single local-data placement requirement in README and data README, and pin the notebook’s analysis libraries as unbounded minimum dependencies in `requirements.txt`.

- [ ] **Step 4: Add the package marker and required-column contract**

Create `src/co2_analysis/__init__.py` and `src/co2_analysis/data.py`, defining `REQUIRED_COLUMNS` in the exact source-column order.

- [ ] **Step 5: Run the test to verify it passes**

Run: `PYTHONPATH=src python -m pytest tests/test_data.py -v`

Expected: PASS.

- [ ] **Step 6: Commit the task**

```bash
git add .gitignore README.md requirements.txt data src tests
git commit -m "chore: establish reproducible repository boundary"
```

### Task 2: Test-first dataset loading

**Files:**
- Create: `src/co2_analysis/data.py`
- Modify: `tests/test_data.py`
- Test: `tests/test_data.py`

**Interfaces:**
- Consumes: `load_dataset(path: Path) -> pandas.DataFrame`.
- Produces: a DataFrame containing every original source column, or a `FileNotFoundError`/`ValueError` that names the missing file or columns.

- [ ] **Step 1: Write failing loader tests**

```python
from pathlib import Path
import pandas as pd
import pytest
from co2_analysis.data import REQUIRED_COLUMNS, load_dataset


def test_load_dataset_reads_original_schema(tmp_path: Path):
    path = tmp_path / "co2_emission.csv"
    pd.DataFrame([{column: 1 for column in REQUIRED_COLUMNS}]).to_csv(path, index=False)
    assert list(load_dataset(path).columns) == REQUIRED_COLUMNS


def test_load_dataset_reports_missing_columns(tmp_path: Path):
    path = tmp_path / "co2_emission.csv"
    pd.DataFrame({"Make": ["ACURA"]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="missing required columns"):
        load_dataset(path)
```

- [ ] **Step 2: Run the tests to verify expected failure**

Run: `PYTHONPATH=src python -m pytest tests/test_data.py -v`

Expected: FAIL because `load_dataset` does not exist.

- [ ] **Step 3: Implement the minimal loader**

Define `load_dataset(path)` using `pandas.read_csv`; raise `ValueError` listing missing columns when the schema is incomplete. Do not drop rows, deduplicate, transform values, or alter source columns.

- [ ] **Step 4: Run the tests to verify they pass**

Run: `PYTHONPATH=src python -m pytest tests/test_data.py -v`

Expected: PASS.

- [ ] **Step 5: Commit the task**

```bash
git add src/co2_analysis/data.py tests/test_data.py
git commit -m "feat: load validated local CO2 dataset"
```

### Task 3: Original calculation modules

**Files:**
- Create: `src/co2_analysis/exploratory.py`
- Create: `src/co2_analysis/models.py`
- Create: `tests/test_models.py`
- Test: `tests/test_models.py`

**Interfaces:**
- Consumes: a loaded source DataFrame.
- Produces: `numeric_frame(df)`, `correlation_matrix(df)`, `fit_original_ols(df)`, `fit_multiple_regression(df)`, and `fit_single_feature_regressions(df)`.

- [ ] **Step 1: Write failing configuration tests**

```python
from co2_analysis.models import FEATURES, TARGET, TEST_SIZE, RANDOM_STATE


def test_multiple_regression_uses_original_holdout_configuration():
    assert FEATURES == [
        "Engine Size(L)", "Cylinders", "Fuel Consumption City (L/100 km)",
        "Fuel Consumption Hwy (L/100 km)", "Fuel Consumption Comb (L/100 km)",
        "Fuel Consumption Comb (mpg)",
    ]
    assert TARGET == "CO2 Emissions(g/km)"
    assert (TEST_SIZE, RANDOM_STATE) == (0.3, 0)
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `PYTHONPATH=src python -m pytest tests/test_models.py -v`

Expected: FAIL because `co2_analysis.models` does not exist.

- [ ] **Step 3: Implement calculations without changing methods**

Implement descriptive numeric-frame selection and Pearson correlation. Implement the original Statsmodels OLS call without an added intercept as `fit_original_ols(df)` for notebook compatibility. Implement the original scikit-learn multiple regression and each original single-feature regression using exactly the specified split configuration; return metrics and fitted/predicted values needed by plotting. Do not reinterpret or correct the OLS output in this phase.

- [ ] **Step 4: Run the focused tests**

Run: `PYTHONPATH=src python -m pytest tests/test_models.py -v`

Expected: PASS.

- [ ] **Step 5: Commit the task**

```bash
git add src/co2_analysis/exploratory.py src/co2_analysis/models.py tests/test_models.py
git commit -m "feat: separate original analysis calculations"
```

### Task 4: Original plot families and runnable entry point

**Files:**
- Create: `src/co2_analysis/plots.py`
- Create: `scripts/run_analysis.py`
- Create: `tests/test_runner.py`
- Test: `tests/test_runner.py`

**Interfaces:**
- Consumes: `python scripts/run_analysis.py --data data/co2_emission.csv --output outputs`.
- Produces: `outputs/metrics.json`, histogram/scatter/correlation/residual figures, and console summary of existing model metrics.

- [ ] **Step 1: Write a failing runner-output test**

```python
import subprocess
import sys
from pathlib import Path

import pandas as pd

from co2_analysis.data import REQUIRED_COLUMNS


def test_run_analysis_writes_metrics_file(tmp_path: Path):
    data_path = tmp_path / "co2_emission.csv"
    rows = []
    for index in range(30):
        rows.append({
            "Make": "TEST", "Model": f"MODEL-{index}", "Vehicle Class": "COMPACT",
            "Engine Size(L)": 1.0 + index / 10, "Cylinders": 4 + index % 3,
            "Transmission": "AS5", "Fuel Type": "Z",
            "Fuel Consumption City (L/100 km)": 8.0 + index / 10,
            "Fuel Consumption Hwy (L/100 km)": 6.0 + index / 10,
            "Fuel Consumption Comb (L/100 km)": 7.0 + index / 10,
            "Fuel Consumption Comb (mpg)": 40 - index / 2,
            "CO2 Emissions(g/km)": 150 + index * 3,
        })
    pd.DataFrame(rows, columns=REQUIRED_COLUMNS).to_csv(data_path, index=False)
    output_path = tmp_path / "outputs"
    result = subprocess.run(
        [sys.executable, "scripts/run_analysis.py", "--data", str(data_path), "--output", str(output_path)],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert (output_path / "metrics.json").exists()
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `PYTHONPATH=src python -m pytest tests/test_runner.py -v`

Expected: FAIL because the runner does not exist.

- [ ] **Step 3: Implement the original visualization sequence and CLI**

Use Matplotlib/Seaborn to recreate the histogram, scatter, correlation heatmap, fitted-line, and residual plot families from the notebook. The CLI uses an Agg backend, creates its supplied output directory, runs the preserved analyses, and writes JSON metrics. Exclude the approved undefined-variable duplicate plot.

- [ ] **Step 4: Run the focused runner test and original-data smoke run**

Run: `PYTHONPATH=src python -m pytest tests/test_runner.py -v && PYTHONPATH=src python scripts/run_analysis.py --data data/co2_emission.csv --output /tmp/co2-emission-output`

Expected: PASS; figures and `metrics.json` exist under the output directory.

- [ ] **Step 5: Commit the task**

```bash
git add src/co2_analysis/plots.py scripts/run_analysis.py tests/test_runner.py
git commit -m "feat: add runnable original analysis pipeline"
```

### Task 5: Preserve source artifacts and publication check

**Files:**
- Create: `legacy/Group 8 CO2 Emission.ipynb`
- Modify: `README.md`
- Test: Git status and full pytest suite.

**Interfaces:**
- Consumes: the original notebook from the repository root.
- Produces: an unchanged historical notebook and a documented public run workflow.

- [ ] **Step 1: Copy the original notebook without modification**

Run: `cp "Group 8 CO2 Emission.ipynb" "legacy/Group 8 CO2 Emission.ipynb"`

- [ ] **Step 2: Verify the notebook copy matches its original checksum**

Run: `shasum -a 256 "Group 8 CO2 Emission.ipynb" "legacy/Group 8 CO2 Emission.ipynb"`

Expected: both hashes match exactly.

- [ ] **Step 3: Finish the README run instructions**

Document environment setup, the local-data placement path, the exact CLI invocation, generated outputs, original-work boundaries, and the fact that no analytical upgrade is included in this phase.

- [ ] **Step 4: Run the final checks**

Run: `PYTHONPATH=src python -m pytest -v && git diff --check && git status --short`

Expected: all tests pass; whitespace check is clean; the CSV, DOCX files, root notebook, generated outputs, and `.DS_Store` remain untracked/ignored.

- [ ] **Step 5: Commit the task**

```bash
git add README.md legacy
git commit -m "docs: document original coursework pipeline"
```
