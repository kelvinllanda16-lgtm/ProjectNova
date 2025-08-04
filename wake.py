import os
import queue
import sounddevice as sd
import vosk
import json

q = queue.Queue()
model = vosk.Model("model")

def callback(indata, frames, time, status):
    if status:
        print(status, flush=True)
    q.put(bytes(indata))

with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("Nova is listening... Say 'Nova' to activate.")
    rec = vosk.KaldiRecognizer(model, 16000)
    while True:
        data = q.get()
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text = result.get("text", "")
            print(f"You said: {text}")
            if "nova" in text.lower():
                print("Wake word detected! Running nova.sh")
                os.system("bash ~/nova.sh")
