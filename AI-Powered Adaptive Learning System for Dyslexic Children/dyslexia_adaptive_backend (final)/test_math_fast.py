# test_math_fast.py
import requests
import json

def test_math_fast():
    print("🚀 FAST MATH MODULE TEST")
    base_url = "http://localhost:5001"
    
    try:
        # Create user
        user_data = {"name": "Math Test", "age": 11}
        user_response = requests.post(f"{base_url}/api/users", json=user_data, timeout=5)
        user_id = user_response.json()['user']['id']
        print(f"✅ User ID: {user_id}")
        
        # Start math session WITHOUT camera data for faster response
        math_data = {"user_id": user_id}
        math_start = requests.post(f"{base_url}/api/math/start", json=math_data, timeout=10)
        print(f"✅ Math Start: {math_start.status_code}")
        
        if math_start.status_code == 200:
            session_data = math_start.json()
            print(f"✅ Session Started: {session_data.get('message', 'Success')}")
            
            # Get first question
            question_data = {"user_id": user_id}
            question_response = requests.post(f"{base_url}/api/math/question", json=question_data, timeout=10)
            
            if question_response.status_code == 200:
                question = question_response.json().get('question', {})
                print(f"📝 Question: {question.get('question', 'No question')}")
                print(f"🔢 Expected Answer: {question.get('answer', 'No answer')}")
                
                # Submit answer
                if question.get('answer'):
                    submit_data = {
                        "user_id": user_id,
                        "answer": question['answer'],
                        "response_time": 3
                    }
                    result = requests.post(f"{base_url}/api/math/submit", json=submit_data, timeout=10)
                    print(f"✅ Submit Result: {result.json().get('is_correct', 'Unknown')}")
                    
    except Exception as e:
        print(f"❌ Math test error: {e}")

if __name__ == "__main__":
    test_math_fast()