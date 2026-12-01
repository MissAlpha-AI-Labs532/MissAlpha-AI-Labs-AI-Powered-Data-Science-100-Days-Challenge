import pandas as pd
from .config import DEMO_FILE

FEATURES = [
    "rainfall_mm", "temperature_c", "humidity_pct", "wind_speed_kmh",
    "pressure_hpa", "soil_moisture_pct", "elevation_m"
]

def load_climate_data(path=DEMO_FILE):
    df = pd.read_csv(path, parse_dates=["date"])
    required = set(FEATURES + ["flood_risk", "extreme_weather"])
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df = df.drop_duplicates().sort_values("date").reset_index(drop=True)
    for col in FEATURES:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col] = df[col].fillna(df[col].median())
    return df

def risk_label(probability):
    if probability < 0.34:
        return "Low"
    if probability < 0.67:
        return "Medium"
    return "High"
