# tts.py
import pyttsx3

def speak(text):
    engine = pyttsx3.init()  # 🔥 reinitialize every time
    
    engine.setProperty('rate', 150)
    
    engine.say(text)
    engine.runAndWait()
    engine.stop()