"""Run the preserved CO2 coursework analyses and write their plot outputs."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

from co2_analysis.data import load_dataset
from co2_analysis.exploratory import descriptive_statistics
from co2_analysis.models import (
    fit_fuel_type_regressions,
    fit_multiple_regression,
    fit_original_ols,
    fit_single_feature_regressions,
)
from co2_analysis.plots import write_original_plots


def _metrics(ols_result, multiple_result: dict, single_results: dict[str, dict], fuel_type_results: dict[str, dict[str, dict]]) -> dict:
    return {
        "ols": {
            "r_squared": ols_result.rsquared,
            "adjusted_r_squared": ols_result.rsquared_adj,
        },
        "multiple_regression": {
            "mse": multiple_result["mse"],
            "r2": multiple_result["r2"],
        },
        "single_feature_regressions": {
            feature: {"mse": result["mse"], "r2": result["r2"]}
            for feature, result in single_results.items()
        },
        "fuel_type_regressions": {
            feature: {group: {"mse": result["mse"], "r2": result["r2"]} for group, result in groups.items()}
            for feature, groups in fuel_type_results.items()
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    dataset = load_dataset(args.data)
    ols_result = fit_original_ols(dataset)
    multiple_result = fit_multiple_regression(dataset)
    single_results = fit_single_feature_regressions(dataset)
    fuel_type_results = fit_fuel_type_regressions(dataset)
    figures_dir = args.output / "figures"
    figures = write_original_plots(
        dataset, figures_dir, multiple_result, single_results, fuel_type_results
    )
    descriptive_statistics(dataset).to_csv(args.output / "descriptive_statistics.csv")
    metrics = _metrics(ols_result, multiple_result, single_results, fuel_type_results)
    metrics_path = args.output / "metrics.json"
    metrics_path.write_text(json.dumps(metrics, indent=2) + "\n")

    print("Original model metrics")
    print(json.dumps(metrics, indent=2))
    print(f"Wrote {len(figures)} figures to {figures_dir}")


if __name__ == "__main__":
    main()
