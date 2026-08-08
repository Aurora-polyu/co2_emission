"""Source-dataset schema contract."""

from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = [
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


def load_dataset(path: Path) -> pd.DataFrame:
    """Read a source dataset without altering its columns or values."""
    dataset = pd.read_csv(path)
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in dataset.columns]
    if missing_columns:
        raise ValueError(
            "missing required columns: " + ", ".join(missing_columns)
        )
    return dataset
