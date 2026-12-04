# NimbusDesk  
**Internal Security Notice – Two‑Factor Authentication (2FA)**  
*Version 1.2 – 03 Dec 2026*

---

## 1. Purpose  
To mitigate credential‑theft risk and comply with the upcoming **ISO 27001:2025** controls, NimbusDesk will enforce mandatory two‑factor authentication for all internal and customer‑facing services.

## 2. Scope  
- **All** NimbusDesk employees (≈ 5,200 users)  
- Contractors with access to the **Production**, **Staging**, or **Support** environments  
- External partners using the **Partner Portal** (≈ 1,150 accounts)  

*Excludes* service‑account credentials that are managed via vault‑only access.

## 3. Policy Highlights  

| Item | Requirement | Target |
|------|-------------|--------|
| 2FA Methods | SMS OTP, TOTP (Google/Authy), or FIDO2 hardware token | 100 % adoption |
| Enrollment Deadline | 30 Sept 2024 for existing accounts; new hires must enroll on day‑one | — |
| Authentication Frequency | Prompt on every login from a new device or IP outside the **Kochi** subnet (10.0.0.0/16) | — |
| Recovery | Approved HR request + manager sign‑off; logged in **SecOps Tracker** (Ticket #ND‑SEC‑2024‑001) | — |

## 4. Implementation Timeline  

| Date | Milestone | Owner |
|------|-----------|-------|
| **01 Sep 2024** | Launch communication campaign (email, Slack, Town Hall) | Priya Menon, CISO |
| **15 Sep 2024** | Begin phased rollout – Engineering & Product (≈ 1,300 users) | Rajesh Kumar, Head of Product |
| **30 Sep 2024** | Mandatory enrollment cut‑off for existing accounts | Anjali Thomas, IT Ops Manager |
| **01 Jan 2025** | Full rollout to Support & Sales (≈ 2,400 users) | Support Lead – Sameer Pillai |
| **31 Mar 2025** | 95 % compliance audit & remediation of outliers | Compliance Team – Meera Iyer |
| **01 Apr 2025** | Continuous enforcement – quarterly review | Security Governance Board |

## 5. Roles & Responsibilities  

- **CISO (Priya Menon)** – Approve methods, monitor compliance dashboard.  
- **IT Operations (Anjali Thomas)** – Configure MFA providers (Azure AD, Duo), handle exceptions.  
- **HR** – Ensure new hires complete 2FA enrollment during onboarding.  
- **Line Managers** – Verify team compliance before performance reviews.  

## 6. Monitoring & Reporting  

- Real‑time compliance visualised on the **NimbusSec Dashboard** (target ≥ 95 % active 2FA).  
- Monthly report emailed to the **Executive Steering Committee** (last report: 28 Feb 2025, 96 % compliance).  
- Any failure to authenticate will generate a **Security Event** (SE‑2FA‑001) logged in **Splunk**.

## 7. Exceptions  

Requests for exemption must be submitted via **ServiceNow** (Form ND‑2FA‑EXC) and approved by the **Security Governance Board**. Exceptions are limited to legacy integrations that cannot support modern 2FA and must be decommissioned by **31 Dec 2025**.

---

*Prepared by:*  
Anjali Thomas – IT Operations Manager  
*Approved by:*  
Priya Menon – Chief Information Security Officer  

---  