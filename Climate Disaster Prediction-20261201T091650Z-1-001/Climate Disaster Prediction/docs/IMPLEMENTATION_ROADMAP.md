# Implementation Roadmap

## Phase 1 — Reproducible foundation
- Set up Python environment and Git repository.
- Run demo EDA and baseline model training.
- Verify dashboard and unit tests.
- Explain feature meanings, model assumptions, and limitations.

## Phase 2 — Flood risk
- Select a defined study area and prediction horizon (e.g., district-level next-day risk).
- Acquire precipitation, soil moisture, elevation, land cover, river gauge and verified flood-event labels.
- Align data by time and spatial grid; handle missingness and quality flags.
- Train logistic regression, Random Forest, and gradient boosting baselines.
- Use chronological and geographic holdouts; report recall, precision, F1, PR-AUC and calibration.

## Phase 3 — Wildfire imagery
- Acquire Sentinel-2/Landsat image chips and fire/non-fire labels from trusted event inventories.
- Ensure tiles are balanced across seasons, land cover, and geography.
- Apply cloud masking, normalization, augmentation, and event-level splits.
- Train CNN; compare with transfer learning (e.g., MobileNet/EfficientNet).
- Evaluate precision/recall, PR-AUC, confusion matrix, and geographic generalization.

## Phase 4 — Extreme weather
- Define event types separately (heatwave, heavy rainfall, high wind, severe storm).
- Create lagged features and rolling statistics from station/reanalysis data.
- Train persistence and statistical baselines before LSTM.
- Use walk-forward validation; avoid random temporal leakage.

## Phase 5 — Geospatial and dashboard
- Add district boundaries, elevation, rivers, land cover and exposure layers.
- Display model probability, uncertainty, timestamp, source and data freshness.
- Separate observed events from predicted risks.
- Include a clear disclaimer and links to official agencies.

## Phase 6 — Final evaluation and submission
- Reproduce results from a clean environment.
- Document dataset provenance and model versions.
- Include error analysis and limitations.
- Prepare report, presentation, README, and demo video.
