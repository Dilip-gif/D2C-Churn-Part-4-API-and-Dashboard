# 🚀 Part 4: Model Deployment (FastAPI)

## 📖 Overview
This folder contains the final, production-ready deployment of the D2C Churn Prediction model. We transitioned the machine learning pipeline from a Jupyter Notebook environment into a robust, strictly-typed REST API using **FastAPI**. 

This API is designed to receive real-time JSON payloads from a website frontend, process the data through our saved Scikit-Learn `Pipeline`, and return a real-time churn probability score.

---


---

## 📁 Directory Structure
```text
Part_4_FastAPI/
├── app/
│   ├── main.py                 # The core FastAPI application and endpoints
│   └── model.pkl               # The deployed ML pipeline (Tuned XGBoost)
├── Part_5_Dashboard/           # ✨ BONUS: Interactive SaaS Frontend
│   ├── dashboard.py            # Streamlit application for Explainable AI
│   ├── requirements.txt        # Frontend-specific dependencies
│   └── README.md               # README!
├── tests/
│   └── test_api.py             # Automated pytest suite for the API endpoints
├── monitoring_plan.md          # Strategy for post-deployment drift and responsible use
├── requirements.txt            # Backend Python dependencies
└── README.md                   # The main Part 4 documentation
```
## 💾 Data Setup
To run this repository locally, you will need to map the original dataset:
1. Download the dataset from this [Google Drive Link](https://drive.google.com/drive/folders/1PmLapJI1VSDgvl_AxARNKwM1MCd3WFX0?usp=sharing).
2. Place the downloaded `.csv` files inside a folder named `data/` in the root directory of this project.

# ⚙️ Quick Setup Guide

Follow these steps to set up your local environment and install the required dependencies.

### 1. Create a Virtual Environment
Navigate to the project folder in your terminal and run:
```bash
python -m venv .venv
```
## 2. Activate the Environment
### Windows (Command Prompt / PowerShell):

DOS
```
.venv\Scripts\activate
```
### macOS / Linux:

Bash
```
source .venv/bin/activate
```
(You will know it worked if (.venv) appears at the start of your terminal line).

## 3. Install Dependencies
With the environment active, install the required packages:

Bash
```
pip install -r requirements.txt
```
## 4. Deactivate (When Finished)
To leave the virtual environment, simply run:

Bash
```
deactivate
```

# ⚡ Quick Start Guide

---
## 1. Install Dependencies

Ensure you have Python installed and your virtual environment activated. Install the required packages:

Bash
pip install -r requirements.txt

## 2. Run the Automated Tests

Before launching the server, verify the API endpoints and model integration are functioning properly by running the test suite:

Bash
```
python -m pytest tests/test_api.py -v
```
or  for not seeing warnings
```
python -m pytest tests/test_api.py -v --disable-warnings
```
## 3. Launch the Live Server

Start the Uvicorn server to host the API locally:

Bash
```
uvicorn app.main:app --reload
```
## 4. Test the Interactive API
## 📡 API Documentation & Usage

This API provides automatically generated interactive documentation. Once the server is running, navigate to `http://127.0.0.1:8000/docs` in your browser to access the Swagger UI, where you can test the endpoints directly.

### Endpoints Overview
* **`GET /`**: Welcome message and basic API routing info.
* **`GET /health`**: Health check to verify the server is active.
* **`POST /predict`**: Accepts a single customer JSON payload and returns a churn risk assessment.
* **`POST /batch_predict`**: Accepts an array of customer JSON payloads for bulk processing.

---

### Sample Usage: `/predict`

**1. Sample Request Payload (JSON)**
Send this payload via Swagger UI or Postman to the `/predict` endpoint:

```json
{
  "city_tier": "Tier 1",
  "age_group": "25-34",
  "acquisition_channel": "Organic",
  "loyalty_tier": "Gold",
  "preferred_category": "Skin Care",
  "skin_type": "Combination",
  "marketing_consent": "Yes",
  "recency_days": 15,
  "frequency_180d": 4,
  "monetary_180d": 1250.50,
  "return_rate_180d": 0.0,
  "avg_discount_pct_180d": 0.10,
  "avg_rating_180d": 4.5,
  "category_diversity_180d": 2,
  "ticket_count_90d": 0,
  "negative_ticket_rate_90d": 0.0,
  "avg_resolution_hours_90d": 0.0,
  "days_since_signup": 300,
  "sessions_30d": 10,
  "product_views_30d": 25,
  "cart_adds_30d": 5,
  "wishlist_adds_30d": 2,
  "abandoned_carts_30d": 1,
  "email_opens_30d": 4,
  "campaign_clicks_30d": 1,
  "last_visit_days_ago": 2
}
```
### Sample Usage: `/batch_predict`

**1. Sample Request Payload (JSON Array)**
To process multiple customers simultaneously, send a JSON array containing their feature payloads to the `/batch_predict` endpoint:

```json
[
  {
    "city_tier": "Tier 1",
    "age_group": "25-34",
    "acquisition_channel": "Organic",
    "loyalty_tier": "Gold",
    "preferred_category": "Skin Care",
    "skin_type": "Combination",
    "marketing_consent": "Yes",
    "recency_days": 15,
    "frequency_180d": 4,
    "monetary_180d": 1250.50,
    "return_rate_180d": 0.0,
    "avg_discount_pct_180d": 0.10,
    "avg_rating_180d": 4.5,
    "category_diversity_180d": 2,
    "ticket_count_90d": 0,
    "negative_ticket_rate_90d": 0.0,
    "avg_resolution_hours_90d": 0.0,
    "days_since_signup": 300,
    "sessions_30d": 10,
    "product_views_30d": 25,
    "cart_adds_30d": 5,
    "wishlist_adds_30d": 2,
    "abandoned_carts_30d": 1,
    "email_opens_30d": 4,
    "campaign_clicks_30d": 1,
    "last_visit_days_ago": 2
  },
  {
    "city_tier": "Tier 3",
    "age_group": "18-24",
    "acquisition_channel": "Instagram",
    "loyalty_tier": "Unknown",
    "preferred_category": "Makeup",
    "skin_type": "Oily",
    "marketing_consent": "No",
    "recency_days": 85,
    "frequency_180d": 1,
    "monetary_180d": 150.00,
    "return_rate_180d": 1.0,
    "avg_discount_pct_180d": 0.50,
    "avg_rating_180d": 1.0,
    "category_diversity_180d": 1,
    "ticket_count_90d": 3,
    "negative_ticket_rate_90d": 1.0,
    "avg_resolution_hours_90d": 48.5,
    "days_since_signup": 90,
    "sessions_30d": 0,
    "product_views_30d": 0,
    "cart_adds_30d": 0,
    "wishlist_adds_30d": 0,
    "abandoned_carts_30d": 0,
    "email_opens_30d": 0,
    "campaign_clicks_30d": 0,
    "last_visit_days_ago": 85
  }
]
```


## ✨ Bonus: Interactive UI Dashboard (Part 5)

Want to see this API in action? While this folder contains the core backend and machine learning engine, I have also built a fully decoupled **SaaS Dashboard (Part 5)** using Streamlit to serve as the frontend. 

The dashboard connects directly to this FastAPI server to provide:
* 📊 A 360-degree view of a customer's history.
* 🧠 Dynamic, Explainable AI (XAI) text summaries.
* 🎯 Interactive radar charts mapping customer friction and loyalty.

If you would like to test the visual interface, keep this FastAPI server running, head over to the `../Part_5_Dashboard` folder in the root directory, and check out its `README.md` for quick launch instructions!