import pandas as pd

from co2_analysis.exploratory import numeric_frame
from co2_analysis.models import (
    FEATURES,
    RANDOM_STATE,
    TARGET,
    TEST_SIZE,
    fit_single_feature_regressions,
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
