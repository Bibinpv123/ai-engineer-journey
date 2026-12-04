## NimbusDesk – Internal Guide  
### SSO & SAML Configuration (Version 1.2 – 2024‑10‑30)

**Audience:** Product, Engineering, Security, and Customer Success teams  
**Prepared by:** Anil Kumar, Head of Security – NimbusDesk  
**Reviewers:** Priya Nair (Product Manager), Radhika Menon (DevOps Lead)  

---

### 1. Overview  
NimbusDesk will support **SAML 2.0**‑based Single Sign‑On (SSO) for all enterprise customers. This document outlines the end‑to‑end setup, required parameters, and the rollout timeline for the **Kochi** data‑center (DC‑01) and the upcoming **Bangalore** region (DC‑02).

---

### 2. Prerequisites  

| Item | Detail |
|------|--------|
| **IdP Metadata URL** | `https://idp.example.com/metadata.xml` |
| **Service Provider (SP) Entity ID** | `https://sso.nimbusdesk.com/sp` |
| **Assertion Consumer Service (ACS) URL** | `https://app.nimbusdesk.com/saml/acs` |
| **X.509 Certificate** | PEM‑encoded, expires **2026‑12‑01** (rotate 30 days before expiry) |
| **Attribute Mapping** | `email → user.email` ; `firstName → user.first_name` ; `lastName → user.last_name` |
| **TLS** | Minimum TLS 1.2; cipher suite **TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384** |

*All SAML settings must be stored in the encrypted vault (`vault-01`) under the key `saml_config_v2`.*

---

### 3. Configuration Steps  

1. **Create SP Metadata**  
   ```bash
   saml2-sp-gen --entity-id https://sso.nimbusdesk.com/sp \
                --acs https://app.nimbusdesk.com/saml/acs \
                --cert /etc/nimbusdesk/sp_cert.pem \
                > /etc/nimbusdesk/sp_metadata.xml
   ```
2. **Upload SP Metadata to IdP**  
   - Contact the customer’s IdP admin (e.g., *John Doe – Acme Corp*).  
   - Provide `sp_metadata.xml` and request the IdP’s metadata URL.  

3. **Add IdP Metadata to NimbusDesk**  
   - In the admin console, navigate to **Settings → Security → SAML**.  
   - Paste the IdP metadata XML or import via URL.  

4. **Map Attributes**  
   - Use the table in Section 2.  
   - Enable **Just‑In‑Time Provisioning** for new users.  

5. **Enable SSO for Tenant**  
   - Set `sso_enabled = true` in the tenant config (`tenant_<ID>.json`).  
   - Assign the SAML connection to the tenant’s **Authentication** policy.  

6. **Testing**  
   - Run the **SAML Test Suite** (`npm run test:saml`) on staging (DC‑01).  
   - Verify successful login, attribute receipt, and session creation.  

---

### 4. Rollout Schedule  

| Phase | Date | Owner | Notes |
|-------|------|-------|-------|
| **Pilot – Internal** | 2024‑11‑15 → 2024‑11‑30 | Radhika Menon | 15 internal accounts, monitor logs (error < 0.5 %). |
| **Beta – Selected Customers** | 2024‑12‑05 → 2025‑01‑10 | Priya Nair | 5 enterprise tenants (total 312 users). |
| **Full Production** | 2025‑01‑15 | Anil Kumar | All tenants worldwide; deprecate legacy password‑only flow by 2025‑06‑01. |

*All dates are in IST (UTC+5:30).*

---

### 5. Support & Escalation  

- **Primary contact:** Anil Kumar – `anil.kumar@nimbusdesk.com` (ext 212)  
- **Secondary contact:** Radhika Menon – `r.menon@nimbusdesk.com` (ext 214)  
- **Incident channel:** #security‑saml on Slack (SLACK‑ID #SAML‑OPS)  

Please reference **Ticket‑NR‑2024‑SSO‑001** for any deviation from this guide.  

---  

*Document stored in Confluence under **IT → Security → SSO/SAML**; last reviewed 2024‑10‑30.*