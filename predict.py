
import pandas as pd
import joblib
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "grid_data.csv"
MODEL_PATH = MODEL_DIR / "gridguard_model.pkl"
SCALER_PATH = MODEL_DIR / "scaler.pkl"

# Check required files
for file in [DATA_PATH, MODEL_PATH, SCALER_PATH]:
    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

# Load trained model and scaler
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

# Load IoT data
data = pd.read_csv(DATA_PATH)

# Select sensor features
features = [
    "voltage",
    "current",
    "power",
    "temperature",
    "frequency"
]

# Validate columns
missing = [col for col in features if col not in data.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

X = data[features].apply(pd.to_numeric, errors="coerce")
valid_rows = X.notna().all(axis=1)

if not valid_rows.any():
    raise ValueError("No valid sensor readings found.")

# Scale and predict
X_scaled = scaler.transform(X.loc[valid_rows])
predictions = model.predict(X_scaled)

# Add readable status
data["status"] = "INVALID DATA"
data.loc[valid_rows, "status"] = [
    "NORMAL" if value == 1 else "ANOMALY / FAULT"
    for value in predictions
]

# Display results
print("\n===== GRIDGUARD AI PREDICTION =====")

print(
    data[
        features + ["status"]
    ].tail(10).to_string(index=False)
)

print("\nPrediction Summary:")
print(data["status"].value_counts())

print("\nPrediction completed successfully!")
