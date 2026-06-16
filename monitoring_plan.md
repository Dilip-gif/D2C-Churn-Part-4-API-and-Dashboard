# ML Model Monitoring, Maintenance & Responsible Use Plan

Deploying the `model.pkl` artifact via FastAPI is only the first phase. To ensure our D2C Churn Predictor remains accurate and ethical post-deployment, we have established the following monitoring protocols.

## 1. Post-Deployment Monitoring Metrics

### A. Data Drift (Feature Drift)
We will actively monitor the incoming payload data for shifting distributions. Alerts will trigger if:
* **Missing Values:** The rate of `Unknown` categories in our features spikes above 5% of total traffic.
* **Schema Changes:** If website backend changes alter known variables (e.g., changing `Instagram` to `IG_Ad`), triggering an automated Slack alert to the Data Science team.

### B. Prediction Distribution
We must ensure the model doesn't suddenly flag everyone—or no one—as churning. We will set up an automated alert if the rolling 7-day average of "High Risk" (Class 1) predictions drops below 10% or spikes above 30%. Drastic changes in output distribution usually indicate a failing model.

### C. Business Outcomes (Target Drift)
The ultimate metric of success is retained revenue. We will track the conversion rate of the retention campaigns triggered by this model. 
* **Goal:** Prove that customers flagged as "High Risk" who receive intervention have a 15% higher 90-day retention rate than a baseline control group.

### D. API Health & Errors
All POST requests to the `/predict` endpoint will be logged asynchronously. We will monitor:
* **422 Validation Errors:** High rates indicate the CRM is sending invalid data structures that fail our Pydantic validation.
* **500 Server Errors & Latency:** The API must return predictions in under 200ms to avoid slowing down the CRM interface.

---

## 2. Retraining Triggers

The model will undergo a forced retraining cycle every **90 days** to capture changing seasonal buying behaviours. However, emergency retraining will be triggered early if:
1. **Performance Drop:** The model's Recall drops below 70% (currently ~79.5%) on a recent cohort of known outcomes.
2. **Severe Data Drift:** A massive influx of a new `acquisition_channel` (e.g., TikTok) that the model has never seen before alters the traffic baseline.

---

## 3. Responsible Use Guidelines

This AI model is a powerful tool for prioritizing retention efforts, but it must be used ethically and responsibly by the CRM and marketing teams.

* **✅ DO use the API to:** Prioritize the customer support queue, trigger proactive phone calls for high-value clients, and optimize the distribution of marketing discount codes.
* **❌ DO NOT use the API to:** Punish customers. A high churn risk score should *never* be used to degrade a customer's support experience, deny them refunds, or automatically downgrade their loyalty tier. 
* **⚠️ Human-in-the-Loop:** The model's `risk_explanation` is a mathematical deduction, not an absolute truth. Customer Success agents should always review the customer's actual ticket transcript before initiating a sensitive retention conversation.