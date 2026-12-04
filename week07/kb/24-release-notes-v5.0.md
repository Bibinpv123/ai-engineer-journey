# NimbusDesk – Release Notes  
## Version 5.0 (Internal Build)  
**Release Date:** 3 Oct 2026  
**Prepared by:** Priya Menon (Product Lead) – *pm@nimbusdesk.in*  

---  

## 1. Executive Summary  
Version 5.0 marks the biggest functional upgrade since v4.2, delivering **3 new modules**, **27 performance enhancements**, and **42 bug resolutions**. The release targets a **25 % reduction in ticket‑handling time** and a **15 % increase in CSAT** (targeted by Q4 2026). All changes have been validated in our staging environment (Kochi‑DC‑01) and are ready for the phased rollout beginning 7 Oct 2026.

---  

## 2. New Features  

| Feature | Owner | Impact | Roll‑out Timeline |
|---------|-------|--------|-------------------|
| **AI‑Assist Auto‑Response** | Anil Kumar (Lead Engineer) | Generates suggested replies in ≤ 2 seconds, covering 84 % of common queries. | Pilot to 20 % of accounts 7‑10 Oct, full rollout 15 Oct |
| **Multi‑Channel Dashboard** | Sreeja Nair (UX Lead) | Unified view of Email, WhatsApp, and Live‑Chat; adds 12 new widgets. | GA 12 Oct |
| **Self‑Service Knowledge Base v2** | Rohan Patel (Content Ops) | Inline video tutorials; search speed ↑ 30 % (average 0.42 s). | GA 14 Oct |

---  

## 3. Performance & Infrastructure  

* **Database Sharding** – moved 1.8 TB of historic tickets to a read‑only shard, cutting query latency from 1.27 s to 0.68 s.  
* **API Gateway v2** – introduced rate‑limiting thresholds (10 K req/min per tenant) and added **5 new health‑check endpoints**.  
* **Container Optimisation** – reduced Docker image size by 22 % (from 1.42 GB to 1.11 GB).  

---  

## 4. Bug Fixes  

| ID | Description | Fixed By |
|----|-------------|----------|
| BUG‑1245 | Duplicate ticket creation on rapid click | Anil Kumar |
| BUG‑1302 | Incorrect SLA breach notifications (time‑zone issue) | Meera Thomas |
| BUG‑1358 | Exported CSV truncates long description fields | Vinod Sharma |
| … | … | … |
*Total fixed: 42; remaining open: 3 (to be addressed in v5.1).*

---  

## 5. Migration & Roll‑out Steps  

1. **Backup** – Trigger full DB snapshot by 02 Oct 2026 (Retention: 30 days).  
2. **Feature Flag Activation** – Use `NB_FEATURE_AI_ASSIST` in the admin console; default = *off*.  
3. **Canary Deployment** – Deploy to `nimbus-prod-canary-01` (5 % traffic) on 07 Oct.  
4. **Monitoring** – Observe KPI thresholds (Response‑time < 1 s, Error‑rate < 0.2 %).  
5. **Full Switch‑over** – After successful canary (≥ 99 % success), enable across all tenants by 15 Oct.

---  

## 6. Known Issues  

| Issue | Work‑around | ETA |
|-------|-------------|-----|
| AI‑Assist occasionally suggests outdated FAQ links (≈ 3 % of cases). | Manually verify suggested links. | v5.1 (mid‑Nov) |
| Dashboard widgets sometimes flicker on Safari 17.0. | Use Chrome/Edge for now. | v5.0.1 (Oct 2026) |

---  

## 7. Contacts & Support  

* **Release Manager:** Arjun Varma – *arjun.varma@nimbusdesk.in*  
* **DevOps Lead:** Latha Reddy – *latha.reddy@nimbusdesk.in*  
* **Support Escalation:** 24‑hour hotline – **+91‑484‑555‑0198**  

Please review the above and confirm readiness for the 07 Oct canary by **28 Sep 2026**. Thank you for your collaboration.  