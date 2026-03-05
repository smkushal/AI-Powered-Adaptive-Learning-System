# test_speech_simple.py
import speech_recognition as sr
import time

def test_speech_simple():
    print("🎤 SIMPLE SPEECH RECOGNITION TEST")
    
    r = sr.Recognizer()
    
    # List available microphones
    print("Available microphones:")
    for i, mic in enumerate(sr.Microphone.list_microphone_names()):
        print(f"  {i}: {mic}")
    
    # Try with each microphone
    for mic_index in [0, 1, 5, 9, 10]:  # Based on your available mics
        try:
            print(f"\nTrying microphone {mic_index}...")
            with sr.Microphone(device_index=mic_index) as source:
                print("Adjusting for noise...")
                r.adjust_for_ambient_noise(source, duration=2)
                print("Say something now!")
                audio = r.listen(source, timeout=10, phrase_time_limit=5)
                
                print("Processing...")
                text = r.recognize_google(audio)
                print(f"✅ SUCCESS! You said: '{text}'")
                return True
                
        except sr.WaitTimeoutError:
            print("❌ No speech detected")
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
        except Exception as e:
            print(f"❌ Error with mic {mic_index}: {e}")
    
    print("\n💡 TIPS:")
    print("1. Make sure microphone permissions are enabled")
    print("2. Speak clearly and not too fast")
    print("3. Try a different microphone")
    print("4. Check internet connection (Google API needs internet)")
    
    return False

if __name__ == "__main__":
    test_speech_simple()