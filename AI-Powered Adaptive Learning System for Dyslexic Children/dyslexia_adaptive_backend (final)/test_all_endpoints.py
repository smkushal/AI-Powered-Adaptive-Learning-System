# test_all_endpoints_fixed.py
import requests
import json

def test_all_endpoints_fixed():
    base_url = "http://localhost:5001"
    
    print("🔍 TESTING ALL API ENDPOINTS (WITH PROPER DATA):")
    print("=" * 50)
    
    # First create a test user
    try:
        user_data = {"name": "Endpoint Test", "age": 12}
        user_response = requests.post(f"{base_url}/api/users", json=user_data, timeout=10)
        
        if user_response.status_code == 201:
            user_id = user_response.json()['user']['id']
            print(f"✅ Created test user: ID {user_id}")
        else:
            print("❌ Failed to create test user")
            return
    except Exception as e:
        print(f"❌ User creation failed: {e}")
        return
    
    # Test endpoints with proper data
    endpoints = [
        ("GET", "/api/health", {}),
        ("GET", "/api/camera/test", {}),
        ("POST", "/api/math/start", {"user_id": user_id}),
        ("POST", "/api/spelling/start", {"user_id": user_id, "mode": "missing_letters"}),
        ("POST", "/api/reading/start", {"user_id": user_id, "mode": "words"}),
        ("GET", "/api/monitoring/status", {})
    ]
    
    for method, endpoint, data in endpoints:
        try:
            if method == "POST":
                response = requests.post(f"{base_url}{endpoint}", json=data, timeout=15)
            else:
                response = requests.get(f"{base_url}{endpoint}", timeout=10)
            
            status = "✅" if response.status_code in [200, 201] else "❌"
            print(f"{status} {endpoint}: {response.status_code}")
            
            if response.status_code != 200 and response.status_code != 201:
                print(f"   Response: {response.text}")
                
        except Exception as e:
            print(f"❌ {endpoint}: ERROR - {e}")
    
    print("=" * 50)

if __name__ == "__main__":
    test_all_endpoints_fixed()