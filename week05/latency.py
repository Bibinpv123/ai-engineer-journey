# week05/latency.py — time one voice turn: transcribe → FlightAI → speak
import time
from week05.agent import reply
from week05.voice import speak, stt_model, transcribe, tts_model

t = time.perf_counter()
stt_model(); tts_model()                            # load once; not part of a turn
print(f"models loaded in {time.perf_counter() - t:.1f}s (once, at start-up)")

t0 = time.perf_counter()
question = transcribe("week05/question.m4a")
t1 = time.perf_counter()
answer = reply(question, [])                        # the same FlightAI turn as the app (config.MODEL)
t2 = time.perf_counter()
speak(answer)
t3 = time.perf_counter()

print(f"heard:   {question}\nanswer:  {answer}")
print(f"stt {t1 - t0:.1f}s, llm {t2 - t1:.1f}s, tts {t3 - t2:.1f}s, total {t3 - t0:.1f}s")
# play it:  afplay week05/reply.wav

# run: uv run python -m week05.latency
