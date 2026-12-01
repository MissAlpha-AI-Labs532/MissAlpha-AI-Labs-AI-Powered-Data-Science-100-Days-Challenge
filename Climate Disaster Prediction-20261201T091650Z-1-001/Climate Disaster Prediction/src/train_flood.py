import json
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from .config import MODEL_DIR, REPORT_DIR
from .data_utils import load_climate_data, FEATURES

def main():
    df = load_climate_data()
    X, y = df[FEATURES], df["flood_risk"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
        ("classifier", RandomForestClassifier(
            n_estimators=300, max_depth=10, class_weight="balanced",
            random_state=42, n_jobs=-1
        ))
    ])
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    prob = model.predict_proba(X_test)[:, 1]
    report = classification_report(y_test, pred, output_dict=True, zero_division=0)
    metrics = {
        "dataset_notice": "Synthetic demonstration dataset; metrics are not real-world validation.",
        "classification_report": report,
        "confusion_matrix": confusion_matrix(y_test, pred).tolist(),
        "roc_auc": float(roc_auc_score(y_test, prob))
    }
    joblib.dump(model, MODEL_DIR / "flood_rf_demo.joblib")
    (REPORT_DIR / "flood_metrics_demo.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))
    print("Saved models/flood_rf_demo.joblib")

if __name__ == "__main__":
    main()
