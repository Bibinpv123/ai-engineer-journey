# tests/test_conversation.py
import pytest
from chat.models import Conversation


def test_add_and_last():
    c = Conversation()
    c.add("user", "a")
    c.add("assistant", "b")
    assert [m.content for m in c.last(1)] == ["b"]


def test_invalid_role_raises():
    with pytest.raises(ValueError):
        Conversation().add("robot", "beep")


def test_last_zero_is_empty():
    c = Conversation()
    c.add("user", "a")
    assert c.last(0) == []

# run:
# uv run pytest -v
