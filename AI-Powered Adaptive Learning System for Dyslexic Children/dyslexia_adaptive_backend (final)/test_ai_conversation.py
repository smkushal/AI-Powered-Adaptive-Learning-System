# test_ai_conversation_fast.py
import requests
import time

def quick_test():
    print("🚀 QUICK AI CONVERSATION TEST")
    
    base_url = "http://localhost:5001"
    
    # 1. Quick health check
    try:
        health = requests.get(f"{base_url}/api/health", timeout=2)
        print(f"✅ Server: {health.json()['status']}")
    except:
        print("❌ Server not responding. Run 'python run.py' first!")
        return
    
    # 2. Quick user creation
    try:
        user_data = {"name": "Quick Test", "age": 10}
        user = requests.post(f"{base_url}/api/users", json=user_data, timeout=2)
        user_id = user.json()['user']['id']
        print(f"✅ User ID: {user_id}")
    except Exception as e:
        print(f"❌ User creation failed: {e}")
        return
    
    # 3. Quick math test
    try:
        math_data = {"user_id": user_id}
        math = requests.post(f"{base_url}/api/math/start", json=math_data, timeout=2)
        print("✅ Math session started")
        
        # Get question
        question = requests.post(f"{base_url}/api/math/question", json=math_data, timeout=2)
        if 'question' in question.json():
            q = question.json()['question']
            print(f"📝 Question: {q['question']}")
            print(f"🔢 Answer: {q['answer']}")
            
            # Submit answer
            submit_data = {
                "user_id": user_id,
                "answer": q['answer'],
                "response_time": 5
            }
            result = requests.post(f"{base_url}/api/math/submit", json=submit_data, timeout=2)
            print(f"✅ Result: {result.json().get('is_correct', 'Unknown')}")
            print(f"🎯 Points: {result.json().get('points_earned', 0)}")
            
    except Exception as e:
        print(f"❌ Math test failed: {e}")
    
    print("🎉 QUICK TEST COMPLETED!")

if __name__ == "__main__":
    quick_test()
