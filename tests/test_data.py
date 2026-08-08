from co2_analysis.data import REQUIRED_COLUMNS


def test_required_columns_include_original_target_and_predictors():
    assert REQUIRED_COLUMNS == [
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
