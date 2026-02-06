import streamlit as st
import requests

st.set_page_config(page_title="ForecastIQ", layout="centered")
st.title("📦 ForecastIQ — Demand & Inventory Planner")

store = st.number_input("Store ID", min_value=1, step=1)
item = st.number_input("Item ID", min_value=1, step=1)
horizon = st.slider("Forecast Horizon (days)", 7, 90, 30)

if st.button("Run Forecast"):
    payload = {"store": store, "item": item, "horizon_days": horizon}
    res = requests.post("http://127.0.0.1:8000/forecast", json=payload).json()

    if "error" in res:
        st.error(res["error"])
    else:
        st.metric("Daily Demand Forecast", res["daily_forecast"])
        st.metric("Expected Demand", res["expected_demand"])
        st.metric("Reorder Point", res["reorder_point"])
        st.metric("Safety Stock", res["safety_stock"])
