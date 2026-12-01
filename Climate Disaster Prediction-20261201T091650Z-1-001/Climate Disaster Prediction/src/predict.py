import joblib
import pandas as pd
from .config import MODEL_DIR
from .data_utils import FEATURES, risk_label

def predict_flood(values):
    model = joblib.load(MODEL_DIR / "flood_rf_demo.joblib")
    row = pd.DataFrame([{k: values[k] for k in FEATURES}])
    probability = float(model.predict_proba(row)[0, 1])
    return {"probability": probability, "risk": risk_label(probability)}

def predict_extreme(values):
    model = joblib.load(MODEL_DIR / "extreme_rf_demo.joblib")
    row = pd.DataFrame([{k: values[k] for k in FEATURES}])
    probability = float(model.predict_proba(row)[0, 1])
    return {"probability": probability, "risk": risk_label(probability)}
