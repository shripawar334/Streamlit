import streamlit as st
import pandas as pd
import numpy as np
import joblib

# ✅ Page setup
st.set_page_config(page_title="🌧️ Rainfall Predictor", page_icon="☔", layout="centered")

st.title("🌧️ Rainfall Prediction App")
st.markdown("### Predict rainfall based on weather parameters ☁️")

# --- Load trained model and scaler ---
try:
    model = joblib.load("linear_regression_log_target_model.joblib")
    scaler = joblib.load("scaler.joblib")
    st.success("✅ Model and Scaler Loaded Successfully")
except:
    st.error("⚠️ Model files not found! Make sure they are in the same folder.")

# --- User input section ---
st.subheader("🧾 Enter Weather Details:")

col1, col2, col3 = st.columns(3)
with col1:
    temp = st.number_input("🌡️ Average Temperature (°F)", 0.0, 130.0, 70.0)
with col2:
    humidity = st.number_input("💧 Average Humidity (%)", 0.0, 100.0, 60.0)
with col3:
    wind = st.number_input("🌬️ Average Wind Speed (MPH)", 0.0, 60.0, 10.0)

# --- Prepare data for prediction ---
if st.button("🔮 Predict Rainfall"):
    X = pd.DataFrame([[temp, humidity, wind]], columns=['TempAvgF', 'HumidityAvgPercent', 'WindAvgMPH'])
    X_scaled = scaler.transform(X)

    y_pred = model.predict(X_scaled)
    predicted_rain = np.expm1(y_pred[0])  # reverse log transform

    st.success(f"💦 Predicted Rainfall: **{predicted_rain:.2f} inches**")

    # --- Result interpretation ---
    if predicted_rain < 0.1:
        st.info("☀️ Likely a clear or dry day.")
    elif predicted_rain < 0.5:
        st.warning("🌦️ Light rainfall expected.")
    else:
        st.error("🌧️ Heavy rainfall possible — carry an umbrella!")
