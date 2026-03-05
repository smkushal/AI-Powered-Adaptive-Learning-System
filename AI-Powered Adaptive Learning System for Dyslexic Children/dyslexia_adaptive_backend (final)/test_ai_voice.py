# test_ai_voice.py
from app.utils.voice_utils import voice_utils
import time

def test_ai_voice():
    print("🗣️ TESTING AI VOICE CONVERSATION...")
    
    # Test basic speech
    print("1. Testing basic speech...")
    voice_utils.speak("Hello! I'm your AI tutor. Let's learn together!")
    time.sleep(1)
    
    # Test slow speech for help
    print("2. Testing slow speech for help...")
    voice_utils.speak("Let me help you with this word.", slow=True)
    time.sleep(1)
    
    # Test word-by-word spelling
    print("3. Testing word spelling...")
    voice_utils.speak_word_with_letters("elephant")
    time.sleep(1)
    
    # Test sentence highlighting
    print("4. Testing sentence highlighting...")
    voice_utils.speak_sentence_with_highlight("The quick brown fox jumps over the lazy dog", "fox")
    time.sleep(1)
    
    # Test encouragement messages
    print("5. Testing encouragement...")
    encouragement = voice_utils.get_encouragement()
    print(f"   Encouragement: {encouragement}")
    voice_utils.speak(encouragement)
    
    # Test help messages for different modules
    print("6. Testing module-specific help...")
    math_help = voice_utils.get_help_message('math', 'easy')
    spelling_help = voice_utils.get_help_message('spelling', 'medium') 
    reading_help = voice_utils.get_help_message('reading', 'hard')
    
    print(f"   Math Help: {math_help}")
    print(f"   Spelling Help: {spelling_help}")
    print(f"   Reading Help: {reading_help}")
    
    voice_utils.speak(math_help)
    
    print("✅ AI Voice Testing Completed!")

if __name__ == "__main__":
    test_ai_voice()
