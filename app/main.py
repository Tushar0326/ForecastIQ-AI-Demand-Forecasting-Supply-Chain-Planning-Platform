from fastapi import FastAPI
from app.schema import ForecastInput
import pandas as pd
import joblib, json, os, numpy as np

app = FastAPI(title="ForecastIQ API")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "demand_forecast_model.pkl")
FEATURES_PATH = os.path.join(BASE_DIR, "models", "features.json")
STATS_PATH = os.path.join(BASE_DIR, "models", "demand_stats.csv")

model = joblib.load(MODEL_PATH)
FEATURES = json.load(open(FEATURES_PATH))
demand_stats = pd.read_csv(STATS_PATH)
df["date"] = pd.to_datetime(df["date"])

LEAD_TIME_DAYS = 7
SERVICE_LEVEL_Z = 1.65

@app.get("/")
def health():
    return {"status": "ForecastIQ API running"}

@app.post("/forecast")
def forecast(payload: ForecastInput):
    sub = df[(df["store"] == payload.store) & (df["item"] == payload.item)].sort_values("date")
    if sub.empty:
        return {"error": "Store/Item not found"}

    latest = sub.tail(1)
    X = latest[FEATURES]
    daily_forecast = float(model.predict(X)[0])

    avg = sub["sales"].mean()
    std = sub["sales"].std()
    safety_stock = SERVICE_LEVEL_Z * std * np.sqrt(LEAD_TIME_DAYS)
    reorder_point = avg * LEAD_TIME_DAYS + safety_stock

    return {
        "daily_forecast": round(daily_forecast, 2),
        "horizon_days": payload.horizon_days,
        "expected_demand": round(daily_forecast * payload.horizon_days, 2),
        "reorder_point": round(reorder_point, 2),
        "safety_stock": round(safety_stock, 2)
    }

@app.post("/forecast")
def forecast(payload: ForecastInput):

    row = demand_stats[
        (demand_stats["store"] == payload.store) &
        (demand_stats["item"] == payload.item)
    ]

    if row.empty:
        return {"error": "Store/Item not found"}

    avg = float(row["mean"].values[0])
    std = float(row["std"].values[0])

    # use latest known feature row logic (as before)
    # prediction logic unchanged

    return {
        "daily_forecast": round(daily_forecast, 2),
        "expected_demand": round(daily_forecast * payload.horizon_days, 2),
        "reorder_point": round(avg * 7 + 1.65 * std * np.sqrt(7), 2),
        "safety_stock": round(1.65 * std * np.sqrt(7), 2)
    }
