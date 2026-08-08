"""Original coursework plot families written as image files."""

from pathlib import Path
import re

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression

from co2_analysis.exploratory import correlation_matrix
from co2_analysis.models import FEATURES, TARGET


def _filename(value: str) -> str:
    """Create a stable, readable file name from a notebook label."""
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")


def _save(figure: plt.Figure, path: Path) -> None:
    figure.savefig(path, bbox_inches="tight")
    plt.close(figure)


def _original_residual_plot(
    result: dict, output_path: Path, title: str, x_max: int
) -> None:
    figure, axis = plt.subplots()
    axis.scatter(
        result["y_train_pred"],
        result["y_train"] - result["y_train_pred"],
        c="steelblue",
        marker="o",
        edgecolor="white",
        label="Training data",
    )
    axis.scatter(
        result["y_test_pred"],
        result["y_test"] - result["y_test_pred"],
        c="red",
        marker="s",
        edgecolor="white",
        label="Test data",
    )
    axis.set_title(title)
    axis.set_xlabel("Predicted Values")
    axis.set_ylabel("Residuals")
    axis.legend(loc="upper left")
    axis.hlines(y=0, xmin=100, xmax=x_max, color="black", lw=2)
    axis.set_xlim([100, x_max])
    _save(figure, output_path)


def _fuel_type_regression_plot(
    df: pd.DataFrame, feature: str, output_path: Path
) -> None:
    """Recreate the notebook's E-versus-other fitted-line plot."""
    first_group = df[df["Fuel Type"] == "E"]
    second_group = df[df["Fuel Type"].isin(["Z", "D", "X", "N"])]
    if first_group.empty or second_group.empty:
        return

    figure, axis = plt.subplots()
    for group, color, label in (
        (first_group, "blue", "(1)"),
        (second_group, "red", "(2)"),
    ):
        values = group[[feature]]
        response = group[TARGET]
        model = LinearRegression().fit(values, response)
        axis.scatter(values, response, color=color, label=label)
        axis.plot(values.values, model.predict(values), color="black", lw=2)
    axis.set_xlabel(feature)
    axis.set_ylabel(TARGET)
    axis.legend(loc="upper left")
    _save(figure, output_path)


def _fuel_type_scatter_plot(
    df: pd.DataFrame,
    feature: str,
    x_label: str,
    x_max: int,
    output_path: Path,
) -> None:
    """Recreate the notebook's E-versus-other scatter plot family."""
    first_group = df[df["Fuel Type"] == "E"]
    second_group = df[df["Fuel Type"].isin(["Z", "D", "X", "N"])]
    if first_group.empty or second_group.empty:
        return

    figure, axis = plt.subplots()
    axis.scatter(
        first_group[[feature]],
        first_group[TARGET],
        c="steelblue",
        marker="o",
        edgecolor="white",
        label=f"{feature}(1)",
    )
    axis.scatter(
        second_group[[feature]],
        second_group[TARGET],
        c="red",
        marker="s",
        edgecolor="white",
        label=f"{feature}(2)",
    )
    axis.set_xlabel(x_label)
    axis.set_ylabel(TARGET)
    axis.legend(loc="upper left")
    axis.hlines(y=0, xmin=0, xmax=x_max, color="black", lw=2)
    axis.set_xlim([0, x_max])
    _save(figure, output_path)


def _fuel_type_residual_plot(
    df: pd.DataFrame, feature: str, output_path: Path
) -> None:
    """Recreate the notebook's E-versus-other residual plot family."""
    first_group = df[df["Fuel Type"] == "E"]
    second_group = df[df["Fuel Type"].isin(["Z", "D", "X", "N"])]
    if first_group.empty or second_group.empty:
        return

    figure, axis = plt.subplots()
    for group, color, marker, label in (
        (first_group, "steelblue", "o", "Predict(1)"),
        (second_group, "red", "s", "Predict(2)"),
    ):
        values = group[[feature]]
        response = group[TARGET]
        predicted = LinearRegression().fit(values, response).predict(values)
        axis.scatter(
            predicted,
            response - predicted,
            c=color,
            marker=marker,
            edgecolor="white",
            label=label,
        )
    axis.set_title("Relationship between Predicted Values and Residuals (1)")
    axis.set_xlabel("Predicted Values")
    axis.set_ylabel("Residuals")
    axis.legend(loc="upper left")
    axis.hlines(y=0, xmin=50, xmax=600, color="black", lw=2)
    axis.set_xlim([50, 600])
    _save(figure, output_path)


def write_original_plots(
    df: pd.DataFrame,
    output_dir: Path,
    multiple_result: dict,
    single_results: dict[str, dict],
) -> list[Path]:
    """Write all defined histogram, scatter, heatmap, fitted-line, and residual plots.

    The undefined-variable duplicate residual cell in the notebook is intentionally
    omitted. Grouped E-versus-other figures are skipped when either original group
    is absent, so a valid schema-only dataset remains runnable.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    created: list[Path] = []

    for feature in FEATURES:
        figure, axis = plt.subplots()
        axis.hist(df[feature], bins=10)
        axis.set_xlabel(feature)
        axis.set_ylabel("frequency")
        path = output_dir / f"histogram_{_filename(feature)}.png"
        _save(figure, path)
        created.append(path)

    scatter_titles = [
        "Relationship between Engine Size and CO2 emission",
        "Relationship between Cylinders and CO2 emission",
        "Relationship between fuel consumption city and CO2 emission",
        "Relationship between fuel consumption highway and CO2 emission",
        "Relationship between fuel consumption combination and CO2 emission",
        "Relationship between fuel consumption combination and CO2 emission",
    ]
    scatter_xlabels = [
        "Engine Size(L)",
        "Cylinders",
        "Fuel Consumption City",
        "Fuel Consumption Hwy",
        "Fuel Consumption combination (L/100 km)",
        "Fuel Consumption combination（mpg)",
    ]
    for feature, title, x_label in zip(FEATURES, scatter_titles, scatter_xlabels):
        figure, axis = plt.subplots()
        axis.scatter(df[feature], df[TARGET], color="blue")
        axis.set_title(title)
        axis.set_xlabel(x_label)
        axis.set_ylabel("CO2 emission")
        path = output_dir / f"scatter_{_filename(feature)}.png"
        _save(figure, path)
        created.append(path)

    figure, axis = plt.subplots()
    sns.heatmap(correlation_matrix(df), annot=True, cmap="Greens", ax=axis)
    path = output_dir / "correlation_heatmap.png"
    _save(figure, path)
    created.append(path)

    path = output_dir / "multiple_regression_residuals.png"
    _original_residual_plot(
        multiple_result,
        path,
        "Relationship between Predicted Values and Residuals",
        500,
    )
    created.append(path)

    for index, (feature, result) in enumerate(single_results.items(), start=1):
        figure, axis = plt.subplots()
        axis.scatter(
            result["x_train"],
            result["y_train"],
            c="steelblue",
            marker="o",
            edgecolor="white",
            s=70,
            label="Training data",
        )
        axis.scatter(
            result["x_test"],
            result["y_test"],
            c="red",
            marker="s",
            edgecolor="white",
            s=70,
            label="Test data",
        )
        axis.plot(
            result["x_train"].values,
            result["model"].predict(result["x_train"]),
            color="black",
            lw=2,
        )
        axis.legend(loc="upper left")
        axis.set_title(f"Relationship between {feature} and CO2 Emission")
        axis.set_xlabel(feature)
        axis.set_ylabel("CO2 Emission")
        path = output_dir / f"fitted_line_{_filename(feature)}.png"
        _save(figure, path)
        created.append(path)

        path = output_dir / f"residuals_{_filename(feature)}.png"
        _original_residual_plot(
            result,
            path,
            f"Relationship between Predicted Values and Residuals ({index})",
            600,
        )
        created.append(path)

    figure, axis = plt.subplots()
    sns.scatterplot(
        data=df,
        x="Fuel Consumption City (L/100 km)",
        y=TARGET,
        hue="Fuel Type",
        palette="deep",
        ax=axis,
    )
    path = output_dir / "fuel_type_city_scatter.png"
    _save(figure, path)
    created.append(path)

    grouped_plot_specs = [
        ("Engine Size(L)", "Engine Size(L)", 10),
        ("Cylinders", "Cylinders", 20),
        ("Fuel Consumption Hwy (L/100 km)", "Fuel Consumption City (L/100 km)", 25),
        ("Fuel Consumption City (L/100 km)", "Fuel Consumption Hwy (L/100 km)", 35),
        ("Fuel Consumption Comb (L/100 km)", "Fuel Consumption Comb (L/100 km)", 30),
    ]
    for feature, x_label, x_max in grouped_plot_specs:
        path = output_dir / f"fuel_type_scatter_{_filename(feature)}.png"
        _fuel_type_scatter_plot(df, feature, x_label, x_max, path)
        if path.exists():
            created.append(path)

        path = output_dir / f"fuel_type_fitted_line_{_filename(feature)}.png"
        _fuel_type_regression_plot(df, feature, path)
        if path.exists():
            created.append(path)

        path = output_dir / f"fuel_type_residuals_{_filename(feature)}.png"
        _fuel_type_residual_plot(df, feature, path)
        if path.exists():
            created.append(path)

    return created
