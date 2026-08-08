"""Original descriptive calculations from the coursework notebook."""

import pandas as pd

from co2_analysis.models import FEATURES, TARGET


def descriptive_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate the notebook's unmodified ``df.describe()`` output."""
    return df.describe()


def numeric_frame(df: pd.DataFrame) -> pd.DataFrame:
    """Select the original six predictors and CO2-emission target."""
    return df.loc[0:7384, FEATURES + [TARGET]]


def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate the notebook's Pearson correlation matrix."""
    return numeric_frame(df).corr()
