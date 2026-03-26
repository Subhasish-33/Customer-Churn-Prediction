import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_synthetic_data(num_users=1000, days=90):
    users = []
    logs = []
    
    start_date = datetime.now() - timedelta(days=days)
    
    genres = ['Action', 'Comedy', 'Drama', 'Sci-Fi', 'Horror', 'Documentary']
    
    for user_id in range(num_users):
        # Determine if user will churn (baseline probability)
        is_churner = random.random() < 0.2
        
        # User characteristics
        avg_session_length = random.uniform(10, 60) # minutes
        activity_freq = random.uniform(0.1, 2.0) # logins per day
        genre_preference = random.choice(genres)
        
        # Adjust behavior for churners (decaying activity)
        if is_churner:
            activity_freq *= random.uniform(0.2, 0.8)
            avg_session_length *= random.uniform(0.5, 0.9)
            
        users.append({
            'user_id': user_id,
            'is_churner': int(is_churner),
            'signup_date': start_date + timedelta(days=random.randint(0, 30))
        })
        
        # Generate activity logs
        current_date = users[-1]['signup_date']
        while current_date < datetime.now():
            if random.random() < (activity_freq / 24): # probability per hour roughly
                # Content consumption event
                session_duration = max(5, avg_session_length + random.gauss(0, 5))
                
                # Churners might stop being active towards the end
                if is_churner and (datetime.now() - current_date).days < 14:
                    if random.random() < 0.8: # high chance of inactivity
                        current_date += timedelta(hours=1)
                        continue

                logs.append({
                    'user_id': user_id,
                    'timestamp': current_date,
                    'event_type': 'content_view',
                    'duration': session_duration,
                    'genre': random.choices(genres, weights=[5 if g == genre_preference else 1 for g in genres])[0]
                })
            
            current_date += timedelta(hours=1)
            
    df_users = pd.DataFrame(users)
    df_logs = pd.DataFrame(logs)
    
    return df_users, df_logs

if __name__ == "__main__":
    print("Generating synthetic data...")
    users, logs = generate_synthetic_data()
    users.to_csv('users.csv', index=False)
    logs.to_csv('logs.csv', index=False)
    print(f"Generated {len(users)} users and {len(logs)} log entries.")
