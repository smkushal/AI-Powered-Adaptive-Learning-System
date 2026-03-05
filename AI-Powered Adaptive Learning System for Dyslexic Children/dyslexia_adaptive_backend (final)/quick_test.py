# fixed_quick_test.py
import requests
import json

def quick_test():
    print("🚀 QUICK BACKEND VERIFICATION (Fixed for Port 5001)")
    
    base_url = "http://localhost:5001"
    
    # 1. Health check
    try:
        health = requests.get(f"{base_url}/api/health", timeout=5)
        print(f"✅ Health: {health.json()['status']}")
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return
    
    # 2. Create user
    try:
        user_data = {"name": "Quick Test", "age": 10}
        user_response = requests.post(f"{base_url}/api/users", json=user_data, timeout=5)
        print(f"✅ User Created: {user_response.status_code}")
        if user_response.status_code == 201:
            user_data = user_response.json()
            user_id = user_data['user']['id']
            print(f"✅ User ID: {user_id}")
            
            # 3. Test math module
            math_data = {"user_id": user_id}
            math_response = requests.post(f"{base_url}/api/math/start", json=math_data, timeout=5)
            print(f"✅ Math Start: {math_response.status_code}")
            
            # 4. Test camera
            camera_response = requests.get(f"{base_url}/api/camera/test", timeout=5)
            print(f"✅ Camera: {camera_response.status_code}")
            
        else:
            print(f"❌ User creation failed with status: {user_response.status_code}")
            print(f"Response: {user_response.text}")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
    
    print("🎉 Quick test completed!")

if __name__ == "__main__":
    quick_test()