# NimbusDesk – Internal Release Notes  
## Version 5.1 (Build 2026‑12‑15)

---

## 1. Overview
NimbusDesk v5.1 is the first major update of the 2026 release cycle. The build went live on **15 Dec 2026** after a six‑week sprint (02 Nov 2026 – 15 Dec 2026). It introduces three new third‑party integrations, a **15 %** reduction in ticket‑fetch latency, and a suite of stability fixes that bring the platform’s SLA to **99.97 %** for the month of December.

*Prepared by:* **Anjali Menon**, Product Manager – Helpdesk Core  
*QA Lead:* **Rohit Kumar**  
*Release Engineer:* **Deepa Varghese**  

---

## 2. New Features
| Feature | Description | Impact |
|---------|-------------|--------|
| **Zoho Desk Connector** | Bi‑directional sync of tickets, contacts, and SLA policies. | Enables cross‑platform reporting for 1,200+ Zoho users. |
| **Slack Bot v2** | Real‑time ticket alerts with quick‑reply actions. | Cuts average response time by **8 seconds** per ticket. |
| **AI‑Assist Suggestion Engine (Beta)** | Context‑aware response suggestions powered by LLM‑Nimbus‑3.5. | Projected to reduce agent handling time by **12 %**. |

*All new features are togglable via the **Feature Flag Dashboard** (Admin → Settings → Feature Flags).*

---

## 3. Performance Improvements
| Area | Metric (pre‑v5.1) | Metric (v5.1) | Δ |
|------|-------------------|----------------|----|
| Ticket fetch API latency | 420 ms | **357 ms** | **‑15 %** |
| Dashboard rendering time (large org) | 3.2 s | **2.6 s** | **‑19 %** |
| Database connection pool size | 100 | **130** | **+30 %** |

Optimizations were made to the **PostgreSQL query planner** and the **Redis cache layer** (redis‑v7.2.1).

---

## 4. Bug Fixes (27 total)
- **#NDB-842** – Resolved intermittent 502 errors on the `/api/v1/tickets/search` endpoint (fixed by adding a retry wrapper).  
- **#NDB-867** – Corrected timezone conversion for agents in GMT+5:30 (Kochi) – issue reported by **Mohan Pillai** (Support Lead).  
- **#NDB-891** – Fixed UI truncation of long customer names on the mobile app (Android 12, iOS 16).  
- **#NDB-903** – Addressed memory leak in the **Email Ingestor** service (leak reduced from 150 MB to < 30 MB).  
- **#NDB-918** – Updated OAuth token refresh logic for Microsoft Teams integration (expires after 1 hour bug).  

*(Full list attached in `release/5.1/bug_fixes.xlsx`.)*

---

## 5. Known Issues
| Issue ID | Summary | Work‑around | ETA |
|----------|---------|------------|-----|
| **#NDB-945** | Slack Bot v2 does not display ticket priority on iOS devices. | Use the web client for priority view. | **v5.2** (mid‑Jan 2027) |
| **#NDB-952** | AI‑Assist suggestions occasionally show blank text for tickets with attachments. | Disable AI‑Assist for attachment‑heavy tickets. | **v5.1.1** (early Feb 2027) |

All known issues are tracked in **Jira** under the `NimbusDesk Release 5.1` epic.

---

## 6. Deployment & Roll‑out Plan
| Phase | Date | Environment | Owner |
|-------|------|-------------|-------|
| **Canary** | 2026‑12‑16 08:00 IST | 5% of customers (US‑East) | Deepa Varghese |
| **Full‑Prod** | 2026‑12‑18 22:00 IST | All tenants | Deepa Varghese |
| **Post‑Deploy Monitoring** | 2026‑12‑19 – 2026‑12‑22 | N/A | Rohit Kumar (QA) |

All deployments use our **Blue‑Green Kubernetes** strategy with automated health‑checks (`/healthz` endpoint) and a 30‑minute rollback window.

---

## 7. Contacts & Support
- **Product Owner:** Anjali Menon – anjali.m@nimbusdesk.com  
- **Engineering Lead:** Sandeep Nair – sandeep.n@nimbusdesk.com  
- **Customer Success Lead:** Priya Thomas – priya.t@nimbusdesk.com  

Please direct any post‑release issues to the **#release‑5‑1** channel in Slack.  

---  

*Prepared on 2026‑12‑14. Confidential – internal use only.*