import asyncio
import tempfile
import time
from pathlib import Path

import whisper
import sounddevice as sd
import edge_tts
import pygame
import numpy as np


class EireeVoice:

    def __init__(self):
        self.model = None
        self.sample_rate = 16000
        self.voice = "en-US-JennyNeural"

    def listen(self, duration=5):

        if self.model is None:
            self.model = whisper.load_model("base")

        print("Listening...")

        recording = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        audio = recording.flatten()

        if np.max(np.abs(audio)) < 0.001:
            return ""

        print("Recognizing speech...")

        result = self.model.transcribe(
            audio,
            language="en",
            fp16=False
        )

        return result["text"].strip()

    async def generate_audio(self, text, path):

        communicate = edge_tts.Communicate(
            text, self.voice
        )

        await communicate.save(str(path))

    def speak(self, text):

        if not text.strip():
            return

        with tempfile.TemporaryDirectory() as folder:

            audio_path = Path(folder) / "response.mp3"

            asyncio.run(
                self.generate_audio(text, audio_path)
            )

            pygame.mixer.init()

            try:
                pygame.mixer.music.load(str(audio_path))
                pygame.mixer.music.play()

                while pygame.mixer.music.get_busy():
                    time.sleep(0.1)

            finally:
                pygame.mixer.music.stop()
                pygame.mixer.music.unload()
                pygame.mixer.quit()