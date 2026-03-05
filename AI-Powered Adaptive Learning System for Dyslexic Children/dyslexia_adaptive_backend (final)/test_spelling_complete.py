# test_spelling_simple.py
import requests
import json

def test_spelling_simple():
    base_url = "http://localhost:5001"
    
    print("🧪 SIMPLE SPELLING TEST")
    print("=" * 40)
    
    # Create user
    user_data = {"name": "Simple Spelling Test", "age": 10}
    user_response = requests.post(f"{base_url}/api/users", json=user_data)
    user_id = user_response.json()['user']['id']
    print(f"✅ User ID: {user_id}")
    
    # Test Missing Letters mode
    session_data = {"user_id": user_id, "mode": "missing_letters"}
    session = requests.post(f"{base_url}/api/spelling/start", json=session_data)
    print("✅ Session started")
    
    # Get question
    question_data = {"user_id": user_id}
    question = requests.post(f"{base_url}/api/spelling/question", json=question_data)
    
    if 'error' in question.json():
        print(f"❌ Error getting question: {question.json()['error']}")
        return
    
    question_info = question.json().get('question', {})
    print(f"📝 Question: {question_info.get('display_text')}")
    print(f"🎯 Expected: '{question_info.get('expected_answer')}'")
    print(f"🔤 Complete: '{question_info.get('complete_word')}'")
    
    # Submit correct answer
    submit_data = {
        "user_id": user_id,
        "answer": question_info.get('expected_answer'),
        "response_time": 3
    }
    
    result = requests.post(f"{base_url}/api/spelling/submit", json=submit_data)
    result_info = result.json()
    
    print(f"✅ Result: {result_info.get('is_correct')}")
    print(f"🏆 Points: {result_info.get('points_earned')}")
    print(f"💬 Feedback: {result_info.get('ai_feedback')}")
    print(f"🔥 Streak: {result_info.get('current_streak')}")

if __name__ == "__main__":
    test_spelling_simple()