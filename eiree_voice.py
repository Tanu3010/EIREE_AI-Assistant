import asyncio
import tempfile
import time
from pathlib import Path

import whisper
import sounddevice as sd
import edge_tts
import pygame

from scipy.io.wavfile import write


class EireeVoice:

    def __init__(self):
        self.model = None
        self.sample_rate = 16000
        self.voice = "en-US-JennyNeural"

    def listen(self, duration=5):

        if self.model is None:
            print("Loading Whisper model...")
            self.model = whisper.load_model("base")

        print("Listening...")

        recording = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        with tempfile.TemporaryDirectory() as folder:

            audio_path = Path(folder) / "command.wav"

            write(audio_path, self.sample_rate, recording)

            print("Recognizing speech...")

            result = self.model.transcribe(
                str(audio_path),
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


if __name__ == "__main__":

    voice = EireeVoice()

    voice.speak(
        "Hello! I am EIREE, your intelligent AI assistant."
    )

    command = voice.listen()

    print("You:", command)

    if command:
        voice.speak("You said " + command)