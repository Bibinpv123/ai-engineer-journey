# NimbusDesk – Internal Compliance Brief  
**Subject:** GDPR & Indian DPDP (Data Protection Deputy Protection) Alignment  
**Prepared by:** Priya Nair, Data Protection Officer (DPO)  
**Date:** 25 May 2024  

---  

## 1. Why This Matters  

- **GDPR** (Regulation (EU) 2016/679) applies to any EU‑resident data we process, regardless of where our servers sit.  
- **DPDP Act 2023** (effective 1 July 2025) introduces a parallel regime for Indian personal data, with a focus on *localisation* and *accountability*.  

Non‑compliance can trigger fines up to **€20 M** or **4 % of global turnover** (whichever is higher) under GDPR, and up to **₹15 crore** under DPDP.

---  

## 2. GDPR Compliance Checklist (as of 25 May 2024)

| # | Requirement | Current Status | Owner | Due |
|---|-------------|----------------|-------|-----|
| 1 | Record of Processing Activities (ROPA) for all 12 SaaS modules | Draft completed, pending legal sign‑off | Priya Nair (DPO) | **30 Jun 2024** |
| 2 | Data Protection Impact Assessments (DPIA) for high‑risk processing (e.g., ticket‑content analytics) | 3 of 5 completed | Rajesh Kumar (CTO) | **15 Jul 2024** |
| 3 | Update Privacy Notices – include lawful basis, data‑subject rights, and data‑transfer mechanisms (Standard Contractual Clauses) | Revised templates ready | Arjun Menon (CFO) | **01 Aug 2024** |
| 4 | Implement “Right to Erasure” workflow (max 30 days) in the ticket‑closure pipeline | Prototype in staging | Engineering Team | **31 Aug 2024** |
| 5 | appoint EU Representative (based in Dublin) | Contract signed with **EurLex Ltd.** | Priya Nair | **01 Sep 2024** |

## 3. DPDP (India) Alignment  

| # | Requirement | Current Status | Owner | Due |
|---|-------------|----------------|-------|-----|
| 1 | **Data localisation** – Store Indian resident data on servers in Kerala (currently on AWS‑ap‑south‑1) | Fully compliant | Rajesh Kumar | **Ongoing** |
| 2 | **Data Protection Officer (DPO) registration** with the Data Protection Board | Submitted 10 Apr 2024, acknowledgment pending | Priya Nair | **15 Sep 2024** |
| 3 | **Consent Management** – Obtain explicit consent for marketing communications (opt‑in via double‑click) | UI updated on 02 May 2024 | Product Team | **01 Jun 2024** |
| 4 | **Breach Notification** – 72‑hour reporting to the Board and affected users | Incident‑response playbook revised | Security Lead (Amit Varma) | **30 Jun 2024** |
| 5 | **Data‑Processing Agreements (DPAs)** with all 27 third‑party vendors (including Twilio, SendGrid) | 19 DPAs signed, 8 pending | Arjun Menon | **31 Oct 2024** |

---  

## 4. Immediate Action Items  

1. **Finalize DPIAs** for the remaining two modules (AI‑suggested replies & analytics) – **Rajesh**.  
2. **Run a mock GDPR data‑subject request** to validate the 30‑day erasure workflow – **Engineering**.  
3. **Complete DPA sign‑offs** with the outstanding vendors – **Arjun**.  
4. **Submit DPO registration proof** to the Board and circulate the registration certificate – **Priya**.  

---  

## 5. Reporting & Review  

- **Quarterly Compliance Dashboard** will be circulated every 15 th of the month.  
- Next review meeting: **10 July 2024** (Agenda: GDPR DPIA progress, DPDP DPA status).  

---  

**For questions or clarification, contact:**  
- Priya Nair – DPO (priyaa@nimbusdesk.in)  
- Arjun Menon – CFO (arjunm@nimbusdesk.in)  

*Prepared for internal distribution only.*  