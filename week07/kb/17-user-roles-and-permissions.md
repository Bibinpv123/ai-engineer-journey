# NimbusDesk – User Roles & Permissions  
*Internal Policy Document*  

**Version:** 3.2 – Effective **01 Nov 2024**  
**Prepared by:** Priya Nair (Product Manager)  
**Approved by:** Arun Menon (Head of Security)  

---  

## 1. Overview  
NimbusDesk’s multi‑tenant architecture requires a clear, enforceable permissions model to protect client data and maintain operational integrity. This document defines every system role, the associated permission set, and the process for assigning or revoking access.

---  

## 2. Role Definitions  

| Role ID | Role Name | Primary Users | Max Users per Org* |
|--------|------------|---------------|-------------------|
| 1 | **Super‑Admin** | NimbusDesk Executives, Security Team | 5 |
| 2 | **Org‑Admin** | Client IT Leads | 1 per tenant |
| 3 | **Agent** | Support staff | Unlimited |
| 4 | **Viewer** | Auditors, Compliance | Unlimited |
| 5 | **API‑Client** | Integrated third‑party apps | 10 per tenant |

\*Limit applies only to privileged roles (1‑2).  

### 2.1 Role Responsibilities  

- **Super‑Admin (1):** Full platform control – create/delete tenants, modify global settings, view all logs.  
- **Org‑Admin (2):** Manage agents, configure ticket workflows, access org‑level analytics.  
- **Agent (3):** Create, update, resolve tickets; view assigned customer data.  
- **Viewer (4): **Read‑only access to tickets, reports, and audit trails.  
- **API‑Client (5):** Token‑based access; limited to endpoints listed in **Section 3**.

---  

## 3. Permissions Matrix  

| Permission Code | Description | Assigned To |
|-----------------|-------------|-------------|
| 101 | Create Tenant | 1 |
| 102 | Delete Tenant | 1 |
| 201 | Manage Users (Org) | 1, 2 |
| 202 | Configure SLA Rules | 1, 2 |
| 301 | Open Ticket | 2, 3 |
| 302 | Edit Ticket | 2, 3 |
| 303 | Resolve Ticket | 2, 3 |
| 304 | Delete Ticket | 1 |
| 401 | View Audit Log | 1, 4 |
| 402 | Export Reports | 1, 2, 4 |
| 501 | Access `/api/v1/tickets/*` | 5 |
| 502 | Access `/api/v1/users/*` (read‑only) | 5 |

*Only the listed roles may invoke the corresponding API endpoints or UI actions.*  

---  

## 4. Assignment & Change Process  

1. **Request** – Submitted via the internal ticketing system (ND‑REQ‑ROLE‑2024‑**XXXX**).  
2. **Approval** – Org‑Admin approves for roles 2‑4; Super‑Admin approval required for roles 1 & 5.  
3. **Provisioning** – Automated script runs on **02 Nov 2024** onward, logging the change in the audit table (`role_change_log`).  
4. **Review** – Quarterly review (last Friday of each quarter) by the Security Team; any deviation > 5 % of allowed user caps triggers a remediation ticket.  

---  

## 5. Revocation & De‑provisioning  

- **Inactive accounts** (> 90 days no login) are auto‑suspended; a manual deletion must be approved by the Org‑Admin within 30 days.  
- **Termination** – HR sends a termination notice to the Security team (template **HR‑TERM‑2024**) which triggers immediate revocation of all tokens and passwords.  

---  

## 6. Contact  

- **Security Lead:** Arun Menon – `arun.menon@nimbusdesk.com`  
- **Product Ops:** Priya Nair – `priya.nair@nimbusdesk.com`  

*All staff must acknowledge reading this policy in the NimbusDesk Learning Portal by **15 Nov 2024**.*  