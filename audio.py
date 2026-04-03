# audio.py
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

def record_audio(filename="temp/input.wav", fs=16000):
    print("🎤 Speak (auto-stop on silence)...")

    silence_threshold = 500  # adjust if needed
    silence_duration = 1.5   # seconds of silence to stop

    recording = []
    silent_chunks = 0
    chunk_size = int(fs * 0.5)  # 0.5 sec chunks

    while True:
        chunk = sd.rec(chunk_size, samplerate=fs, channels=1, dtype='int16')
        sd.wait()

        recording.append(chunk)

        volume = np.linalg.norm(chunk)

        if volume < silence_threshold:
            silent_chunks += 1
        else:
            silent_chunks = 0

        if silent_chunks > (silence_duration / 0.5):
            break

    audio = np.concatenate(recording, axis=0)
    write(filename, fs, audio)

    print("✅ Recording stopped")
    return filename