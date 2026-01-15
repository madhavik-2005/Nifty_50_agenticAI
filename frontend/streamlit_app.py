import streamlit as st
import requests
import pandas as pd

st.title("📊 NIFTY 50 Agentic AI Dashboard")

# -----------------------------
# Fetch backend state
# -----------------------------
try:
    data = requests.get("http://localhost:8000/state", timeout=5).json()
except Exception:
    st.error("❌ Backend not reachable. Start FastAPI first.")
    st.stop()

if not data:
    st.info("⏳ Waiting for first agent update...")
    st.stop()

market = data.get("market", {})
sentiment = data.get("sentiment", {})
decision = data.get("decision", {})
risk = data.get("risk", {})

# -----------------------------
# MARKET CLOSED HANDLING
# -----------------------------
if market.get("status") == "NO_MARKET_DATA":
    st.warning("🔴 Market Closed")
    st.info("Showing last available price with simulated predictions")

# -----------------------------
# PRICE vs PREDICTION CHART
# -----------------------------
price_series = market.get("price_series", [])
prediction_series = market.get("prediction_series", [])

if price_series and prediction_series:
    df = pd.DataFrame({
        "Actual (Last Close / Simulated)": price_series,
        "Predicted": prediction_series
    })

    st.subheader("📈 Price vs Prediction")
    st.line_chart(df)
else:
    st.info("Price data not available yet.")

# -----------------------------
# SENTIMENT TREND
# -----------------------------
sentiment_series = sentiment.get("sentiment_series", [])

if sentiment_series:
    st.subheader("🧠 Sentiment Trend")
    st.line_chart(sentiment_series)
else:
    st.info("No sentiment data yet.")

# -----------------------------
# DECISION & RISK
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="📌 Decision",
        value=decision.get("decision", "WAIT")
    )

with col2:
    st.metric(
        label="⚠️ Risk Level",
        value=risk.get("risk", "UNKNOWN")
    )

# -----------------------------
# AI REASONING
# -----------------------------
st.subheader("📝 AI Reasoning")
st.write(data.get("reasoning", "Reasoning not available yet."))
