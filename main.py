# main.py

from audio import record_audio
from stt import transcribe
from llm import query_llm
from tts import speak

def main():
    while True:
        audio_file = record_audio()

        text = transcribe(audio_file)
        print("🧾 You said:", text)

        if "exit" in text.lower():
            break

        response = query_llm(text)
        print("🤖 AI:", response)

        speak(response)

if __name__ == "__main__":
    main()