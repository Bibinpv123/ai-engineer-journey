# NimbusDesk – Internal Briefing  
**Topic:** Custom Domains Feature  
**Date:** 3 December 2026  
**Prepared by:** Priya Menon, Product Lead – Platform Services  

---  

## 1. Objective  
Enable enterprise customers to map their own domain (e.g., support.mycompany.com) to the NimbusDesk portal. This is expected to:

| Metric | Current | Target (Q3 2027) |
|--------|---------|-----------------|
| Adoption rate | 12 % of Enterprise tier | 45 % |
| Net‑Revenue Retention (NRR) | 108 % | 115 % |
| Churn reduction | 3.2 % YoY | ≤ 1.8 % YoY |

## 2. Scope & Limitations  
* **Supported Tiers:** Enterprise and Business Plus (≈ 1,200 accounts).  
* **Maximum Domains per Account:** 5 (primary + up to 4 aliases).  
* **SSL:** Automatic issuance via Let’s Encrypt (90‑day certs) – renewal handled by our background workers.  
* **Exclusions:** Sub‑sub‑domains (e.g., api.support.mycompany.com) are not covered in this release.

## 3. Implementation Timeline  

| Milestone | Owner | Target Completion |
|-----------|-------|-------------------|
| Architecture review & security audit | Rajesh Iyer, Security Lead | 15 Jan 2027 |
| DNS verification service prototype | DevOps (Amit Kumar) | 28 Feb 2027 |
| API design & documentation | Priya Menon | 12 Mar 2027 |
| Front‑end UI for domain onboarding (React) | UI Team (Sneha Thomas) | 30 Apr 2027 |
| Beta rollout to 50 pilot customers | Customer Success (Anil George) | 15 Jun 2027 |
| Full production launch | Release Engineering (Vikram Nair) | **15 Sep 2027** |
| Post‑launch monitoring & SLA update | Ops (Latha Rao) | 30 Sep 2027 |

## 4. Technical Highlights  

* **Domain Verification:** CNAME or TXT record check via our newly built `domain‑verify` micro‑service (Docker image `nimbusdesk/domain‑verify:2.4.1`).  
* **Routing:** Updated Nginx ingress to use `$host` as a key, with a fallback to `nimbusdesk.com`.  
* **Rate Limits:** 20 verification attempts per hour per account to mitigate abuse.  
* **Logging:** All DNS lookup events are streamed to Splunk (index `custom_domains`).

## 5. Risks & Mitigations  

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| DNS propagation delays causing downtime | Medium | High (customer support impact) | Display “Verification pending” banner; auto‑retry every 15 min. |
| SSL renewal failures | Low | Medium | Implement watchdog that alerts on renewal errors (Slack channel #ops‑certs). |
| Mis‑configuration leading to domain hijacking | Low | Critical | Enforce two‑factor verification for domain ownership changes. |

## 6. Action Items (Next 2 Weeks)

1. **Security audit** – Rajesh to deliver findings by **15 Jan 2027**.  
2. **Finalize API spec** – Priya to circulate draft to engineering by **10 Jan 2027**.  
3. **Update knowledge base** – Documentation team (Meena Koshy) to draft “Custom Domain Setup” guide; target **22 Jan 2027**.  

---  

*Prepared for internal circulation only. Please direct questions to Priya Menon (pm‑platform@nimbusdesk.com).*