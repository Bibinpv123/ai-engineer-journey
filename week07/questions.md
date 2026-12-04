# Test questions for the NimbusDesk knowledge base

Written from 5 documents: 01 pricing, 02 refunds, 05 support hours, 06 API rate limits, 29 student and nonprofit discounts.
Mark each answer from `naive_answer` as ✅ right or ❌ wrong.

| #  | question | type | expected answer | source | naive |
|----|----------|------|-----------------|--------|-------|
| 1  | How much does the Starter plan cost per month? | simple fact | ₹999 a month | 01 | ✅ ₹999 |
| 2  | What refund do I get if I cancel an annual Enterprise plan within 30 days? | simple fact | 80% of the amount paid | 02 | ❌ "no refund info" (doc 02 not sent) |
| 3  | Can I get my money back if I stop using NimbusDesk? | **reworded** (the doc says "refund" and "cancellation") | Yes, 100% within 7 days of the first charge on monthly plans; 80% within 30 days on annual Enterprise; no refund after that | 02 | ❌ "no refund info" (reworded: missed doc 02) |
| 4  | When is Premium (Tier-2/3) support available? | simple fact | 08:00–20:00 IST, Monday to Friday | 05 | ❌ "not specified" (1st run said "24 × 7": wrong) |
| 5  | How quickly must a P1 critical ticket be acknowledged? | simple fact | Within 15 minutes (resolved within 4 hours) | 05 | ❌ **"within 2 minutes"**: confident and wrong (read the analytics doc) |
| 6  | Who leads the Escalation Management Team? | name | Arjun Nair (deputy: Priya Rao) | 05 | ❌ "no lead named" (doc 05 not sent) |
| 7  | How many API requests per minute does the Professional plan allow? | number | 300 a minute (18,000 an hour) | 06 | ❌ "not specified" (doc 06 not sent) |
| 8  | What discount do students get, and for how long must they sign up? | two facts in one doc | 30% off, minimum 6-month contract, up to 25 users | 29 | ❌ "no student discount" (doc 29 not sent) |
| 9  | How much does the Pro plan cost, and how many API calls per minute does it get? | **needs 2 documents** | ₹2,999 a month (01) and 300 requests a minute (06, where it's called "Professional") | 01 + 06 | ½ price ✅; **API "3,600 a minute"**: confident and wrong (from the Jira doc) |
| 10 | What is the Wi-Fi password at the Kochi office? | **not in the docs** | Should say the documents don't contain this | none | ✅ "not in the documents" |

## Result: 2 of 10 right (plus half of #9)

- **Honest misses (6):** #2, 3, 4, 6, 7, 8. The right document wasn't among the 3 sent, so the model said "not in the context".
- **Confident and wrong (2):** #5 (2 minutes instead of 15) and the API half of #9 (3,600 a minute instead of 300). The model answered from the wrong document, the most dangerous kind of failure.
- **Lucky:** #1 and #9's price were right only because `01-pricing` comes first in the folder.
- **Same question, different answer:** #4 said "24 × 7" in the first run and "not specified" in the second, because the model isn't at temperature 0.
- **Why:** keyword search matched common words ("does", "plan", "what") in 20–39 files and took the first 3, not the best 3. It doesn't understand meaning: "money back" never finds "refund".

## Things I noticed in the documents

- The plan names don't match: "Starter / Pro / Enterprise" (01), "Starter / Professional / Enterprise" (02, 06), "Free" (06 only) and "Standard / Premium" (29).
- The same person has different jobs: Rajesh Iyer is CEO (01), Engineering Lead (06) and Finance Lead (29).
- An LLM wrote each file separately, so they contradict each other, as real company documents often do. A RAG system can find a document that is "right" in one file and wrong in another.
