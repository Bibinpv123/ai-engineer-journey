## NimbusDesk – Internal Guide  
### Email Channel Setup (Helpdesk SaaS)

**Document ID:** ND‑OPS‑EML‑2024‑03  
**Version:** 1.2  
**Effective Date:** 2024‑11‑01  
**Prepared by:** Anita Thomas, Operations Manager  
**Approved by:** Rajesh Menon, Product Lead  

---  

### 1. Overview  
The email channel is the primary inbound ticket source for our customers. This document outlines the end‑to‑end configuration of the **SMTP/IMAP** pipeline, routing rules, and monitoring for the production environment (Kochi data centre). All steps must be completed before the **Q4 2024 release** (target go‑live: 2024‑12‑15).

### 2. Prerequisites  

| Item | Specification | Owner | Due |
|------|----------------|-------|-----|
| Dedicated MX record | `mail.nimbusdesk.com` (TTL 300) | DNS Team | 2024‑10‑20 |
| SSL Certificate | SAN includes `mail.nimbusdesk.com` (RSA‑2048) | Security Ops | 2024‑10‑15 |
| Service Account | `support@NimbusDesk.com` (password rotated every 90 days) | IT Infra | 2024‑10‑18 |
| IMAP Quota | 5 GB per mailbox | Storage Admin | 2024‑10‑19 |
| SPF/DKIM/DMARC | `v=spf1 include:_spf.google.com ~all` etc. | Email Security | 2024‑10‑22 |

### 3. Configuration Steps  

1. **Create the inbound mailbox**  
   - Use Google Workspace admin console → Users → `support@NimbusDesk.com`.  
   - Enable **IMAP** (port **993**, TLS).  

2. **Configure NimbusDesk inbound email connector** (found under *Admin → Channels → Email*)  
   - Server: `imap.mail.google.com`  
   - Port: **993** (TLS)  
   - Username: `support@NimbusDesk.com`  
   - Password: *Secure Vault reference* `vault://email/support_pwd`  

3. **Set up outbound SMTP for notifications**  
   - Server: `smtp.gmail.com`  
   - Port: **587** (STARTTLS)  
   - Authentication: same service account.  

4. **Define routing rules** (via *Automation → Rules*)  
   - **Rule 001** – Subject contains “Urgent” → Priority **P1**, SLA **2 h**.  
   - **Rule 002** – From `*@partner.com` → Tag **Partner**, SLA **4 h**.  
   - **Rule 003** – No subject → Auto‑reply “Ticket received, we’ll respond within 24 h”.  

5. **Enable DKIM signing** for outbound messages (selector `nimbus2024`).  

6. **Set up monitoring** in **Prometheus**:  
   - Metric `nimbus_email_ingress_total` must stay > 99.5 % success rate.  
   - Alert on latency > 2 s (threshold: 5‑minute rolling window).  

### 4. Testing  

| Test | Expected Result | Owner | Completion |
|------|----------------|-------|------------|
| IMAP connectivity | 200 OK via `openssl s_client -connect imap.mail.google.com:993` | QA Lead – Priya Nair | 2024‑11‑10 |
| End‑to‑end ticket creation | Ticket ID appears in UI within 3 s | QA | 2024‑11‑12 |
| Outbound notification | Email received with correct DKIM header | Email Security | 2024‑11‑13 |

### 5. Rollout Plan  

| Phase | Date | Activity |
|-------|------|----------|
| Pilot (internal) | 2024‑11‑15 → 2024‑11‑22 | 20 staff accounts |
| Beta (selected customers) | 2024‑12‑01 → 2024‑12‑07 | 5 enterprise clients |
| Full Production | 2024‑12‑15 | Global launch |

### 6. Contacts  

- **Operations Manager:** Anita Thomas – anita.thomas@NimbusDesk.com  
- **Product Lead:** Rajesh Menon – rajesh.menon@NimbusDesk.com  
- **Email Security Lead:** Deepak Rao – deepak.rao@NimbusDesk.com  

---  

*Document history:*  
- **v1.0** – 2024‑09‑30 (Initial draft)  
- **v1.1** – 2024‑10‑25 (Added DKIM & monitoring)  
- **v1.2** – 2024‑10‑31 (Final review, SLA updates)  