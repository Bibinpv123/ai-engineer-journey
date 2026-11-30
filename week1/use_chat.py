# week1/use_chat.py
from chat.models import Conversation

convo = Conversation()
convo.add("system", "You are helpful.")
convo.add("user", "Hi!")
convo.add("assistant", "Hello! How can I help?")
for m in convo.last(2):
    print(f"{m.role}: {m.content}")

# run:
# uv run python -m week1.use_chat
