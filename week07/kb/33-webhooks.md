# NimbusDesk – Internal Webhooks Guide  
*Version 2.3 – Updated 2024‑11‑01*  

---  

## 1. Overview  
Webhooks enable NimbusDesk tenants to receive real‑time HTTP callbacks for ticket events (creation, status change, comment, SLA breach, etc.). They replace polling, reduce latency by **up to 85 %**, and lower API‑call volume by an estimated **1.2 M requests/month** across all customers.

## 2. Core Parameters  

| Parameter | Value | Notes |
|-----------|-------|-------|
| Max webhooks per tenant | **100** | Configurable per plan (Enterprise: 200) |
| Payload size limit | **2 MB** (gzip‑compressed) | Larger payloads return **413** |
| Supported HTTP methods | `POST` only | Must include `Content-Type: application/json` |
| Retry policy | 5 attempts (1 s, 5 s, 15 s, 60 s, 300 s) | After final failure, event is dropped and logged |
| Signature header | `X-Nimbus-Signature` (HMAC‑SHA256) | Secret key per webhook URL |

## 3. Use‑Case Highlights  

| Use‑Case | Trigger | Typical Consumer |
|----------|---------|------------------|
| Auto‑escalation in Slack | `ticket.status_changed` to **Escalated** | `#support‑alerts` channel |
| CRM sync (Zoho) | `ticket.closed` | Customer record update |
| Billing adjustments | `ticket.priority_changed` to **Critical** | Billing micro‑service |
| NPS survey dispatch | `ticket.resolved` (after 48 h) | SurveyMonkey API |

## 4. Implementation Steps  

1. **Design the endpoint** – Must return **2xx** within **2 seconds**.  
2. **Register the webhook** – Via Admin UI → *Integrations → Webhooks* or API `POST /v1/webhooks`.  
3. **Set secret** – Auto‑generated 32‑char secret; store securely (e.g., Vault).  
4. **Enable events** – Select from the 12 supported events; default is `ticket.created`.  
5. **Test** – Use the “Send Test” button (payload ID `test‑2024‑11‑01`).  

> **Tip:** Priya Menon (Product Lead) recommends enabling `X‑Nimbus‑Delivery‑Id` for idempotent handling.

## 5. Security & Compliance  

* All webhook traffic must use TLS 1.2+; internal firewall blocks plain‑HTTP.  
* Rate‑limit per endpoint: **10 req/s** (burst 20).  
* GDPR‑compliant data masking for `customer.email` when `privacy_mode=true`.  

## 6. Monitoring & Alerting  

- **Dashboard** (Grafana) → `nimbus.webhooks.latency_ms` (p95 < 350 ms).  
- **Alert** – PagerDuty trigger if failure rate > **2 %** over 5 min (Owner: Arjun Rao, Eng Mgr).  
- **Audit log** – Stored in `webhook_events` table; retention **90 days**.

## 7. Rollout Timeline  

| Milestone | Date | Owner |
|-----------|------|-------|
| Feature freeze | 2024‑10‑15 | Priya Menon |
| Beta release (internal) | 2024‑10‑28 | Arjun Rao |
| Public launch | **2024‑11‑15** | Product & Eng |
| Post‑launch review | 2025‑01‑10 | QA Lead – Maya Thomas |

---  

**Prepared by:**  
Arjun Rao, Engineering Manager  
NimbusDesk – Platform Team  

*For any questions, open a ticket in the **Internal Support** queue (ID `NB‑WEB‑001`).*