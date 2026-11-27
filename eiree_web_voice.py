import io
import re
import asyncio
import whisper
import edge_tts
import numpy as np
from scipy.io import wavfile


# ==========================================
# SPEECH-TO-TEXT
# ==========================================

class EireeWebVoice:

    def __init__(self):
        self.model = None

    def transcribe(self, audio_bytes):

        if not audio_bytes:
            return ""

        sample_rate, audio = wavfile.read(
            io.BytesIO(audio_bytes)
        )

        if sample_rate != 16000:
            raise ValueError("Expected 16000 Hz audio.")

        if audio.size == 0:
            return ""

        # Normalize audio
        if audio.dtype == np.uint8:

            audio = (
                audio.astype(np.float32) - 128.0
            ) / 128.0

        elif np.issubdtype(audio.dtype, np.signedinteger):

            scale = float(np.iinfo(audio.dtype).max) + 1.0

            audio = audio.astype(np.float32) / scale

        else:
            audio = audio.astype(np.float32)

        # Convert stereo to mono
        if audio.ndim > 1:
            audio = audio.mean(axis=1)

        # Detect silent audio
        if np.max(np.abs(audio)) < 0.001:
            return ""

        # Load Whisper only when required
        if self.model is None:
            self.model = whisper.load_model("base")

        result = self.model.transcribe(
            audio,
            language="en",
            fp16=False
        )

        return result["text"].strip()


# ==========================================
# TEXT-TO-SPEECH
# ==========================================

class EireeWebSpeech:

    def __init__(self):
        self.voice = "en-US-JennyNeural"

    async def generate_audio(self, text):

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice,
            rate="+0%",
            volume="+0%"
        )

        audio_data = bytearray()

        async for chunk in communicate.stream():

            if chunk["type"] == "audio":
                audio_data.extend(chunk["data"])

        if not audio_data:
            raise RuntimeError(
                "No speech audio was generated."
            )

        return bytes(audio_data)

    def speak(self, text):

        if not text:
            return b""

        # Remove Markdown links
        text = re.sub(
            r"\[([^\]]+)\]\([^)]+\)",
            r"\1",
            text
        )

        # Remove standalone URLs
        text = re.sub(
            r"https?://\S+",
            "",
            text
        )

        # Remove Markdown formatting
        text = text.replace("**", "")
        text = text.replace("`", "")
        text = text.strip()

        if not text:
            return b""

        return asyncio.run(
            self.generate_audio(text)
        )