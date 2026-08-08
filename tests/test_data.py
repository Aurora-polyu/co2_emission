from co2_analysis.data import REQUIRED_COLUMNS


def test_required_columns_include_original_target_and_predictors():
    assert "CO2 Emissions(g/km)" in REQUIRED_COLUMNS
    assert len(REQUIRED_COLUMNS) == 12
