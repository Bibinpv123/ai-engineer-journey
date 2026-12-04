# NimbusDesk – Audit Log Policy  
*Internal Document – Version 1.2*  
**Effective Date:** 01 Jan 2024  
**Prepared by:** Anjali Menon, Head of Security  
**Approved by:** Rohit Kumar, DevOps Lead  

---

## 1. Purpose  

Audit logs provide a tamper‑evident record of all privileged and user actions within the NimbusDesk platform. This document defines the collection, storage, access, and retention of these logs to support security monitoring, forensic investigations, and compliance with ISO 27001 and the Indian IT Act (2022 amendment).

---

## 2. Scope  

- All micro‑services hosted on AWS (us‑east‑1) and the on‑premise PostgreSQL cluster in Kochi.  
- Front‑end UI, API gateway, admin console, and background workers.  
- Personnel: Engineers, Support agents, Third‑party integrations, and Automated scripts.

---

## 3. Log Types & Volume  

| Log Category | Example Events | Avg. Daily Volume | Retention |
|--------------|----------------|-------------------|-----------|
| Authentication | Login, MFA success/failure | 1.2 M entries | 365 days |
| Configuration | Settings change, role assignment | 150 k entries | 730 days |
| Data Access | Ticket view, export, delete | 2.8 M entries | 365 days |
| System | Instance start/stop, scaling events | 80 k entries | 180 days |

*Projected storage*: ~12 TB per year (compressed JSON).  

---

## 4. Collection & Ingestion  

- **Agents:** `fluent-bit` (v1.9.8) on each EC2 instance, forwarding via TLS‑encrypted HTTP to the central **LogStream** cluster.  
- **Timestamp format:** ISO‑8601 with millisecond precision (e.g., `2024-08-15T14:32:07.123Z`).  
- **Correlation ID:** `X‑Nimbus‑Req‑Id` attached to every request; propagated across services.  

All logs are written to an immutable S3 bucket (`nimbusdesk-audit-logs-prod`) with Object Lock enabled (Compliance mode, 7 years).

---

## 5. Access Controls  

| Role | Permission | Review Frequency |
|------|------------|------------------|
| Security Analyst (e.g., Priya Thomas) | Read‑only query via Athena | Quarterly |
| Incident Response Lead (e.g., Aravind Pillai) | Full access + export | Annually |
| DevOps Engineer (e.g., Rohit Kumar) | Read‑only for system logs | Semi‑annually |

All access is granted via AWS IAM policies with MFA enforcement. Any deviation must be documented in a **Log Access Request (LAR)** ticket (e.g., LAR‑2024‑089).

---

## 6. Retention & Disposal  

- **365 days** for user‑action logs.  
- **730 days** for configuration & admin logs.  
- **7 years** for compliance‑required logs (ISO 27001 audit).  

Automated lifecycle rules delete objects past their retention window. Deletions generate a **tamper‑evidence event** stored in a separate immutable bucket (`nimbusdesk-audit-tamper`).

---

## 7. Monitoring & Alerts  

- **Anomaly detection:** CloudWatch metric `AuditLogErrorRate` > 0.5% triggers a PagerDuty incident (Severity P2).  
- **Retention breach:** Daily Lambda (`audit-retention-checker`) validates bucket lifecycles; any discrepancy raises an alert to the Security Team.

---

## 8. Incident Response  

1. **Identify** relevant log range (e.g., 2024‑09‑10T08:00–09:30Z).  
2. **Extract** via Athena query; export to encrypted EFS for analysis.  
3. **Preserve** extracted data using a case‑specific S3 bucket with Object Lock (30 days).  
4. **Report** findings in the post‑mortem (template ID IR‑2024‑LOG).

---

## 9. Review & Revision  

The audit log policy will be reviewed **annually** (next review: 01 Jan 2025) or upon any major architectural change (e.g., migration to a new data‑plane). Updates require sign‑off from the Head of Security and the CTO.

---  

*For questions, contact Anjali Menon (anjali.menon@NimbusDesk.com).*