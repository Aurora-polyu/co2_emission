import pandas as pd
from sklearn.metrics import mean_squared_error, r2_score

from co2_analysis.exploratory import descriptive_statistics, numeric_frame
from co2_analysis.models import (
    FEATURES,
    RANDOM_STATE,
    TARGET,
    TEST_SIZE,
    fit_single_feature_regressions,
    fit_fuel_type_regressions,
)


def test_multiple_regression_uses_original_holdout_configuration():
    assert FEATURES == [
        "Engine Size(L)",
        "Cylinders",
        "Fuel Consumption City (L/100 km)",
        "Fuel Consumption Hwy (L/100 km)",
        "Fuel Consumption Comb (L/100 km)",
        "Fuel Consumption Comb (mpg)",
    ]
    assert TARGET == "CO2 Emissions(g/km)"
    assert (TEST_SIZE, RANDOM_STATE) == (0.3, 0)


def test_numeric_frame_preserves_the_notebooks_explicit_row_slice():
    df = pd.DataFrame(
        {column: range(7386) for column in FEATURES + [TARGET]}
    )

    frame = numeric_frame(df)

    assert list(frame.columns) == FEATURES + [TARGET]
    assert frame.index.tolist() == list(range(7385))


def test_single_feature_regressions_retain_only_the_original_five_models():
    df = pd.DataFrame(
        {column: range(10) for column in FEATURES + [TARGET]}
    )

    results = fit_single_feature_regressions(df)

    assert list(results) == FEATURES[:5]


def test_descriptive_statistics_match_the_notebooks_dataframe_describe():
    df = pd.DataFrame({column: range(4) for column in FEATURES + [TARGET]})

    assert descriptive_statistics(df).equals(df.describe())


def test_fuel_type_regressions_preserve_original_groups_features_and_metrics():
    rows = []
    for fuel_type, offset in (("E", 0), ("Z", 20), ("D", 30), ("X", 40), ("N", 50)):
        for index in range(3):
            rows.append(
                {
                    "Fuel Type": fuel_type,
                    "Engine Size(L)": index + offset,
                    "Cylinders": index + offset + 1,
                    "Fuel Consumption City (L/100 km)": index + offset + 2,
                    "Fuel Consumption Hwy (L/100 km)": index + offset + 3,
                    "Fuel Consumption Comb (L/100 km)": index + offset + 4,
                    "Fuel Consumption Comb (mpg)": index + offset + 5,
                    TARGET: 3 * index + offset,
                }
            )
    df = pd.DataFrame(rows)

    results = fit_fuel_type_regressions(df)

    assert list(results) == [
        "Engine Size(L)",
        "Cylinders",
        "Fuel Consumption Hwy (L/100 km)",
        "Fuel Consumption City (L/100 km)",
        "Fuel Consumption Comb (L/100 km)",
    ]
    assert set(results["Engine Size(L)"]) == {"E", "non_E"}
    for feature_results in results.values():
        for result in feature_results.values():
            assert result["r2"] == r2_score(result["y"], result["y_pred"])
            assert result["mse"] == mean_squared_error(result["y"], result["y_pred"])
