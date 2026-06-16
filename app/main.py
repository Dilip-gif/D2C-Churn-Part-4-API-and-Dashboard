from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import pandas as pd
import joblib
import os

# Initialize the Web API
app = FastAPI(title="D2C Churn Prediction API", version="1.0")
@app.get("/")
def read_root():
    """Welcome endpoint for the API."""
    return {"message": "Welcome to the D2C Churn Prediction API. Go to /docs to view the interactive documentation."}
# Global variable to hold the AI model
pipeline = None

# Dynamically find the folder where main.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

@app.on_event("startup")
def load_model():
    """Loads the model into memory when the server starts."""
    global pipeline
    if os.path.exists(MODEL_PATH):
        pipeline = joblib.load(MODEL_PATH)
        print(f"✅ Model loaded successfully from {MODEL_PATH}")
    else:
        print(f"❌ Error: model.pkl not found at {MODEL_PATH}")

# Define the exact data structure the API expects
class CustomerData(BaseModel):
    city_tier: str
    age_group: str
    acquisition_channel: str
    loyalty_tier: str
    preferred_category: str
    skin_type: str
    marketing_consent: str
    recency_days: int
    frequency_180d: int
    monetary_180d: float
    return_rate_180d: float
    avg_discount_pct_180d: float
    avg_rating_180d: float
    category_diversity_180d: int
    ticket_count_90d: int
    negative_ticket_rate_90d: float
    avg_resolution_hours_90d: float
    days_since_signup: int
    sessions_30d: int
    product_views_30d: int
    cart_adds_30d: int
    wishlist_adds_30d: int
    abandoned_carts_30d: int
    email_opens_30d: int
    campaign_clicks_30d: int
    last_visit_days_ago: int

# --- ENDPOINT 1: Health Check (Required by Rubric) ---
@app.get("/health")
def health_check():
    """Simple health check to verify the API is running."""
    return {"status": "ok"}

# --- ENDPOINT 2: Single Prediction (Upgraded for Rubric) ---
@app.post("/predict")
def predict_churn(data: CustomerData):
    """Endpoint that takes single customer data and returns a structured churn prediction."""
    if pipeline is None:
        raise HTTPException(status_code=500, detail="Model is not loaded. Check server logs.")
    
    try:
        # Convert payload to DataFrame using modern Pydantic syntax
        df = pd.DataFrame([data.model_dump()])
        
        # Make prediction
        prediction = int(pipeline.predict(df)[0])
        probability = float(pipeline.predict_proba(df)[0][1])
        
        # Generate the rubric-required risk explanation
        risk_level = "high" if probability >= 0.50 else "low"
        
        if probability >= 0.50:
            if data.ticket_count_90d > 0:
                explanation = "Elevated churn risk driven by recent support tickets and friction."
            elif data.recency_days > 45:
                explanation = "Elevated churn risk driven by prolonged dormancy and lack of purchase."
            else:
                explanation = "Elevated churn risk based on recent web and transaction patterns."
        else:
            explanation = "Customer is currently safe and showing stable engagement patterns."
        
        # Return exact format requested by rubric
        return {
            "churn_probability": round(probability, 4),
            "predicted_class": prediction,
            "risk_level": risk_level,
            "risk_explanation": explanation
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# --- ENDPOINT 3: Batch Prediction (Required by Rubric) ---
@app.post("/batch_predict")
def batch_predict_churn(customers: List[CustomerData]):
    """Endpoint that takes a list of customers and returns predictions for all of them."""
    if pipeline is None:
        raise HTTPException(status_code=500, detail="Model is not loaded. Check server logs.")
    
    try:
        # Convert list of payloads to DataFrame
        df = pd.DataFrame([c.model_dump() for c in customers])
        
        # Make batch predictions
        predictions = pipeline.predict(df)
        probabilities = pipeline.predict_proba(df)[:, 1]
        
        results = []
        for i in range(len(customers)):
            prob = float(probabilities[i])
            pred = int(predictions[i])
            risk_level = "high" if prob >= 0.50 else "low"
            explanation = "High risk detected." if prob >= 0.50 else "Low risk detected."
            
            results.append({
                "churn_probability": round(prob, 4),
                "predicted_class": pred,
                "risk_level": risk_level,
                "risk_explanation": explanation
            })
            
        return {"predictions": results}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))