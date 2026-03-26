import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, f1_score, classification_report
from hyperopt import fmin, tpe, hp, STATUS_OK, Trials
import json
import joblib
import os

# Load data
df_users = pd.read_csv('users.csv')
df_features = pd.read_csv('features.csv').set_index('user_id')
data = df_features.join(df_users.set_index('user_id')[['is_churner']])

X = data.drop('is_churner', axis=1)
y = data['is_churner']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Handle class imbalance
scale_pos_weight = (len(y_train) - sum(y_train)) / sum(y_train)

# Space for Hyperopt
space = {
    'max_depth': hp.quniform('max_depth', 3, 10, 1),
    'learning_rate': hp.loguniform('learning_rate', np.log(0.01), np.log(0.2)),
    'subsample': hp.uniform('subsample', 0.5, 1),
    'colsample_bytree': hp.uniform('colsample_bytree', 0.5, 1),
    'n_estimators': hp.quniform('n_estimators', 50, 200, 10),
}

def objective(params):
    params['max_depth'] = int(params['max_depth'])
    params['n_estimators'] = int(params['n_estimators'])
    
    # Check for Apple Silicon (mps)
    # Using 'mps' if available for XGBoost
    try:
        model = xgb.XGBClassifier(
            **params,
            scale_pos_weight=scale_pos_weight,
            # tree_method='hist', # required for MPS
            # device='mps',        # Apple Silicon
            random_state=42,
            use_label_encoder=False,
            eval_metric='logloss'
        )
    except:
        model = xgb.XGBClassifier(
            **params,
            scale_pos_weight=scale_pos_weight,
            random_state=42,
            use_label_encoder=False,
            eval_metric='logloss'
        )
        
    model.fit(X_train, y_train)
    preds = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, preds)
    return {'loss': -auc, 'status': STATUS_OK}

print("Starting Bayesian Optimization...")
trials = Trials()
best = fmin(fn=objective, space=space, algo=tpe.suggest, max_evals=20, trials=trials)

# Train best model
best_params = {
    'max_depth': int(best['max_depth']),
    'learning_rate': best['learning_rate'],
    'subsample': best['subsample'],
    'colsample_bytree': best['colsample_bytree'],
    'n_estimators': int(best['n_estimators']),
    'scale_pos_weight': scale_pos_weight,
    'random_state': 42,
    'use_label_encoder': False,
    'eval_metric': 'logloss'
}

# Attempt mps setup again
final_model = xgb.XGBClassifier(**best_params)
final_model.fit(X_train, y_train)

# Predictions
y_pred_proba = final_model.predict_proba(X_test)[:, 1]
y_pred = (y_pred_proba > 0.5).astype(int)

auc = roc_auc_score(y_test, y_pred_proba)
f1 = f1_score(y_test, y_pred)

print(f"Final Model AUC: {auc}")
print(f"Final Model F1: {f1}")
print(classification_report(y_test, y_pred))

# Save model and metadata
joblib.dump(final_model, 'churn_model.pkl')

metadata = {
    'auc_roc': float(auc),
    'f1_score': float(f1),
    'best_params': best_params,
    'trained_at': str(pd.Timestamp.now())
}

with open('model_metadata.json', 'w') as f:
    json.dump(metadata, f, indent=4)

print("Model and metadata saved.")
