import pytest
from fastapi.testclient import TestClient
from app.main import app

# Sample valid payload for testing
sample_payload = {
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

def test_health_check():
    """Test 1: Verify the API is awake and healthy."""
    # Using 'with' forces the startup event to run!
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

def test_predict_endpoint():
    """Test 2: Verify single prediction returns correct rubric keys."""
    with TestClient(app) as client:
        response = client.post("/predict", json=sample_payload)
        assert response.status_code == 200
        data = response.json()
        
        # Assert all required keys are in the response
        assert "churn_probability" in data
        assert "predicted_class" in data
        assert "risk_level" in data
        assert "risk_explanation" in data

def test_batch_predict_endpoint():
    """Test 3: Verify batch prediction handles multiple customers."""
    with TestClient(app) as client:
        # Send a list of two identical customers
        response = client.post("/batch_predict", json=[sample_payload, sample_payload])
        assert response.status_code == 200
        data = response.json()
        
        # Assert it returns a list of predictions
        assert "predictions" in data
        assert len(data["predictions"]) == 2
        assert "churn_probability" in data["predictions"][0]