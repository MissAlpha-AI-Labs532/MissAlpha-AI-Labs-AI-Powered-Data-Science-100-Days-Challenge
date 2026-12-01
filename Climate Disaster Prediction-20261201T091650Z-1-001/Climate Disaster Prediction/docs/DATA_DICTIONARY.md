# Data Dictionary — Demo CSV

**Important:** `data/demo_climate.csv` is synthetic data generated for software testing, not a real climate observation product.

| Column | Meaning | Unit / type |
|---|---|---|
| date | Observation date | ISO date |
| location | Illustrative Indian location label | Text |
| latitude / longitude | Illustrative coordinates | Decimal degrees |
| rainfall_mm | Daily rainfall | mm |
| temperature_c | Air temperature | °C |
| humidity_pct | Relative humidity | % |
| wind_speed_kmh | Wind speed | km/h |
| pressure_hpa | Surface pressure | hPa |
| soil_moisture_pct | Soil moisture proxy | % |
| elevation_m | Elevation | m |
| flood_risk | Synthetic binary target | 0/1 |
| extreme_weather | Synthetic binary target | 0/1 |

For real datasets, create a new data dictionary and preserve provider metadata, units, quality flags, CRS, spatial and temporal resolution, and event-label provenance.
