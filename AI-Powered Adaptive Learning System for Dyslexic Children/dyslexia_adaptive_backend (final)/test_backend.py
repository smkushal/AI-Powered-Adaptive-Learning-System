import requests
import json
import time

BASE_URL = "http://localhost:5001"

def test_all_modules():
    print("🚀 STARTING COMPREHENSIVE BACKEND TEST...")
    
    # 1. Health Check
    print("\n1. Testing Health Check...")
    response = requests.get(f"{BASE_URL}/api/health")
    print(f"   Health: {response.status_code} - {response.json()}")
    
    # 2. Create Test User
    print("\n2. Creating Test User...")
    user_data = {"name": "Test User", "age": 12}
    response = requests.post(f"{BASE_URL}/api/users", json=user_data)
    user_id = response.json()['user']['id']
    print(f"   User Created: ID {user_id}")
    
    # 3. Test Math Module
    print("\n3. Testing Math Module...")
    math_data = {"user_id": user_id}
    response = requests.post(f"{BASE_URL}/api/math/start", json=math_data)
    print(f"   Math Start: {response.status_code}")
    
    # Get first question
    response = requests.post(f"{BASE_URL}/api/math/question", json={"user_id": user_id})
    if response.status_code == 200:
        question = response.json()
        print(f"   First Question: {question.get('question', {}).get('question', 'No question')}")
        
        # Submit answer (simulate correct answer)
        if 'question' in question:
            correct_answer = question['question'].get('answer', '5')
            submit_data = {
                "user_id": user_id,
                "answer": correct_answer,
                "response_time": 10
            }
            response = requests.post(f"{BASE_URL}/api/math/submit", json=submit_data)
            print(f"   Submit Answer: {response.status_code}")
            print(f"   Result: {response.json().get('is_correct', 'Unknown')}")
    
    # 4. Test Spelling Module
    print("\n4. Testing Spelling Module...")
    spelling_data = {"user_id": user_id, "mode": "missing_letters"}
    response = requests.post(f"{BASE_URL}/api/spelling/start", json=spelling_data)
    print(f"   Spelling Start: {response.status_code}")
    
    # Get spelling question
    response = requests.post(f"{BASE_URL}/api/spelling/question", json={"user_id": user_id})
    if response.status_code == 200:
        question = response.json()
        print(f"   Spelling Question: {question.get('question', {}).get('question', 'No question')}")
    
    # 5. Test Reading Module
    print("\n5. Testing Reading Module...")
    reading_data = {"user_id": user_id, "mode": "words"}
    response = requests.post(f"{BASE_URL}/api/reading/start", json=reading_data)
    print(f"   Reading Start: {response.status_code}")
    
    # 6. Test Camera API
    print("\n6. Testing Camera API...")
    response = requests.get(f"{BASE_URL}/api/camera/test")
    print(f"   Camera Test: {response.status_code} - {response.json()}")
    
    # 7. Test Monitoring
    print("\n7. Testing Monitoring API...")
    monitoring_data = {"user_id": user_id, "module": "math"}
    response = requests.post(f"{BASE_URL}/api/monitoring/start", json=monitoring_data)
    print(f"   Monitoring Start: {response.status_code}")
    
    # Get monitoring status
    response = requests.get(f"{BASE_URL}/api/monitoring/status")
    print(f"   Monitoring Status: {response.status_code}")
    
    print(f"\n✅ ALL TESTS COMPLETED FOR USER {user_id}")

if __name__ == "__main__":
    test_all_modules()