import streamlit as st
import requests
import pandas as pd

st.title("🛒 Superstore Sales Prediction & Latency Monitor")

qty = st.number_input("Quantity", min_value=1, value=3)
discount = st.slider("Discount", 0.0, 0.8, 0.1)

if st.button("Predict Sales"):
    res = requests.post(
        "http://127.0.0.1:8000/predict",
        params={
            "quantity": qty,
            "discount": discount
        }
    ).json()

    st.success(f"Predicted Sales: ₹ {res['predicted_sales']}")
    st.info(f"Inference Latency: {res['latency_ms']} ms")

st.subheader("📈 Latency Trend")

lat = requests.get("http://127.0.0.1:8000/latency").json()
df = pd.DataFrame(lat, columns=["Model", "Latency (ms)", "Timestamp"])

st.line_chart(df["Latency (ms)"])
