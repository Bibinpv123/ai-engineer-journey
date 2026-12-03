# week05/tool_demo.py — the Day 29-30 tool demos; the loop itself now lives in week05/agent.py
# every model and tool call is written to week05/app.log
from week05.agent import run

print(run([{"role": "user", "content": "Compare ticket prices to Tokyo and Dubai."}]))
print(run([{"role": "user", "content": "Book a flight to Paris for Anu Thomas on 2027-01-15."}]))

# run: uv run python -m week05.tool_demo     then: tail week05/app.log
