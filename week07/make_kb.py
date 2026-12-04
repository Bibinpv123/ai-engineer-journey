# week07/make_kb.py
from pathlib import Path
from llm import ask

TOPICS = [
  "pricing plans (Starter, Pro, Enterprise) with exact monthly prices in INR",
  "refund and cancellation policy", "data retention policy", "SLA and uptime guarantees",
  "support hours and escalation levels", "API rate limits per plan", "SSO and SAML setup",
  "GDPR and Indian DPDP compliance", "mobile app features", "Slack integration",
  "Jira integration", "Salesforce integration", "email channel setup", "chatbot widget",
  "AI auto-reply feature", "analytics dashboard", "user roles and permissions",
  "onboarding process for new customers", "company history and founders",
  "office locations", "careers and hiring process", "security certifications",
  "incident: March outage postmortem", "release notes v5.0", "release notes v5.1",
  "product roadmap next year", "partner program", "reseller discounts",
  "student and nonprofit discounts", "data export formats", "backup and restore",
  "custom domains", "webhooks", "audit logs", "two-factor authentication",
  "employee handbook: leave policy", "employee handbook: remote work",
  "customer case study: Acme Retail", "customer case study: Globex Bank", "FAQ",
]
out = Path("week07/kb"); out.mkdir(parents=True, exist_ok=True)
for i, topic in enumerate(TOPICS, 1):
    path = out / f"{i:02d}-{topic.split(':')[0].split('(')[0].strip().replace(' ', '-')[:40]}.md"
    if path.exists():                       # already written in an earlier run
        print("skip", i, topic); continue
    text = ask("groq", f"Write a realistic internal document for NimbusDesk, a helpdesk SaaS "
                       f"company based in Kochi, about: {topic}. 250-400 words, Markdown with "
                       f"headings. Include specific numbers, dates and names.")
    path.write_text(text)
    print("wrote", i, topic)

# run: uv run python -m week07.make_kb   (takes 2-4 minutes)
