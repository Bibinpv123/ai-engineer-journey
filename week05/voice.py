# week05/voice.py — speech to text (faster-whisper) and text to speech (Kokoro), each loaded once
import time
from functools import cache
import numpy as np
import soundfile as sf
from week05.config import STT_MODEL, VOICE, log


@cache
def stt_model():
    from faster_whisper import WhisperModel
    return WhisperModel(STT_MODEL, device="cpu", compute_type="int8")


@cache
def tts_model():
    from kokoro import KPipeline
    return KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")   # American English


def transcribe(path: str) -> str:
    t = time.perf_counter()
    segments, info = stt_model().transcribe(path)
    text = " ".join(s.text for s in segments).strip()
    log.info("stt model=whisper-%s lang=%s %.2fs text=%r", STT_MODEL, info.language, time.perf_counter() - t, text)
    return text


def speak(text: str, out: str = "week05/reply.wav") -> str:
    t = time.perf_counter()
    audio = np.concatenate([a for _, _, a in tts_model()(text, voice=VOICE)])
    sf.write(out, audio, 24000)
    log.info("tts model=kokoro voice=%s chars=%d %.2fs", VOICE, len(text), time.perf_counter() - t)
    return out


if __name__ == "__main__":
    print(transcribe("week05/question.m4a"))

# run: uv run python -m week05.voice
