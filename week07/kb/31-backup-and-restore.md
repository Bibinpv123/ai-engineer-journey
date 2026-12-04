# NimbusDesk – Backup & Restore Policy  
**Effective Date:** 2024‑10‑01 | **Revision:** 2024‑12‑01  
**Prepared by:** Priya Menon, Backup Engineer  
**Approved by:** Anil Kumar, Head of Infrastructure  

---

## 1. Purpose  
Define a consistent, auditable process for backing up all production data and restoring services within defined Recovery Point Objectives (RPO) and Recovery Time Objectives (RTO).

## 2. Scope  
Covers all NimbusDesk SaaS components hosted in the Kochi data centre (AWS us‑west‑2) and the on‑premises logging cluster:

| Asset | Data Size (TB) | Criticality |
|------|----------------|------------|
| Primary PostgreSQL DB | 6.2 | Critical |
| Redis Cache Snapshots | 0.9 | High |
| ElasticSearch Indices | 2.4 | High |
| Application Logs (S3) | 10.0 | Medium |
| Configuration Repo (Git) | 0.05 | Low |

## 3. Backup Schedule & Retention  

| Frequency | Type | Target | Retention |
|-----------|------|--------|-----------|
| Every **4 hours** (incremental) | DB & Cache | S3‑Standard‑IA (us‑west‑2) | 30 days |
| Daily at 02:00 UTC (full) | DB, ES, Logs | S3‑Glacier Deep Archive | 90 days |
| Weekly (Sun 03:00 UTC) | Full VM snapshot | EBS Snapshots | 180 days |
| Monthly (1st of month) | Off‑site copy | Azure Blob (East US) | 1 year |

All backups are encrypted with KMS key **alias/nimbus‑backup‑key** (rotation every 90 days).

## 4. Restore Procedure  

| Step | Action | Owner | SLA |
|------|--------|-------|-----|
| 1 | Verify backup integrity via checksum (SHA‑256) | Priya Menon | ≤ 15 min |
| 2 | Initiate restore from latest valid backup using AWS DMS or custom script | On‑call Engineer (rotating) | ≤ 30 min |
| 3 | Validate service health (API latency < 200 ms, error rate < 0.5 %) | QA Lead – Rajesh Iyer | ≤ 45 min |
| 4 | Communicate status to Incident Management (ServiceNow) | Incident Manager | ≤ 10 min |

**RPO:** 2 hours (no data loss beyond last incremental).  
**RTO:** 1 hour (full service restoration).

## 5. Roles & Responsibilities  

- **Anil Kumar** – Overall policy ownership, annual review.  
- **Priya Menon** – Daily backup verification, script maintenance.  
- **Rajesh Iyer** – Security compliance, encryption key audit.  
- **On‑call Engineer** – Execute restores per SOP, log actions in ticket #ND‑BR‑2024‑**XXXX**.

## 6. Monitoring & Alerts  

- CloudWatch metric **BackupJobSuccess** must stay > 99.5 % monthly.  
- SNS alarm to **infra‑alerts@nimbusdesk.com** on failure > 3 consecutive jobs.  
- Quarterly drill (last performed 2024‑09‑15) with a “single‑zone outage” scenario; success rate 100 %.

## 7. Compliance  

Meets ISO 27001 Annex A.12.3 and GDPR “right to erasure” by enabling point‑in‑time restores and secure deletion of expired backups.

---

*Document stored in Confluence: **ND-OPS‑001**. For questions, contact priya.m@nimbusdesk.com.*