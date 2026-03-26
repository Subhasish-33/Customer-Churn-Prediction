import requests
import json
from datetime import datetime, timedelta

def test_prediction():
    url = "http://127.0.0.1:8000/predict"
    
    # 1. Test case: Active user (Low risk)
    active_user = {
        "user_id": 9991,
        "logs": [
            {"timestamp": (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%dT%H:%M:%S"), 
             "duration": 45.0, "genre": "Sci-Fi"} for i in range(10)
        ],
        "signup_date": (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    }
    
    # 2. Test case: Churning user (High risk)
    churning_user = {
        "user_id": 9992,
        "logs": [
            {"timestamp": (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%dT%H:%M:%S"), 
             "duration": 10.0, "genre": "Horror"} for i in range(20, 30)
        ],
        "signup_date": (datetime.now() - timedelta(days=120)).strftime("%Y-%m-%d")
    }
    
    print("Testing active user...")
    try:
        response = requests.post(url, json=active_user)
        print(f"Active User Response: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
        
        print("\nTesting churning user...")
        response = requests.post(url, json=churning_user)
        print(f"Churning User Response: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
    except Exception as e:
        print(f"Test failed: {e}")

if __name__ == "__main__":
    test_prediction()
