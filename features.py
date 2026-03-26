import pandas as pd
import numpy as np
from datetime import datetime

class FeatureStore:
    def __init__(self, logs_df):
        self.logs = logs_df
        self.reference_date = datetime.now()

    def get_features(self):
        """Transforms raw logs into user-level features."""
        
        # 1. Average Session Length
        avg_session = self.logs.groupby('user_id')['duration'].mean().rename('avg_session_length')
        
        # 2. Time-Since-Last-Login (Days)
        last_login = self.logs.groupby('user_id')['timestamp'].max()
        time_since_last_login = (self.reference_date - last_login).dt.days.rename('time_since_last_login')
        
        # 3. Content-Consumption-Trend (Last 30 days vs Previous 30 days)
        # We'll simplify this as the ratio of consumption in the last 15 days vs previous 15 days
        now = self.reference_date
        last_15 = self.logs[self.logs['timestamp'] > (now - pd.Timedelta(days=15))]
        prev_15 = self.logs[(self.logs['timestamp'] <= (now - pd.Timedelta(days=15))) & 
                           (self.logs['timestamp'] > (now - pd.Timedelta(days=30)))]
        
        count_last_15 = last_15.groupby('user_id').size()
        count_prev_15 = prev_15.groupby('user_id').size()
        
        consumption_trend = (count_last_15 / (count_prev_15 + 1e-9)).rename('consumption_trend')
        
        # 4. Genre Diversity Score (Entropy)
        def calculate_entropy(series):
            if len(series) == 0: return 0
            counts = series.value_counts(normalize=True)
            return -np.sum(counts * np.log2(counts + 1e-9))
        
        genre_diversity = self.logs.groupby('user_id')['genre'].apply(calculate_entropy).rename('genre_diversity')
        
        # Combine all features
        features = pd.concat([avg_session, time_since_last_login, consumption_trend, genre_diversity], axis=1)
        
        # Fill NaN for users who might not have recent activity
        features['consumption_trend'] = features['consumption_trend'].fillna(0)
        features = features.fillna(0)
        
        return features

if __name__ == "__main__":
    # Test the feature store
    logs = pd.read_csv('logs.csv', parse_dates=['timestamp'])
    fs = FeatureStore(logs)
    features = fs.get_features()
    print("Features head:")
    print(features.head())
    features.to_csv('features.csv')
