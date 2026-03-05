# test_real_camera.py
import cv2
import base64
import requests

def test_real_camera():
    print("📷 TESTING REAL CAMERA INTEGRATION...")
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Cannot access camera. Using simulation mode.")
        return
    
    print("✅ Camera accessed successfully!")
    
    # Capture frame
    ret, frame = cap.read()
    if ret:
        # Convert frame to base64
        _, buffer = cv2.imencode('.jpg', frame)
        image_base64 = base64.b64encode(buffer).decode('utf-8')
        image_data = f"data:image/jpeg;base64,{image_base64}"
        
        # Analyze frame
        data = {
            "image_data": image_data,
            "current_question": "Testing real camera feed"
        }
        
        response = requests.post("http://localhost:5001/api/camera/analyze", json=data)
        
        if response.status_code == 200:
            analysis = response.json()
            print("🎯 Real Camera Analysis:")
            print(f"   Face Detected: {analysis.get('face_detected')}")
            print(f"   Eyes Detected: {analysis.get('eyes_detected')}")
            print(f"   Stress: {analysis.get('stress_level'):.2f}")
            print(f"   Attention: {analysis.get('attention_score'):.2f}")
    
    cap.release()

if __name__ == "__main__":
    test_real_camera()
