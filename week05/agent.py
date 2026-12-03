# week05/agent.py — the tool-calling loop, plus one chat turn for the app
import json
import os
import time
from datetime import date
from functools import lru_cache
from pydantic import ValidationError
from llm import client
from week05.config import MAX_TOOL_ROUNDS, MODEL, POSTCARDS, PROVIDER, log
from week05.prompts import SYSTEM
from week05.tools import FUNCS, TOOLS, handle_confirmation
from week05.vision import read_pass


def call_tool(name: str, arguments: str) -> str:
    t = time.perf_counter()
    try:
        args = json.loads(arguments)
        result = FUNCS[name](**args)
    except Exception as e:      # unknown tool, broken JSON, missing argument: tell the model, don't crash
        args, result = arguments, f"ERROR: {type(e).__name__}: {e}"
    log.info("tool %s args=%s result=%s %.2fs", name, args, result, time.perf_counter() - t)
    return result


def stream(messages: list[dict], provider: str = PROVIDER, model: str = MODEL):
    """Yield the answer as it grows. If the model asks for tools instead, run them and ask again."""
    shown = ""                                  # text from earlier rounds (rare: "Let me check...")
    for _ in range(MAX_TOOL_ROUNDS):
        t = time.perf_counter()
        resp = client(provider).chat.completions.create(
            model=model, messages=messages, tools=TOOLS,
            stream=True, stream_options={"include_usage": True})
        text, calls, u = "", {}, None
        for chunk in resp:
            u = chunk.usage or u                # token counts arrive in the last chunk
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta
            if delta.content:
                text += delta.content
                yield shown + text
            for tc in delta.tool_calls or []:   # a tool call can arrive in pieces: join them by index
                c = calls.setdefault(tc.index, {"id": "", "name": "", "arguments": ""})
                c["id"] = tc.id or c["id"]
                if tc.function:
                    c["name"] = tc.function.name or c["name"]
                    c["arguments"] += tc.function.arguments or ""
        log.info("llm model=%s in=%s out=%s %.2fs", model, u and u.prompt_tokens,
                 u and u.completion_tokens, time.perf_counter() - t)
        if not calls:
            return
        shown += text + ("\n\n" if text else "")
        messages.append({"role": "assistant", "content": text,
                         "tool_calls": [{"id": c["id"], "type": "function",
                                         "function": {"name": c["name"], "arguments": c["arguments"]}}
                                        for c in calls.values()]})
        for c in calls.values():
            messages.append({"role": "tool", "tool_call_id": c["id"],
                             "content": call_tool(c["name"], c["arguments"])})
    log.warning("stopped after %d tool rounds", MAX_TOOL_ROUNDS)
    yield shown + "Sorry, I couldn't finish that. Please ask a human agent."


def run(messages: list[dict], provider: str = PROVIDER, model: str = MODEL) -> str:
    """The same loop, but return only the finished answer (for scripts)."""
    text = ""
    for text in stream(messages, provider, model):
        pass
    return text


@lru_cache
def pass_info(path: str) -> str:
    """Send an uploaded boarding pass to the vision model once per upload."""
    try:
        bp = read_pass(path)
        return f"The user's boarding pass, read from their upload: {bp.model_dump_json()}"
    except ValidationError as e:
        return f"The user uploaded a boarding pass, but it could not be read: {e.errors()[0]['msg']}"


def postcard_for(message: str) -> str | None:
    """The postcard whose file name (the city) appears in the message, if any."""
    if not os.path.isdir(POSTCARDS):
        return None
    for f in sorted(os.listdir(POSTCARDS)):
        city, ext = os.path.splitext(f)
        if ext.lower() in (".png", ".jpg", ".jpeg", ".webp") and city.lower() in message.lower():
            return os.path.join(POSTCARDS, f)
    return None


def reply_stream(message: str, history: list[dict], boarding_pass: str | None = None):
    """One chat turn, streamed: "yes" confirms a pending booking; anything else goes to the model with tools."""
    confirmed = handle_confirmation(message)
    if confirmed:
        log.info("booking confirmed by the user")
        yield confirmed
        return
    system = SYSTEM + f"\nToday is {date.today()}."          # so "next Friday" becomes a real date
    if boarding_pass:
        system += "\n\n" + pass_info(boarding_pass)
    yield from stream([{"role": "system", "content": system}] + history + [{"role": "user", "content": message}])


def reply(message: str, history: list[dict], boarding_pass: str | None = None) -> str:
    """The same turn, returning only the finished answer (for scripts like latency.py)."""
    text = ""
    for text in reply_stream(message, history, boarding_pass):
        pass
    return text
