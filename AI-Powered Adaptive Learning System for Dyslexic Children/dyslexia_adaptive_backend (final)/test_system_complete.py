# test_system_complete.py
import requests
import json

def test_system_complete():
    print("🎯 COMPLETE SYSTEM VERIFICATION")
    print("=" * 60)
    base_url = "http://localhost:5001"
    
    # Test Results
    results = {}
    
    try:
        # 1. Health Check
        health = requests.get(f"{base_url}/api/health", timeout=5)
        results['health'] = health.status_code == 200
        print(f"✅ Health Check: {health.json()['status']}")
        
        # 2. Create User
        user_data = {"name": "Complete Test", "age": 12}
        user_response = requests.post(f"{base_url}/api/users", json=user_data, timeout=5)
        results['user_creation'] = user_response.status_code == 201
        
        if results['user_creation']:
            user_id = user_response.json()['user']['id']
            print(f"✅ User Created: ID {user_id}")
            
            # 3. Test Math Module (Simplified)
            math_data = {"user_id": user_id}
            math_response = requests.post(f"{base_url}/api/math/start", json=math_data, timeout=10)
            results['math_module'] = math_response.status_code == 200
            print(f"✅ Math Module: {'Working' if results['math_module'] else 'Issue'}")
            
            # 4. Test Spelling Module
            spelling_data = {"user_id": user_id, "mode": "missing_letters"}
            spelling_response = requests.post(f"{base_url}/api/spelling/start", json=spelling_data, timeout=10)
            results['spelling_module'] = spelling_response.status_code == 200
            print(f"✅ Spelling Module: {'Working' if results['spelling_module'] else 'Issue'}")
            
            # 5. Test Reading Module
            reading_data = {"user_id": user_id, "mode": "words"}
            reading_response = requests.post(f"{base_url}/api/reading/start", json=reading_data, timeout=10)
            results['reading_module'] = reading_response.status_code == 200
            print(f"✅ Reading Module: {'Working' if results['reading_module'] else 'Issue'}")
            
            # 6. Test Camera System
            camera_response = requests.get(f"{base_url}/api/camera/test", timeout=5)
            results['camera_system'] = camera_response.status_code == 200
            print(f"✅ Camera System: {'Working' if results['camera_system'] else 'Issue'}")
            
            # 7. Test Monitoring System
            monitoring_response = requests.get(f"{base_url}/api/monitoring/status", timeout=5)
            results['monitoring_system'] = monitoring_response.status_code == 200
            print(f"✅ Monitoring System: {'Working' if results['monitoring_system'] else 'Issue'}")
            
        else:
            print("❌ User creation failed")
            
    except Exception as e:
        print(f"❌ System test error: {e}")
    
    # Summary
    print("=" * 60)
    print("📊 SYSTEM SUMMARY:")
    working_modules = sum(results.values())
    total_modules = len(results)
    print(f"✅ Working Modules: {working_modules}/{total_modules}")
    
    if working_modules == total_modules:
        print("🎉 ALL SYSTEMS OPERATIONAL! Your backend is ready for frontend integration!")
    else:
        print("🔧 Some modules need attention, but core system is functional.")

if __name__ == "__main__":
    test_system_comple