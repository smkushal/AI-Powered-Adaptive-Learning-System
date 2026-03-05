# test_camera.py
import requests
import base64
import cv2
import numpy as np

def test_camera_analysis():
    print("🎥 TESTING CAMERA STRESS ANALYSIS...")
    
    # Create a dummy image (simulating camera feed)
    dummy_image = np.ones((480, 640, 3), dtype=np.uint8) * 128  # Gray image
    cv2.putText(dummy_image, "Test Student", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Convert to base64
    _, buffer = cv2.imencode('.jpg', dummy_image)
    image_base64 = base64.b64encode(buffer).decode('utf-8')
    image_data = f"data:image/jpeg;base64,{image_base64}"
    
    # Test camera analysis
    data = {
        "image_data": image_data,
        "current_question": "What is 5 + 3?"
    }
    
    response = requests.post("http://localhost:5001/api/camera/analyze", json=data)
    
    if response.status_code == 200:
        analysis = response.json()
        print("✅ Camera Analysis Working:")
        print(f"   📊 Stress Level: {analysis.get('stress_level'):.2f}")
        print(f"   👀 Attention Score: {analysis.get('attention_score'):.2f}")
        print(f"   ❤️  Pulse Rate: {analysis.get('pulse_rate')} BPM")
        print(f"   🆘 Needs Help: {analysis.get('needs_help')}")
        print(f"   💬 Help Message: {analysis.get('help_message')}")
        print(f"   🎯 Analysis Type: {analysis.get('analysis_type')}")
    else:
        print("❌ Camera Analysis Failed")

if __name__ == "__main__":
    test_camera_analysis()
