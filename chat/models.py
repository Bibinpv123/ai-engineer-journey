# chat/models.py
from dataclasses import dataclass


@dataclass
class Message:
    role: str      # "system", "user" or "assistant"
    content: str


VALID_ROLES = {"system", "user", "assistant"}


class Conversation:
    def __init__(self) -> None:
        self.messages: list[Message] = []

    def add(self, role: str, content: str) -> Message:
        if role not in VALID_ROLES:
            raise ValueError(f"Invalid role: {role}")
        msg = Message(role, content)
        self.messages.append(msg)
        return msg

    def last(self, n: int) -> list[Message]:
        return self.messages[-n:] if n > 0 else []
