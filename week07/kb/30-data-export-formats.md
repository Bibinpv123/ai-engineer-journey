## NimbusDesk – Internal Memorandum  
**Subject:** Data Export Formats – Current State & Road‑Map  
**Date:** 3 December 2026  
**Prepared by:** Priya Menon, Product Manager – Reporting & Analytics  

---  

### 1. Overview  
Our help‑desk platform processes **≈ 2 TB of ticket data per month** across all tiers. Clients repeatedly request bulk export capabilities for reporting, migration, and compliance. This memo outlines the **existing export formats**, identifies gaps, and presents a **phase‑wise rollout** of new options, targeting a **95 % satisfaction score** in the next NPS survey (Q2 2025).

### 2. Current Export Formats (as of 30 Nov 2026)  

| Format | Scope | Max Rows per Export | Typical Use‑Case | Usage % |
|--------|-------|--------------------|------------------|---------|
| CSV (UTF‑8) | Tickets, Users, SLA logs | 500 k | Quick ad‑hoc analysis | 62 % |
| XLSX (Office 365) | Tickets, Satisfaction surveys | 250 k | Finance & HR reporting | 18 % |
| JSON (newline‑delimited) | Full ticket objects, Attachments meta | Unlimited (streaming) | API ingestion, data lake | 12 % |
| PDF (single ticket) | Ticket view, audit trail | 1 per request | Legal hold | 5 % |
| XML (custom schema) | Legacy integrations | 100 k | Older ERP systems | 3 % |

**Key observation:** 80 % of high‑volume customers (≥ 10 k tickets/mo) request **CSV** or **JSON**, while **XLSX** remains essential for finance teams. The **PDF** and **XML** formats have low adoption but are retained for compliance contracts signed before 2023.

### 3. Proposed Additions (Q1 2025 – Q3 2025)

| New Format | Rationale | Target Release |
|------------|-----------|----------------|
| **Parquet** (columnar, compressed) | Reduces export size by ~ 70 % for large datasets; aligns with our upcoming Snowflake connector. | 15 Feb 2025 |
| **Compressed CSV (ZIP)** | Improves download times for > 1 M rows; already requested by 27 % of enterprise accounts. | 01 Mar 2025 |
| **Encrypted JSON (AES‑256)** | Meets GDPR‑II and ISO‑27001 audit requirements for sensitive ticket fields. | 30 Apr 2025 |
| **Multi‑sheet XLSX** (tickets + attachments summary) | Reduces manual merging for audit teams; requested by top‑5 clients (e.g., **Astra Telecom**, **FinEdge Ltd.**). | 15 Jun 2025 |

### 4. Implementation Timeline  

| Milestone | Owner | Deadline |
|-----------|-------|----------|
| Final schema definition for Parquet & Encrypted JSON | Arjun Thomas, Engineering Lead | 31 Jan 2025 |
| Front‑end UI mock‑ups (Export Wizard) | Latha Rao, UX Lead | 15 Feb 2025 |
| Backend API extensions (v2.3) | DevOps Squad (8 engineers) | 28 Feb 2025 |
| QA & Security testing (incl. penetration) | QA Team (5 QA, 2 SecOps) | 20 Mar 2025 |
| Beta rollout to 12 pilot accounts | Customer Success (Kumar Nair) | 01 Apr 2025 |
| Full production release | Release Management | 15 Jun 2025 |

### 5. Success Metrics  

* **Export success rate** ≥ 99.5 % (measured via API logs).  
* **Average download size** ↓ 45 % for exports > 1 M rows (Parquet & ZIP).  
* **Compliance audit pass** for encrypted exports by Q4 2025.  
* **NPS impact**: +3 points on the “Data Export” question in the next survey.

### 6. Action Items  

1. **Engineering:** Begin schema work on 02 Dec 2026 – allocate 2 FTEs.  
2. **Product:** Validate pilot client list by 10 Dec 2026.  
3. **Legal:** Draft updated Data‑Export SLA clause – due 20 Dec 2026.  

---  

*Please circulate this document to all relevant stakeholders and update the project board accordingly.*  