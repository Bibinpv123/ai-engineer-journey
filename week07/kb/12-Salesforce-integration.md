# NimbusDesk – Salesforce Integration Brief  
**Prepared by:** Priya Nair – Product Manager  
**Date:** 3 December 2026  

---  

## 1. Overview  
NimbusDesk aims to launch a native **Salesforce (SF) integration** for its Helpdesk SaaS platform. The integration will enable our customers in the APAC region to sync tickets, contacts, and account data directly with Salesforce Cloud, reducing manual entry and improving SLA reporting.

## 2. Business Objectives  
| # | Objective | KPI (Target) |
|---|-----------|--------------|
| 1 | Increase enterprise ARR by **15%** YoY in Q1‑2027 | $1.2 M incremental revenue |
| 2 | Reduce ticket‑to‑resolution time for Salesforce‑linked tickets by **20%** | Avg. 4.8 h (down from 6 h) |
| 3 | Achieve **95%** successful data sync rate | <5% sync failures per month |

## 3. Timeline & Milestones  

| Milestone | Date | Owner |
|-----------|------|-------|
| Requirement sign‑off (incl. SF‑API v55) | 15 Jan 2027 | Priya Nair |
| Architecture & security review | 28 Feb 2027 | Ravi Kumar (Eng Lead) |
| Development Sprint 1 (OAuth, token mgmt) | 1‑Mar – 31‑Mar 2027 | Anjali Menon (PM) |
| Development Sprint 2 (Ticket ↔ Case mapping) | 1‑Apr – 30‑Apr 2027 | Ravi Kumar |
| Beta release to 5 pilot customers | 15 May 2027 | Customer Success Team |
| Full production rollout | 1 Jun 2027 | All teams |

## 4. Technical Details  

- **Authentication:** OAuth 2.0 JWT Bearer Flow using a connected app (client ID: `ND-SF-2027`). Refresh token rotation every 30 days.  
- **Data Mapping:** NimbusDesk `Ticket` ↔ Salesforce `Case`; `Contact` ↔ `Contact`; `Account` ↔ `Account`. Custom field `ND_Ticket_ID__c` stores the NimbusDesk ticket UUID.  
- **API Limits:** Salesforce Enterprise Edition (10,000 calls per 24 h). NimbusDesk will batch updates (max 200 records per call) to stay under **80%** of the limit.  
- **Error Handling:** Exponential back‑off (base = 2 s, max = 5 min). Failed syncs logged to CloudWatch and escalated via PagerDuty (service: `ND‑SF‑Sync`).  

## 5. Budget & Resources  

- **Development:** 1 senior backend engineer (₹ 2,40,000/mo), 1 junior engineer (₹ 1,20,000/mo) → **₹ 10.8 L** for 6 months.  
- **Licensing:** Salesforce Connected App – no extra cost; additional **$5,000** for API usage monitoring tool (New Relic).  
- **Contingency:** 10% → **₹ 1.1 L**.  

**Total Estimated Cost:** **₹ 12 L** (≈ $150,000).  

## 6. Risks & Mitigations  

| Risk | Impact | Mitigation |
|------|--------|------------|
| API throttling during peak ticket volume | High | Implement adaptive batching; monitor real‑time call count via SF limits API. |
| Data privacy (GDPR/Indian PDPA) | Medium | Encrypt all outbound payloads; use Salesforce Shield for field‑level encryption. |
| Customer adoption lag | Low | Offer 30‑day free trial and dedicated onboarding webinars (Jan 2027). |

## 7. Action Items (Next 2 Weeks)  

1. **Finalize data schema** – Anjali Menon (by 8 Jan).  
2. **Create Salesforce Connected App** – John Doe (Salesforce Partner, `salesforce.com`) (by 12 Jan).  
3. **Update security checklist** – Ravi Kumar (by 14 Jan).  

---  

*Prepared for internal circulation only.*