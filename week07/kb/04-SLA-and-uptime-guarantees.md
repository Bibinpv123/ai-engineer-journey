# NimbusDesk – SLA & Uptime Guarantees  
**Internal Reference Document**  
*Version 1.2 – Effective 15 Oct 2024*  

---

## 1. Purpose  

This document defines the Service Level Agreement (SLA) and uptime guarantees that NimbusDesk’s operations team must uphold for all **Enterprise** and **Professional** tier customers. It is intended for **Product Management, Engineering, Support, and Finance** to ensure consistent delivery, monitoring, and remediation.

---

## 2. Scope  

- **Applicable Services:** NimbusDesk Cloud (ticketing, knowledge base, reporting APIs).  
- **Geography:** Global SaaS delivery from our primary data centre in **Kochi, Kerala (IDC‑Kochi‑01)** and secondary region **Singapore (IDC‑SG‑02)**.  
- **Customers Covered:** All contracts signed after **1 Jan 2023**; legacy contracts are grandfathered per Appendix A.

---

## 3. SLA Metrics  

| Metric | Target | Measurement Interval | Reporting Tool |
|--------|--------|----------------------|----------------|
| **Monthly Uptime Percentage (MUP)** | **≥ 99.9 %** | Calendar month | Grafana Dashboard (ID NGX‑U01) |
| **Incident Response Time** (Critical P1) | ≤ 15 minutes | From ticket creation to first response | PagerDuty (Service NX‑P1) |
| **Mean Time to Resolve (MTTR)** (Critical P1) | ≤ 2 hours | End‑to‑end resolution | ServiceNow (Project NDS‑SLA) |
| **Data Backup Success Rate** | 100 % (daily incremental, weekly full) | Daily/Weekly | Veeam Console (Job NX‑BK‑01) |

*All timestamps are recorded in **UTC**.*

---

## 4. Uptime Guarantee Details  

- **Monthly Uptime Percentage** is calculated as:  

  \[
  \text{MUP} = \left(1 - \frac{\text{Total minutes of downtime}}{43,200}\right) \times 100
  \]  

  *43,200 = minutes in a 30‑day month.*  

- **Scheduled Maintenance** windows are limited to **≤ 4 hours per month** and must be announced **48 hours** in advance via the Customer Portal.  

- **Unscheduled Downtime** exceeding **30 minutes** in a month triggers the credit clause (see § 5).

---

## 5. Service Credit Policy  

| Downtime (MUP) | Credit to Customer* |
|----------------|--------------------|
| 99.0 % – 99.8 % | 5 % of monthly recurring fee |
| 98.0 % – 98.9 % | 10 % |
| < 98.0 % | 20 % |

\*Credits are applied to the next billing cycle and are capped at **25 %** of the annual contract value.

---

## 6. Roles & Responsibilities  

| Role | Owner | Primary Responsibility |
|------|-------|------------------------|
| **SLA Owner** | *Rohit Menon* – VP of Product | Ensure SLA terms are reflected in contracts and updated annually. |
| **Reliability Engineer Lead** | *Anjali Nair* – Sr. Reliability Engineer | Monitor uptime metrics, lead post‑mortems, and drive remediation. |
| **Customer Success Manager** | *Karan Patel* – Senior CSM | Communicate maintenance notices and credit calculations to clients. |
| **Finance Ops** | *Leena Thomas* – Finance Manager | Process service credits and maintain audit trail. |

---

## 7. Review & Revision  

- Quarterly SLA performance reviews will be held on the **first Monday of each quarter**.  
- Any change to targets or credit formulas must be approved by **CTO Arjun Ramesh** and **Legal Counsel Meera Krishnan**.  

---

*Prepared by:*  
**Anjali Nair** – Sr. Reliability Engineer  
*Date:* 03 Dec 2026  

*For internal distribution only – do not disclose externally without authorization.*