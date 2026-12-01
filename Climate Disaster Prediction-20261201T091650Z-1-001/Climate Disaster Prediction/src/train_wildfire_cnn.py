from pathlib import Path
import json
try:
    import tensorflow as tf
    from tensorflow.keras import layers, models
except ImportError as exc:
    raise SystemExit("TensorFlow is required. Install it with: pip install tensorflow") from exc

ROOT = Path(__file__).resolve().parents[1]
TRAIN = ROOT / "data" / "wildfire_images" / "train"
VAL = ROOT / "data" / "wildfire_images" / "validation"
OUT = ROOT / "models" / "wildfire_cnn.keras"

def main():
    if not TRAIN.exists() or not VAL.exists():
        raise SystemExit(
            "Image folders not found. Create train/fire, train/no_fire, "
            "validation/fire, validation/no_fire and add labeled satellite tiles."
        )
    img_size, batch = (128, 128), 32
    train_ds = tf.keras.utils.image_dataset_from_directory(
        TRAIN, image_size=img_size, batch_size=batch, label_mode="binary"
    )
    val_ds = tf.keras.utils.image_dataset_from_directory(
        VAL, image_size=img_size, batch_size=batch, label_mode="binary"
    )
    model = models.Sequential([
        layers.Input(shape=(128, 128, 3)),
        layers.Rescaling(1./255),
        layers.Conv2D(32, 3, activation="relu"), layers.MaxPooling2D(),
        layers.Conv2D(64, 3, activation="relu"), layers.MaxPooling2D(),
        layers.Conv2D(128, 3, activation="relu"), layers.MaxPooling2D(),
        layers.GlobalAveragePooling2D(),
        layers.Dropout(0.3), layers.Dense(64, activation="relu"),
        layers.Dense(1, activation="sigmoid")
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy",
                  metrics=["accuracy", tf.keras.metrics.Precision(), tf.keras.metrics.Recall()])
    history = model.fit(train_ds, validation_data=val_ds, epochs=15)
    model.save(OUT)
    metrics = {k: [float(x) for x in v] for k, v in history.history.items()}
    (ROOT / "reports" / "wildfire_cnn_history.json").write_text(json.dumps(metrics, indent=2))
    print(f"Saved CNN: {OUT}")

if __name__ == "__main__":
    main()
