
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "AI_ML" / "gridguard_model.pkl"
SCALER_PATH = BASE_DIR / "AI_ML" / "scaler.pkl"
DATA_PATH = BASE_DIR / "data" / "grid_data.csv"

# Page settings
st.set_page_config(
    page_title="GridGuard AI",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ GridGuard AI")
st.subheader("Smart Electrical Grid Monitoring & Anomaly Detection")

st.caption("AI + ML + IoT + Data Science + Cybersecurity")

# Check required files
for file in [MODEL_PATH, SCALER_PATH, DATA_PATH]:
    if not file.exists():
        st.error(f"Required file not found: {file}")
        st.stop()

# Load model, scaler and data
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH), joblib.load(SCALER_PATH)

model, scaler = load_model()
data = pd.read_csv(DATA_PATH)

features = [
    "voltage",
    "current",
    "power",
    "temperature",
    "frequency"
]

missing = [col for col in features if col not in data.columns]

if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

# Prepare sensor data
X = data[features].apply(pd.to_numeric, errors="coerce")
valid_rows = X.notna().all(axis=1)

if not valid_rows.any():
    st.error("No valid sensor readings found.")
    st.stop()

# AI/ML prediction
predictions = model.predict(
    scaler.transform(X.loc[valid_rows])
)

data["status"] = "INVALID DATA"

data.loc[valid_rows, "status"] = [
    "NORMAL" if value == 1 else "ANOMALY / FAULT"
    for value in predictions
]

latest = data.loc[valid_rows].iloc[-1]

# Cybersecurity section
st.divider()
st.header("🔐 Cybersecurity Monitoring")

security_col1, security_col2 = st.columns(2)

security_col1.success("🟢 Security Module: Available")
security_col2.info("🔒 Password Authentication: SHA-256")

st.caption(
    "Authentication is handled separately by security_check.py."
)

# Sensor cards
st.divider()
st.header("📡 Live Grid Monitoring")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Voltage", f"{latest['voltage']:.2f} V")
col2.metric("Current", f"{latest['current']:.2f} A")
col3.metric("Power", f"{latest['power']:.2f} W")
col4.metric("Temperature", f"{latest['temperature']:.2f} °C")
col5.metric("Frequency", f"{latest['frequency']:.2f} Hz")

# Grid status
st.divider()
st.header("⚡ Grid Health Status")

if latest["status"] == "NORMAL":
    st.success("🟢 GRID STATUS: NORMAL")
else:
    st.error("🔴 GRID STATUS: ANOMALY / FAULT DETECTED")

# AI/ML summary
st.divider()
st.header("🤖 AI/ML Prediction Summary")

normal_count = (data["status"] == "NORMAL").sum()
anomaly_count = (data["status"] == "ANOMALY / FAULT").sum()
invalid_count = (data["status"] == "INVALID DATA").sum()

c1, c2, c3 = st.columns(3)

c1.metric("Normal Readings", int(normal_count))
c2.metric("Anomaly Readings", int(anomaly_count))
c3.metric("Invalid Readings", int(invalid_count))

# Data science charts
st.divider()
st.header("📊 Data Science - Sensor Analysis")

chart_data = data.loc[valid_rows, features].copy()

if "timestamp" in data.columns:
    chart_data.index = data.loc[valid_rows, "timestamp"].astype(str)
    chart_data.index.name = "Timestamp"

st.line_chart(chart_data)

# Recent readings
st.divider()
st.header("📋 Recent Sensor Readings")

st.dataframe(
    data[features + ["status"]].tail(10),
    use_container_width=True
)

st.caption("GridGuard AI | Intelligent Power Grid Monitoring System")
