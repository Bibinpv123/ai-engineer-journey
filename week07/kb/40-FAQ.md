# NimbusDesk Internal FAQ Guideline  
*Version 3.2 – Updated 03 Dec 2026*  

---

## 1. Purpose  

The FAQ (Frequently Asked Questions) repository is the first‑line knowledge base for both customers and support agents. It reduces ticket volume, improves self‑service adoption, and ensures consistent messaging across all channels (web portal, chat, and email).  

> **Goal:** Keep the FAQ at ≤ 15 % of total inbound tickets by **31 Mar 2027**.

---

## 2. Current Statistics (as of 15 Sep 2024)  

| Metric | Value |
|--------|-------|
| Active customers | **12,342** |
| Total FAQ articles | **158** |
| Avg. article views per month | **42,870** |
| Ticket deflection rate (FAQ‑driven) | **13 %** |
| SLA for FAQ updates | **24 hrs** from request |

---

## 3. FAQ Creation Process  

| Step | Owner | Deadline | Notes |
|------|-------|----------|-------|
| 1. Identify gap (support data, NPS feedback) | Support Analyst (Rohit Kumar) | **2 business days** after detection | Pull from ticket tags “FAQ‑request”. |
| 2. Draft article (template v2.1) | Content Engineer (Anjali Menon) | **3 business days** | Include screenshots, code snippets, and version numbers. |
| 3. Peer review (Legal & Product) | Legal Lead (Vikram Pillai) & Product Manager (Sneha Thomas) | **1 business day** | Verify compliance and feature accuracy. |
| 4. Publish to Knowledge Base (KB) | KB Admin (Arun Nair) | **Same day** | Tag with appropriate categories (e.g., *Billing > Invoices*). |
| 5. Notify support team (Slack #faq‑updates) | KB Admin | **Immediate** | Include link and change log. |

All timestamps are logged in the internal ticketing system (Jira‑SM #NB‑FAQ‑*).

---

## 4. Quarterly Review Cycle  

- **Review Window:** 1 – 15 April, 1 – 15 July, 1 – 15 Oct, 1 – 15 Jan.  
- **Owner:** Support Operations Manager (Leena George).  
- **Deliverables:**  
  1. Usage analytics (views vs. ticket deflection).  
  2. Content freshness audit – retire articles older than **18 months** with < 200 views.  
  3. Gap analysis – add ≥ 5 new articles per quarter.  

All review reports are stored in the “FAQ_QBR” folder on SharePoint (path: `\\NimbusDesk\Docs\FAQ_QBR\`).

---

## 5. Metrics & Reporting  

- **Deflection Dashboard** (PowerBI): updated daily; key KPI is *FAQ‑Deflection Ratio*.  
- **Monthly Email Summary** to all agents (sent by **Rohit Kumar**) includes top 5 viewed articles and any SLA breaches.  

---

## 6. Contacts  

| Role | Name | Email |
|------|------|-------|
| Product Manager | Sneha Thomas | sneha.thomas@nimbusdesk.com |
| Support Lead | Rohit Kumar | rohit.kumar@nimbusdesk.com |
| Content Engineer | Anjali Menon | anjali.menon@nimbusdesk.com |
| Legal Lead | Vikram Pillai | vikram.pillai@nimbusdesk.com |
| Operations Manager | Leena George | leena.george@nimbusdesk.com |

---

> **Reminder:** Any deviation from the 24‑hour SLA must be logged in Jira with a justification and escalated to the Operations Manager within 4 hours.  

---  

*Prepared by the Knowledge Management Team, NimbusDesk – Kochi*