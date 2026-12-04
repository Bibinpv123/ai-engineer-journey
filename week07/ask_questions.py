import time
from pathlib import Path
from week07.naive import naive_answer

# The 10 questions from week07/questions.md
QUESTIONS = [
    "How much does the Starter plan cost per month?",
    "What refund do I get if I cancel an annual Enterprise plan within 30 days?",
    "Can I get my money back if I stop using NimbusDesk?",
    "When is Premium (Tier-2/3) support available?",
    "How quickly must a P1 critical ticket be acknowledged?",
    "Who leads the Escalation Management Team?",
    "How many API requests per minute does the Professional plan allow?",
    "What discount do students get, and for how long must they sign up?",
    "How much does the Pro plan cost, and how many API calls per minute does it get?",
    "What is the Wi-Fi password at the Kochi office?",
]

lines = []
for i, q in enumerate(QUESTIONS, 1):
    block = f"### {i}. {q}\n\n{naive_answer(q)}\n"
    print(block)
    lines.append(block)
    Path("week07/naive_answers.md").write_text("# Naive keyword search: answers\n\n" + "\n".join(lines))  # save every time
    if i < len(QUESTIONS):
        time.sleep(30)    # Groq free tier: 8,000 tokens per minute
print("Saved week07/naive_answers.md")

# run: uv run python -m week07.ask_questions
