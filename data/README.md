# Local dataset

This analysis uses a course-provided Canadian vehicle CO2-emission dataset
containing 7,385 records. Place an authorized copy at
`data/co2_emission.csv`.

The analysis loader in `src/co2_analysis/data.py` requires these 12 columns:

1. `Make`
2. `Model`
3. `Vehicle Class`
4. `Engine Size(L)`
5. `Cylinders`
6. `Transmission`
7. `Fuel Type`
8. `Fuel Consumption City (L/100 km)`
9. `Fuel Consumption Hwy (L/100 km)`
10. `Fuel Consumption Comb (L/100 km)`
11. `Fuel Consumption Comb (mpg)`
12. `CO2 Emissions(g/km)`

`data/co2_emission.csv` is not redistributed by this repository and remains
ignored by Git. Exact numerical reproduction requires an authorized copy of
the same dataset.
