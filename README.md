📦 ForecastIQ
AI Demand Forecasting & Supply Chain Planning Platform

ForecastIQ is an end-to-end AI-powered demand forecasting system that helps businesses accurately predict product demand and translate forecasts into inventory and supply-chain decisions.

The platform combines time-series forecasting, machine learning, and inventory optimization to support smarter planning for retail and supply-chain operations.

🚀 Key Capabilities
📈 Demand Forecasting

Time-series forecasting using:

Naive baseline

Prophet (statistical)

Random Forest

XGBoost (production model)

Supports daily and multi-day forecasting horizons

Captures trend, seasonality, and demand volatility

🧠 Feature Engineering

Lag-based temporal features

Rolling mean & rolling standard deviation

Calendar-based features (day, week, month, weekend)

Demand momentum indicators

📦 Inventory Optimization

Safety stock calculation (service-level based)

Reorder point (ROP) computation

Forecast-driven order quantity recommendation

Cost-aware planning (holding vs stockout risk)

🌐 Productization

FastAPI-based real-time prediction API

Streamlit dashboard for planners

Dockerized for reproducible deployment

Cloud-ready architecture

🧠 Business Problem

Poor demand forecasting leads to:

Overstocking → higher holding costs

Stockouts → lost revenue and customer dissatisfaction

Inefficient supply-chain planning

ForecastIQ addresses this by converting raw sales data into actionable inventory decisions, enabling companies to plan inventory, staffing, and procurement more accurately.

🏗 System Architecture
Historical Sales Data
        ↓
Time Series Feature Engineering
        ↓
Forecasting Models (Baseline / Prophet / ML)
        ↓
Demand Prediction
        ↓
Inventory Optimization (ROP & Safety Stock)
        ↓
FastAPI Service
        ↓
Streamlit Planning Dashboard

🛠 Tech Stack
Data & Machine Learning

Python

Pandas, NumPy

Scikit-learn

XGBoost

Prophet

Backend

FastAPI

Pydantic

Joblib

Frontend

Streamlit

Requests

Deployment

Docker

Render (Cloud Hosting)

📁 Project Structure
ForecastIQ/
│
├── app/                    # FastAPI backend
├── dashboard/              # Streamlit dashboard
├── data/
│   ├── raw/                # Original datasets
│   └── processed/          # (Ignored – regenerable)
├── models/                 # Trained models & feature list
├── notebooks/              # EDA, modeling, optimization
├── outputs/                # Inventory recommendations
├── Dockerfile
├── requirements.txt
└── README.md


⚠️ Processed datasets are excluded from version control and can be regenerated using the notebooks.

⚙️ Setup & Installation
Clone Repository
git clone https://github.com/YOUR_USERNAME/ForecastIQ-AI-Demand-Forecasting-Supply-Chain-Planning-Platform.git
cd ForecastIQ

Install Dependencies
pip install -r requirements.txt

▶️ Run FastAPI Backend
uvicorn app.main:app --reload


Open Swagger UI:

http://127.0.0.1:8000/docs

📊 Run Streamlit Dashboard
streamlit run dashboard/app.py


Dashboard opens at:

http://localhost:8501

🐳 Docker Deployment
Build Image
docker build -t forecastiq-api .

Run Container
docker run -p 10000:10000 forecastiq-api


Open:

http://localhost:10000/docs

📊 Example API Request
Endpoint
POST /forecast

Input
{
  "store": 1,
  "item": 3,
  "horizon_days": 30
}

Output
{
  "daily_forecast": 42.7,
  "expected_demand": 1281.0,
  "reorder_point": 310.5,
  "safety_stock": 95.3
}

📈 Evaluation Metrics

MAE (Mean Absolute Error)

RMSE (Root Mean Squared Error)

MAPE (Business-friendly metric)

Production model is selected based on lowest error and stability.

🎯 Business Impact

ForecastIQ enables organizations to:

Reduce stockouts and excess inventory

Improve procurement and supply planning

Optimize holding and shortage costs

Make data-driven inventory decisions

🔮 Future Enhancements

Automated model retraining (MLOps)

Multi-location warehouse planning

Promotion & holiday demand effects

Real-time streaming demand updates

CI/CD deployment pipeline