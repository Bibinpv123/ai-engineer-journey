# week05/config.py — model names and settings, in one place
import logging
import os

ON_SPACE = bool(os.getenv("SPACE_ID"))         # Hugging Face sets SPACE_ID on every Space

PROVIDER = "groq"
MODEL = "openai/gpt-oss-120b"                  # course: llama-3.3-70b-versatile (404 for us)
VISION = ("gemini", "gemini-3.5-flash-lite")   # course: gemini-2.5-flash (404 for us)
VISION_LOCAL = ("ollama", "qwen2.5vl:3b")      # the Day 31 local comparison
STT_MODEL = "tiny" if ON_SPACE else "small"    # faster-whisper size: tiny is fast on a free CPU Space
VOICE = "af_heart"                             # Kokoro voice
MAX_TOOL_ROUNDS = 5                            # stop a model that keeps calling tools

DB = "week05/flight.db"
POSTCARDS = "week05/postcards"
LOG_FILE = "week05/app.log"

logging.basicConfig(filename=LOG_FILE, level=logging.WARNING,      # other libraries: warnings only
                    format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("flightai")
log.setLevel(logging.INFO)                                          # ours: every model and tool call

# try the whole app on a local model:  PROVIDER, MODEL = "ollama", "qwen2.5:7b"
