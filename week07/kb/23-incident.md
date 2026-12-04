# NimbusDesk – March 2024 Outage Post‑mortem  
**Document ID:** NDB‑PM‑2024‑03‑15  
**Prepared by:** Anjali Menon, Head of Platform Engineering  
**Date:** 15 March 2024  

---  

## 1. Executive Summary  
On **12 Mar 2024** a service‑disrupting incident impacted the NimbusDesk SaaS platform for **2 h 42 min** (02:15 – 04:57 IST). The outage affected **≈1,820 customers** (≈23 % of our active tenant base) and resulted in **3,450 delayed tickets**, breaching our SLA of 99.9 % uptime (actual uptime 97.2 %). Immediate remediation restored core services, and a series of corrective actions have been defined to prevent recurrence.

---  

## 2. Timeline  

| Time (IST) | Event | Owner |
|------------|-------|-------|
| 02:15 | Primary database **PostgreSQL‑01** entered a “deadlock” state; health‑check alerts triggered in PagerDuty. | Sanjay Patel (On‑call Engineer) |
| 02:18 | Automated failover to **PostgreSQL‑02** failed due to missing replication slot. | Rohit Kumar (SRE Lead) |
| 02:24 | Incident escalated to Platform Engineering; communication channel opened in Slack #incident‑mar‑2024. | Anjali Menon |
| 02:45 | Traffic throttling applied at the API gateway to protect downstream services. | Lakshmi Nair (Product Ops) |
| 03:30 | Manual promotion of replica completed; DB cluster back online. | Sanjay Patel |
| 04:10 | Application servers restarted to clear cached connection pools. | Rohit Kumar |
| 04:57 | All health checks green; customer‑facing portals fully functional. | Anjali Menon |

---  

## 3. Impact  

| Metric | Value |
|--------|-------|
| Customers impacted | **1,820** (≈23 % of active tenants) |
| Tickets delayed | **3,450** (average 1.9 min per ticket) |
| SLA breach | **2.7 %** below target |
| Revenue impact (estimated) | **₹4.2 Lakh** (based on prorated subscription loss) |
| Support tickets opened | **112** (majority “service unavailable”) |

---  

## 4. Root Cause  

1. **Replication Slot Misconfiguration** – a schema migration on 08 Mar 2024 unintentionally dropped the replication slot used by the standby instance.  
2. **Failover Script Bug** – the automation script assumed the slot existed and aborted the failover without a fallback path.  
3. **Insufficient Monitoring** – the deadlock detection alert did not include replication lag metrics, delaying awareness of the secondary’s inability to catch up.

---  

## 5. Mitigation & Recovery  

* **Manual promotion** of the replica after fixing the slot.  
* **API‑gateway throttling** to avoid cascading failures.  
* **Customer communication** via status page and email at 02:35 IST and resolution notice at 05:10 IST.

---  

## 6. Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| Rohit Kumar | Refactor failover script to include a “slot‑absent” contingency and automated recreation. | 30 Mar 2024 |
| Anjali Menon | Add replication‑lag health checks to PagerDuty alerts. | 15 Apr 2024 |
| Lakshmi Nair | Update incident communication playbook to include pre‑written templates for DB‑related outages. | 01 May 2024 |
| Sanjay Patel | Conduct a post‑mortem review of the 08 Mar migration and enforce a “schema‑change freeze” until replication health is verified. | 22 Mar 2024 |
| QA Team | Introduce chaos‑engineering tests for replica promotion failures. | 31 May 2024 |

---  

## 7. Conclusion  

The March outage was a **preventable** chain of configuration drift and automation gaps. By tightening our replication monitoring, improving failover resilience, and formalising communication protocols, we aim to restore confidence and maintain our **99.9 %** uptime SLA moving forward. All teams are expected to complete the assigned action items and report progress in the next weekly Ops sync.  