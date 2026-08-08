from pathlib import Path

import pandas as pd
import pytest

from co2_analysis.data import REQUIRED_COLUMNS, load_dataset


def test_required_columns_include_original_target_and_predictors():
    assert REQUIRED_COLUMNS == [
        "Make",
        "Model",
        "Vehicle Class",
        "Engine Size(L)",
        "Cylinders",
        "Transmission",
        "Fuel Type",
        "Fuel Consumption City (L/100 km)",
        "Fuel Consumption Hwy (L/100 km)",
        "Fuel Consumption Comb (L/100 km)",
        "Fuel Consumption Comb (mpg)",
        "CO2 Emissions(g/km)",
    ]


def test_load_dataset_reads_original_schema(tmp_path: Path):
    path = tmp_path / "co2_emission.csv"
    pd.DataFrame([{column: 1 for column in REQUIRED_COLUMNS}]).to_csv(path, index=False)

    assert list(load_dataset(path).columns) == REQUIRED_COLUMNS


def test_load_dataset_reports_missing_columns(tmp_path: Path):
    path = tmp_path / "co2_emission.csv"
    pd.DataFrame({"Make": ["ACURA"]}).to_csv(path, index=False)

    with pytest.raises(ValueError, match="missing required columns"):
        load_dataset(path)
