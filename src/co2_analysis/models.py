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
