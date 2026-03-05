# test_microphone.py - Check microphone
import speech_recognition as sr

def list_microphones():
    print("🔍 CHECKING MICROPHONES...")
    print(sr.Microphone.list_microphone_names())

def test_microphone():
    r = sr.Recognizer()
    
    try:
        # Try different microphone indices
        for i in range(3):
            try:
                print(f"Trying microphone {i}...")
                with sr.Microphone(device_index=i) as source:
                    print(f"Microphone {i} works! Say something...")
                    audio = r.listen(source, timeout=3)
                    text = r.recognize_google(audio)
                    print(f"✅ Mic {i} heard: {text}")
                    return
            except:
                print(f"❌ Mic {i} failed")
                
        print("💡 No working microphones found.")
        
    except Exception as e:
        print(f"❌ Microphone test failed: {e}")

if __name__ == "__main__":
    list_microphones()
    test_microphone()
