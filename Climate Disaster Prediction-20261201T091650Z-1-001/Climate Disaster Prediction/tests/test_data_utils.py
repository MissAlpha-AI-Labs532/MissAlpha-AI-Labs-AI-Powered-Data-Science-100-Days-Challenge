from src.data_utils import load_climate_data, risk_label

def test_demo_data_loads():
    df = load_climate_data()
    assert len(df) > 0
    assert "rainfall_mm" in df.columns

def test_risk_thresholds():
    assert risk_label(0.1) == "Low"
    assert risk_label(0.5) == "Medium"
    assert risk_label(0.9) == "High"
