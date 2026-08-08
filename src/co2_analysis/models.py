"""Original regression calculations from the coursework notebook."""

import pandas as pd
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

FEATURES = [
    "Engine Size(L)",
    "Cylinders",
    "Fuel Consumption City (L/100 km)",
    "Fuel Consumption Hwy (L/100 km)",
    "Fuel Consumption Comb (L/100 km)",
    "Fuel Consumption Comb (mpg)",
]
TARGET = "CO2 Emissions(g/km)"
TEST_SIZE = 0.3
RANDOM_STATE = 0
SINGLE_FEATURES = FEATURES[:5]
FUEL_TYPE_FEATURES = [
    "Engine Size(L)",
    "Cylinders",
    "Fuel Consumption Hwy (L/100 km)",
    "Fuel Consumption City (L/100 km)",
    "Fuel Consumption Comb (L/100 km)",
]


def fit_original_ols(df: pd.DataFrame):
    """Fit the notebook-compatible OLS model without an intercept."""
    x = df[FEATURES]
    y = df[TARGET]
    sm.add_constant(x)
    return sm.OLS(y, x).fit()


def _fit_regression(x: pd.DataFrame, y: pd.Series) -> dict:
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )
    model = LinearRegression()
    model.fit(x_train, y_train)
    y_train_pred = model.predict(x_train)
    y_test_pred = model.predict(x_test)
    return {
        "model": model,
        "x_train": x_train,
        "x_test": x_test,
        "y_train": y_train,
        "y_test": y_test,
        "y_train_pred": y_train_pred,
        "y_test_pred": y_test_pred,
        "mse": mean_squared_error(y_test, y_test_pred),
        "r2": r2_score(y_test, y_test_pred),
    }


def fit_multiple_regression(df: pd.DataFrame) -> dict:
    """Fit the original six-feature scikit-learn linear regression."""
    return _fit_regression(df[FEATURES], df[TARGET])


def fit_single_feature_regressions(df: pd.DataFrame) -> dict[str, dict]:
    """Fit the original one-feature regressions with the original split."""
    y = df[TARGET]
    return {feature: _fit_regression(df[[feature]], y) for feature in SINGLE_FEATURES}


def _fit_in_sample_regression(x: pd.DataFrame, y: pd.Series) -> dict:
    model = LinearRegression().fit(x, y)
    y_pred = model.predict(x)
    return {
        "model": model,
        "x": x,
        "y": y,
        "y_pred": y_pred,
        "mse": mean_squared_error(y, y_pred),
        "r2": r2_score(y, y_pred),
    }


def fit_fuel_type_regressions(df: pd.DataFrame) -> dict[str, dict[str, dict]]:
    """Fit the notebook's E-versus-Z/D/X/N one-feature regressions."""
    e_group = df[df["Fuel Type"] == "E"]
    non_e_group = df[df["Fuel Type"].isin(["Z", "D", "X", "N"])]
    if e_group.empty or non_e_group.empty:
        return {}
    return {
        feature: {
            "E": _fit_in_sample_regression(e_group[[feature]], e_group[TARGET]),
            "non_E": _fit_in_sample_regression(
                non_e_group[[feature]], non_e_group[TARGET]
            ),
        }
        for feature in FUEL_TYPE_FEATURES
    }
