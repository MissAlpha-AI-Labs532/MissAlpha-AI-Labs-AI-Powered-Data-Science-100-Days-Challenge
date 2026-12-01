"""Optional LSTM sequence baseline. Demo data only; not a validated forecast."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

try:
    import tensorflow as tf
    from tensorflow.keras import layers, models
except ImportError as exc:
    raise SystemExit("TensorFlow is required. Install it with: pip install tensorflow") from exc

from .config import MODEL_DIR, REPORT_DIR
from .data_utils import load_climate_data, FEATURES

WINDOW = 7

def make_sequences(df):
    X_all, y_all, dates_all = [], [], []
    for _, group in df.sort_values("date").groupby("location"):
        values = group[FEATURES].to_numpy(dtype="float32")
        labels = group["extreme_weather"].to_numpy(dtype="int32")
        dates = group["date"].to_numpy()
        for end in range(WINDOW, len(group)):
            X_all.append(values[end-WINDOW:end])
            y_all.append(labels[end])
            dates_all.append(dates[end])
    return np.asarray(X_all), np.asarray(y_all), pd.to_datetime(dates_all)

def main():
    df = load_climate_data()
    X, y, dates = make_sequences(df)
    if len(X) < 30 or len(np.unique(y)) < 2:
        raise SystemExit("Not enough sequence samples/classes to train the LSTM.")
    # Chronological holdout: all windows whose target date is in the latest 25% of dates.
    cutoff = dates.quantile(0.75)
    train_mask, test_mask = dates < cutoff, dates >= cutoff
    scaler = StandardScaler()
    x_train_2d = X[train_mask].reshape(-1, len(FEATURES))
    scaler.fit(x_train_2d)
    X_scaled = scaler.transform(X.reshape(-1, len(FEATURES))).reshape(X.shape)
    X_train, X_test = X_scaled[train_mask], X_scaled[test_mask]
    y_train, y_test = y[train_mask], y[test_mask]
    model = models.Sequential([
        layers.Input(shape=(WINDOW, len(FEATURES))),
        layers.LSTM(48, return_sequences=False),
        layers.Dropout(0.25),
        layers.Dense(24, activation="relu"),
        layers.Dense(1, activation="sigmoid")
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    model.fit(X_train, y_train, validation_split=0.2, epochs=12, batch_size=32,
              callbacks=[tf.keras.callbacks.EarlyStopping(patience=3, restore_best_weights=True)],
              verbose=1)
    probs = model.predict(X_test, verbose=0).ravel()
    preds = (probs >= 0.5).astype(int)
    metrics = {
        "dataset_notice": "Synthetic demonstration dataset; not real-world forecast validation.",
        "window_observations": WINDOW,
        "chronological_test_cutoff": str(cutoff),
        "classification_report": classification_report(y_test, preds, output_dict=True, zero_division=0),
        "confusion_matrix": confusion_matrix(y_test, preds).tolist(),
        "roc_auc": float(roc_auc_score(y_test, probs)) if len(np.unique(y_test)) > 1 else None
    }
    model.save(MODEL_DIR / "extreme_weather_lstm_demo.keras")
    (REPORT_DIR / "extreme_lstm_metrics_demo.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
