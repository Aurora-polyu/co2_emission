import subprocess
import sys
from pathlib import Path

import pandas as pd

from co2_analysis.data import REQUIRED_COLUMNS


def test_run_analysis_writes_metrics_file(tmp_path: Path):
    """The CLI must produce metrics from a valid supplied dataset."""
    rows = []
    for index in range(30):
        rows.append(
            {
                "Make": "TEST",
                "Model": f"MODEL-{index}",
                "Vehicle Class": "COMPACT",
                "Engine Size(L)": 1.0 + index / 10,
                "Cylinders": 4 + index % 3,
                "Transmission": "AS5",
                "Fuel Type": "Z",
                "Fuel Consumption City (L/100 km)": 8.0 + index / 10,
                "Fuel Consumption Hwy (L/100 km)": 6.0 + index / 10,
                "Fuel Consumption Comb (L/100 km)": 7.0 + index / 10,
                "Fuel Consumption Comb (mpg)": 40 - index / 2,
                "CO2 Emissions(g/km)": 150 + index * 3,
            }
        )
    data_path = tmp_path / "co2_emission.csv"
    pd.DataFrame(rows, columns=REQUIRED_COLUMNS).to_csv(data_path, index=False)
    output_path = tmp_path / "outputs"

    result = subprocess.run(
        [
            sys.executable,
            "scripts/run_analysis.py",
            "--data",
            str(data_path),
            "--output",
            str(output_path),
        ],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert (output_path / "metrics.json").exists()
    assert (output_path / "descriptive_statistics.csv").exists()
    assert (output_path / "figures" / "correlation_heatmap.png").exists()
    assert (output_path / "figures" / "multiple_regression_residuals.png").exists()
