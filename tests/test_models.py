from co2_analysis.models import FEATURES, RANDOM_STATE, TARGET, TEST_SIZE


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
