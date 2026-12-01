EMAILS = [
    "Hi Ravi, can we move Thursday's demo with Acme Corp to 12 March at 3pm? Thanks, Priya",
    "Invoice INV-2201 for Rs 48,500 from Globex is due on 30 April. Please process. — Accounts",
    "This is the third time our dashboard is down. Fix it today or we cancel. — Sam, Initech",
    "Dear Anjali, we are pleased to offer you the role of Data Analyst at Northwind at Rs 12,00,000 per year, starting 1 June. Please reply by 15 May. — Meera, HR",
    "Hi team, the quarterly review with Umbra Foods is on 22 July at 10am in Kochi. Arjun and Fatima will present. — Neha",
    "We were charged $240 twice for order 7719 on 3 August. Please refund one payment. — Daniel, Bluepeak Travel",
    "Hi Thomas, thank you for interviewing with Lumen Labs on 9 September. We have chosen another candidate. — Kavya",
    "Reminder: invoice INV-3087 for EUR 1,950 from Harbor Design was due on 5 October and is still unpaid. — Elena",
    "Hi Joseph, great meeting you at the conference. Shall we catch up over coffee sometime next week? — Lina, Sunridge",
    "Hi Vikram, Orchid Bank has approved the Rs 3,75,000 budget. Can you and Sara join a kickoff call on 18 November at 4:30pm? — Rahul",
]

from typing import Literal
from pydantic import BaseModel, Field


class EmailFacts(BaseModel):
    company: str | None = Field(description="Company mentioned, if any")
    people: list[str] = Field(description="Names of people mentioned")
    dates: list[str] = Field(description="Dates or deadlines, as written")
    amounts: list[str] = Field(description="Money amounts with currency")
    intent: Literal["meeting", "payment", "complaint", "offer", "other"] = Field(description="Main purpose of the email")


import json
from llm import client

SCHEMA = {"type": "json_schema",
          "json_schema": {"name": "EmailFacts", "schema": EmailFacts.model_json_schema()}}


def extract(provider: str, model: str, email: str) -> str:
    r = client(provider).chat.completions.create(
        model=model, response_format=SCHEMA, temperature=0,
        messages=[{"role": "system", "content": "Extract facts from the email as JSON."},
                  {"role": "user", "content": email}])
    return r.choices[0].message.content

# print(extract("gemini", "gemini-3.5-flash-lite", EMAILS[0]))
print(extract("ollama", "qwen2.5:7b", EMAILS[0]))

# put steps 2-4 in week04/emails.py below EMAILS.  run: uv run python -m week04.emails

from pydantic import ValidationError


def extract_valid(provider, model, email, retries=1) -> EmailFacts:
    raw = extract(provider, model, email)
    for attempt in range(retries + 1):
        try:
            return EmailFacts.model_validate_json(raw)
        except ValidationError as e:
            if attempt == retries:
                raise
            raw = extract(provider, model,
                          f"{email}\n\nYour previous JSON was invalid: {e}. Return corrected JSON.")


results = [extract_valid("ollama", "qwen2.5:7b", e).model_dump() for e in EMAILS]
json.dump(results, open("week04/email_facts.json", "w"), indent=2)
print(f"saved {len(results)} validated records")

# run: uv run python -m week04.emails
