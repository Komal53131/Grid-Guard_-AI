
import pandas as pd
import joblib
from pathlib import Path
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "grid_data.csv"
MODEL_DIR = Path(__file__).resolve().parent

# Check CSV
if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

# Load IoT data
data = pd.read_csv(DATA_PATH)

print("\nGridGuard AI - Dataset Loaded")
print(data.head())

# Select features
features = [
    "voltage",
    "current",
    "power",
    "temperature",
    "frequency"
]

# Check columns
missing = [col for col in features if col not in data.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

X = data[features].apply(pd.to_numeric, errors="coerce")
X = X.dropna()

if len(X) < 10:
    raise ValueError("At least 10 valid sensor records are required.")

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train Isolation Forest
print("\nTraining Isolation Forest model...")

model = IsolationForest(
    contamination=0.05,
    random_state=42,
    n_estimators=100
)

model.fit(X_scaled)

# Predict anomalies
predictions = model.predict(X_scaled)

print("\nPrediction Summary (-1 = Anomaly/Fault, 1 = Normal):")
print(pd.Series(predictions).value_counts())

# Save model and scaler
joblib.dump(model, MODEL_DIR / "gridguard_model.pkl")
joblib.dump(scaler, MODEL_DIR / "scaler.pkl")

print("\nModel and Scaler successfully saved!")
print("Training completed successfully!")
