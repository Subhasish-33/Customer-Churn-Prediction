from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import joblib
import pandas as pd
import numpy as np
import shap
import json
from utils import transform_telemetry_to_features

app = FastAPI(title="Customer Churn Prediction Service")

# Load model and metadata
model = joblib.load('churn_model.pkl')
with open('model_metadata.json', 'r') as f:
    metadata = json.load(f)

# Initialize SHAP explainer
# We'll use TreeExplainer for XGBoost
explainer = shap.TreeExplainer(model)

class LogEntry(BaseModel):
    timestamp: str
    duration: float
    genre: str

class TelemetryRequest(BaseModel):
    user_id: int
    logs: List[LogEntry]
    signup_date: str

class PredictionResponse(BaseModel):
    user_id: int
    churn_probability: float
    churn_risk: str # "High", "Medium", "Low"
    top_reasons: List[str]
    retention_action: str

@app.get("/")
def read_root():
    return {"status": "online", "model_metadata": metadata}

@app.post("/predict", response_model=PredictionResponse)
def predict_churn(request: TelemetryRequest):
    try:
        # 1. Transform telemetry to features
        telemetry_dict = request.model_dump()
        features_df = transform_telemetry_to_features(telemetry_dict)
        
        # 2. Predict churn probability
        prob = float(model.predict_proba(features_df)[:, 1][0])
        
        # 3. Get SHAP explanations
        shap_values = explainer.shap_values(features_df)
        
        # Features: ['avg_session_length', 'time_since_last_login', 'consumption_trend', 'genre_diversity']
        feature_names = features_df.columns.tolist()
        
        # Get top 3 reasons (positive SHAP values indicate increased churn risk)
        # Note: shap_values for binary classification might be a single array or list of arrays depending on shap version
        if isinstance(shap_values, list): # For older SHAP versions
            s_vals = shap_values[1][0] if len(shap_values) > 1 else shap_values[0][0]
        else:
            s_vals = shap_values[0]
            
        reason_indices = np.argsort(s_vals)[-3:][::-1]
        top_reasons = []
        
        reason_map = {
            'avg_session_length': "Low average session length",
            'time_since_last_login': "Long time since last login",
            'consumption_trend': "Declining content consumption trend",
            'genre_diversity': "Low variety in content consumed"
        }
        
        for idx in reason_indices:
            if s_vals[idx] > 0: # Only include if it contributes to churn
                top_reasons.append(reason_map.get(feature_names[idx], feature_names[idx]))
        
        # 4. Determine risk and action
        risk = "Low"
        action = "No action needed"
        
        if prob > 0.7:
            risk = "High"
            action = "Send Discount Coupon & Personalized Email"
        elif prob > 0.4:
            risk = "Medium"
            action = "Show Premium Content Recommendations"
            
        return PredictionResponse(
            user_id=request.user_id,
            churn_probability=prob,
            churn_risk=risk,
            top_reasons=top_reasons,
            retention_action=action
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
