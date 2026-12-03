# week05/vision.py — read a boarding-pass image with a vision model
import base64
import time
from datetime import date
from pydantic import BaseModel
from llm import client
from week05.config import VISION, VISION_LOCAL, log

PROMPT = "Extract passenger, flight, seat, date and gate as JSON."


def image_part(path: str) -> dict:
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    return {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}}


# step 1: plain JSON text (the course code, in a function)
def read_raw(path: str, provider: str = VISION[0], model: str = VISION[1]) -> str:
    r = client(provider).chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": [{"type": "text", "text": PROMPT}, image_part(path)]}])
    return r.choices[0].message.content


# step 2: a fixed shape (response_format), then Pydantic checks it — as on Day 23
class BoardingPass(BaseModel):
    passenger: str
    flight: str
    seat: str
    date: date       # "15 JAN 2027" on the card must come back as 2027-01-15
    gate: str


SCHEMA = {"type": "json_schema",
          "json_schema": {"name": "BoardingPass", "schema": BoardingPass.model_json_schema()}}


def read_pass(path: str, provider: str = VISION[0], model: str = VISION[1]) -> BoardingPass:
    t = time.perf_counter()
    r = client(provider).chat.completions.create(
        model=model, response_format=SCHEMA, temperature=0,
        messages=[{"role": "user", "content": [{"type": "text", "text": PROMPT}, image_part(path)]}])
    u = r.usage
    log.info("vision model=%s in=%s out=%s %.2fs", model, u and u.prompt_tokens,
             u and u.completion_tokens, time.perf_counter() - t)
    return BoardingPass.model_validate_json(r.choices[0].message.content)


if __name__ == "__main__":
    IMG = "week05/boarding_pass.png"
    print("step 1, raw:\n", read_raw(IMG))
    for provider, model in [VISION, VISION_LOCAL]:   # course: llama3.2-vision (7.9 GB, too big for the disk)
        try:
            print(f"\nstep 2, {provider} {model}:\n", repr(read_pass(IMG, provider, model)))
        except Exception as e:
            print(f"\nstep 2, {provider} {model}: FAILED — {type(e).__name__}: {e}")

# run: uv run python -m week05.vision
