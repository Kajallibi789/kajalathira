# test_stt.py
from audio import record_audio
from stt import transcribe

audio = record_audio(duration=3)
text = transcribe(audio)

print("Recognized:", text)