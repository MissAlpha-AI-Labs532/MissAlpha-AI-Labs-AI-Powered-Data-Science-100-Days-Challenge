# Windows / VS Code Command Reference

```powershell
# Create environment
python -m venv .venv
.venv\Scripts\activate

# Install
python -m pip install --upgrade pip
pip install -r requirements.txt

# Train models
python -m src.train_flood
python -m src.train_extreme
python -m src.train_extreme_lstm  # optional; requires TensorFlow

# EDA
python -m src.eda

# Run dashboard
streamlit run app.py

# Tests
pytest -q

# Git
git init
git add .
git commit -m "Initial climate disaster prediction project"
```

If TensorFlow installation fails, use a compatible Python version and follow the official TensorFlow installation instructions for your OS. The flood/extreme baseline and dashboard can be run without training the CNN.
