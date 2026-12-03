# week05/speech.py — speech to text (faster-whisper) and text to speech (Kokoro), loaded once
from functools import cache
import numpy as np
import soundfile as sf


@cache
def stt_model():
    from faster_whisper import WhisperModel
    return WhisperModel("small", device="cpu", compute_type="int8")


@cache
def tts_model():
    from kokoro import KPipeline
    return KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")   # American English


def transcribe(path: str) -> str:
    segments, info = stt_model().transcribe(path)
    return " ".join(s.text for s in segments).strip()


def speak(text: str, out: str = "week05/reply.wav") -> str:
    audio = np.concatenate([a for _, _, a in tts_model()(text, voice="af_heart")])
    sf.write(out, audio, 24000)
    return out
