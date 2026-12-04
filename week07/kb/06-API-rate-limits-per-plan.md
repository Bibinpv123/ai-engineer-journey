## NimbusDesk – API Rate‑Limit Policy  
*Internal Document – Version 2.1*  
**Effective:** 15 Oct 2024 | **Next Review:** 15 Oct 2025  

---

### 1. Purpose  
To define the maximum number of API calls each subscription tier may issue, ensuring fair usage, protecting system stability, and providing a clear framework for our engineering and support teams.

### 2. Scope  
Applies to all external integrations accessing the NimbusDesk REST API (v1 & v2) from **12 Mar 2024** onward. Internal services are exempt but must respect the same limits for consistency.

### 3. Rate‑Limit Summary  

| Plan | Requests / Minute | Requests / Hour | Burst Capacity (seconds) |
|------|-------------------|----------------|--------------------------|
| **Free** | 30 | 1,800 | 5 |
| **Starter** | 100 | 6,000 | 10 |
| **Professional** | 300 | 18,000 | 20 |
| **Enterprise** | 1,200 | 72,000 | 60 |

*Burst capacity* is the maximum number of calls allowed in a short spike before the per‑minute ceiling is enforced.

### 4. Detailed Limits per Plan  

#### 4.1 Free (Launch Tier)  
- **Rate:** 30 req/min, 1,800 req/hr  
- **Use‑case:** Small businesses trialing the platform.  
- **Penalty:** 429 Too Many Requests; automatic back‑off recommended after 3 consecutive 429s.

#### 4.2 Starter  
- **Rate:** 100 req/min, 6,000 req/hr  
- **Use‑case:** Growing teams with moderate integration needs.  
- **Penalty:** Same as Free, plus a warning email from **Priya Menon** (Head of Product) after the first hour of excess usage.

#### 4.3 Professional  
- **Rate:** 300 req/min, 18,000 req/hr  
- **Use‑case:** Mid‑size enterprises with heavy ticket‑sync workflows.  
- **Penalty:** 429 response; if exceeded for >15 minutes, **Rajesh Iyer** (Engineering Lead) is paged to investigate.

#### 4.4 Enterprise  
- **Rate:** 1,200 req/min, 72,000 req/hr (customizable on request)  
- **Use‑case:** Large organizations requiring near‑real‑time data streams.  
- **Penalty:** Only a 429 response; no automated alerts unless a custom SLA is in place.

### 5. Monitoring & Enforcement  

- **Metrics** are emitted to our Prometheus stack under `api_rate_limit_*`.  
- The **Rate‑Limiter Service** (written in Go, deployed on k8s) enforces limits via a token‑bucket algorithm.  
- Alerts are routed to the **SRE on‑call** channel; thresholds are set at 95 % of each limit.

### 6. Change Management  

| Date | Change | Author |
|------|--------|--------|
| 15 Oct 2024 | Initial publication | Priya Menon |
| 01 Mar 2025 | Adjusted Enterprise burst to 60 s | Rajesh Iyer |

All revisions must be approved by the **Product Management** and **Security** leads before deployment.

---

**Contact:**  
- **Product:** Priya Menon – priya.menon@nimbusdesk.com  
- **Engineering:** Rajesh Iyer – rajesh.iyer@nimbusdesk.com  

*Please circulate this document to all API consumers and update any external documentation accordingly.*