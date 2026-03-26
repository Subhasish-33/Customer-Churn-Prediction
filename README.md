# ChurnGuard AI: Customer Retention Intelligence Dashboard

**ChurnGuard AI** is a professional, high-fidelity MLOps platform designed to predict customer churn and provide actionable retention strategies. It combines a high-performance **XGBoost** predictive model with **SHAP** (SHapley Additive exPlanations) for deep behavioral insights.

![Dashboard Preview](https://raw.githubusercontent.com/google/antigravity/main/assets/churnguard-hero.png)

## 🚀 Key Features

- **Predictive Intelligence**: Bayesian-optimized XGBoost model with class-imbalance handling.
- **Explainable AI (XAI)**: Integrated SHAP engine provides the "Top 3 Reasons" for every churn prediction.
- **Premium Dashboard**: A minimalist, high-contrast React dashboard with glassmorphism and animated visualizations.
- **Actionable Strategies**: Automatically maps risk levels to retention workflows (e.g., "Send 20% Discount Coupon").
- **Feature Store Integration**: Automated pipeline transforming raw user logs into behavioral metrics like `Trend` and `Genre Diversity`.

## 🛠️ Technology Stack

- **Backend**: FastAPI, XGBoost, SHAP, Scikit-learn, Hyperopt, Joblib.
- **Frontend**: React (Vite), Lucide Icons, Vanilla CSS (Glassmorphism).
- **Automation**: Custom shell scripts for full-stack startup.

## 📦 Getting Started

### 1. Prerequisites
- Python 3.9+
- Node.js 16+
- Git

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/Subhasish-33/Customer-Churn-Prediction.git
cd Customer-Churn-Prediction

# Install Python dependencies
pip install -r requirements.txt

# Install Frontend dependencies
cd frontend && npm install && cd ..
```

### 3. Usage
You can launch the entire stack with a single command:
```bash
./start.sh
```
- **Dashboard**: [http://localhost:5173](http://localhost:5173)
- **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

## 📊 ML Pipeline Details
The model is trained on synthetic user behavior logs including:
- `Time-Since-Last-Login`: Days since the user last accessed the platform.
- `Content-Consumption-Trend`: Growth or decline in user activity over the last 30 days.
- `Genre-Diversity-Score`: Measure of how varied the user's content consumption is.

---
Built with ❤️ by Subhasish
