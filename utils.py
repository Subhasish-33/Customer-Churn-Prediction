import pandas as pd
import numpy as np

def transform_telemetry_to_features(telemetry: dict):
    """
    Transforms raw user telemetry into model features.
    Telemetry structure:
    {
        "user_id": int,
        "logs": [
            {"timestamp": str, "duration": float, "genre": str},
            ...
        ],
        "signup_date": str
    }
    """
    logs = pd.DataFrame(telemetry['logs'])
    if logs.empty:
        return pd.DataFrame([[0, 0, 0, 0]], columns=['avg_session_length', 'time_since_last_login', 'consumption_trend', 'genre_diversity'])
    
    logs['timestamp'] = pd.to_datetime(logs['timestamp'])
    now = pd.Timestamp.now()
    
    # 1. Average Session Length
    avg_session = logs['duration'].mean()
    
    # 2. Time-Since-Last-Login
    time_since_last_login = (now - logs['timestamp'].max()).days
    
    # 3. Consumption Trend (Last 15 days vs Previous 15 days)
    last_15 = logs[logs['timestamp'] > (now - pd.Timedelta(days=15))]
    prev_15 = logs[(logs['timestamp'] <= (now - pd.Timedelta(days=15))) & 
                   (logs['timestamp'] > (now - pd.Timedelta(days=30)))]
    
    consumption_trend = len(last_15) / (len(prev_15) + 1e-9)
    
    # 4. Genre Diversity
    def calculate_entropy(series):
        counts = series.value_counts(normalize=True)
        return -np.sum(counts * np.log2(counts + 1e-9))
    
    genre_diversity = calculate_entropy(logs['genre'])
    
    features = pd.DataFrame([[avg_session, time_since_last_login, consumption_trend, genre_diversity]], 
                            columns=['avg_session_length', 'time_since_last_login', 'consumption_trend', 'genre_diversity'])
    
    return features
