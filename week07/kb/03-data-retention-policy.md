# NimbusDesk – Data Retention Policy  
**Effective Date:** 1 January 2024 | **Next Review:** 1 July 2025  

---  

## 1. Purpose  
The purpose of this policy is to define how long NimbusDesk retains customer‑support data, system logs, and internal records, ensuring compliance with Indian data‑privacy regulations (IT Act 2000, GDPR where applicable) while supporting operational needs.

## 2. Scope  
Applies to all data processed by NimbusDesk SaaS platforms, including:  

- Ticketing information (messages, attachments)  
- User account & authentication logs  
- System performance & error logs  
- Audit trails & compliance reports  
- Marketing & analytics data  

The policy covers data stored on our primary data centre in Kochi and any secondary cloud regions (AWS ap‑south‑1, Azure Central India).

## 3. Retention Schedule  

| Data Category | Retention Period | Reason | Deletion Method |
|---------------|------------------|--------|-----------------|
| **Customer tickets** (including attachments) | **2 years** from ticket closure | Service quality & dispute resolution | Secure erase via automated script |
| **User account data** (profile, preferences) | **5 years** after account deletion | Legal obligations & billing | Encrypted wipe |
| **Authentication logs** | **90 days** | Security monitoring | Log rotation & shredding |
| **System & error logs** | **180 days** | Performance tuning | Compression + deletion |
| **Audit & compliance reports** | **7 years** | Regulatory audit | Archival in immutable storage |
| **Marketing analytics** (aggregated, no PII) | **12 months** | Product improvement | Anonymisation then purge |

*Any data subject to a legal hold overrides the above schedule.*

## 4. Deletion Process  
1. **Automated Scheduler** (built by the Engineering team, release v3.2 – 15 Mar 2023) flags records reaching expiry.  
2. **Verification** by the Data‑Ops team (lead: *Rohit Nair*) runs a pre‑deletion audit report.  
3. **Secure Deletion** is executed using AES‑256 encrypted shredding; confirmation logs are stored for 30 days.  

## 5. Roles & Responsibilities  

| Role | Responsibility |
|------|----------------|
| **Head of Compliance – Riya Menon** | Policy governance, legal holds, liaison with regulators. |
| **CTO – Arun Thomas** | Ensure technical controls meet retention timelines; approve system changes. |
| **Data‑Ops Lead – Rohit Nair** | Operational execution of deletions, audit reporting. |
| **Customer Success Manager – Priya Kumar** | Communicate retention details to clients on request. |

All employees must complete the “Data Handling & Retention” e‑learning module by **31 March 2024**.

## 6. Review & Amendments  
The policy is reviewed bi‑annually by the Compliance Committee. Amendments require sign‑off from the Head of Compliance and the CTO and will be circulated company‑wide via the internal portal.

## 7. Contact  
For questions or a data‑hold request, contact **privacy@nimbusdesk.in** or call extension **4021** (Riya Menon).  

---  

*Adherence to this policy protects our customers, our brand, and ensures NimbusDesk remains a trusted help‑desk provider.*