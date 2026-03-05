# test_audio_record.py - Manual recording test
import pyaudio
import wave
import os

def record_audio_test():
    print("🎙️ MANUAL AUDIO RECORDING TEST")
    print("This will record 3 seconds of audio and save it as test.wav")
    
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 44100
    RECORD_SECONDS = 3
    
    p = pyaudio.PyAudio()
    
    print("🎤 Recording... SPEAK NOW!")
    
    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)
    
    frames = []
    
    for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)
        frames.append(data)
    
    print("✅ Recording finished")
    
    stream.stop_stream()
    stream.close()
    p.terminate()
    
    # Save file
    wf = wave.open("test_audio.wav", 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(p.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames))
    wf.close()
    
    print("📁 Audio saved as 'test_audio.wav'")
    print("💡 Check if file exists and has size > 0 bytes")
    
    if os.path.exists("test_audio.wav"):
        size = os.path.getsize("test_audio.wav")
        print(f"📊 File size: {size} bytes")
        if size > 1000:
            print("✅ Audio file looks good!")
        else:
            print("❌ Audio file too small - microphone may not be recording")

if __name__ == "__main__":
    record_audio_test()