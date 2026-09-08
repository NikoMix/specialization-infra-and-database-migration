---
title: "B.1.1 – Migration Delivery Capability"
linkTitle: "1.1 Migration Delivery Capability"
description: "Evidence requirements for control B.1.1 – demonstrated technical capability to deliver infrastructure and database migrations to Azure."
weight: 10
---

## What the Auditor Checks

The auditor verifies that your organisation has **demonstrated technical capability** in delivering server estate and database migrations to Azure — not just knowledge, but practical delivery experience across rehost, replatform, and refactor patterns.

**Typical questions:**
- Can you demonstrate migration delivery on Azure with real customers?
- Which Azure migration services has your team used in production?
- Do you have reference architectures, HLDs, LLDs, and cutover runbooks from real engagements?

---

## Required Evidence Checklist

| # | Evidence Item | Accepted Formats | Status |
|---|---|---|---|
| 1 | **Solution case studies** (at least 2, migration to Azure focused) covering rehost AND replatform/refactor | PDF, PowerPoint | ⬜ |
| 2 | **Architecture diagrams** from delivered migrations (source state → target state) | PDF, Visio, Draw.io | ⬜ |
| 3 | **Service capability statement** listing migration services your team delivers | PDF, Word | ⬜ |
| 4 | **Sample deliverables (anonymised)** — HLD, LLD, cutover runbook, KT plan | PDF, Word | ⬜ |
| 5 | **Azure migration service mapping** — services used in production with customer mapping | PDF, Excel | ⬜ |

{{% alert type="tip" %}}
Case studies should explicitly reference the **Azure migration services used** (Azure Migrate, Azure Database Migration Service, DMA, SSMA, ASR, Azure SQL MI, Azure DB for PostgreSQL Flex, etc.). Generic "Azure migration" descriptions without service references are weak evidence.
{{% /alert %}}

---

## Evidence Guidance

### Case study structure

Each case study should include:

```markdown
## Customer: [Customer A / Full name with consent]
**Industry:** [e.g., Financial Services]
**Source estate:** [e.g., 120 VMware VMs, 18 SQL Server 2014 instances, 4 PostgreSQL 11]
**Challenge:** [Datacenter exit, EOL, M&A, cost]
**Solution:**
- Migration pattern(s): rehost / replatform / refactor
- Azure services used: Azure Migrate, DMS, Azure SQL MI, Azure VMs, ASR, Azure Backup, ExpressRoute
- Wave structure: W0 non-prod (4 weeks), W1–W3 production (12 weeks)
- Architecture overview: [2–3 sentences]
**Outcome:**
- Business outcome: [e.g., datacenter exit hit by deadline, 32% TCO reduction over 3 years]
- Technical metrics: [e.g., 99.99% cutover success across all waves, RPO < 15 min, RTO < 4 h]
**Delivery timeline:** [e.g., 16 weeks discovery → hypercare exit]
**Your team's role:** [Lead migration partner / co-delivery with customer DBA team]
```

### Architecture diagrams

Source-state and target-state diagrams should clearly show:

- Source: hypervisor, hosts, network segments, database instances
- Target: subscription, landing zone, vNet / subnet topology, target compute / DB tier
- Migration tooling path (Azure Migrate appliance → ASR / DMS → cutover)
- Identity (Entra ID), connectivity (ExpressRoute / VPN), private endpoints

**Tools:** Microsoft Visio, draw.io, Lucidchart, Azure Architecture Center templates.

### Capability statement

A 1–2 page document listing:

- Migration patterns delivered (rehost, replatform, refactor)
- Azure services your team is qualified to deliver (with service-version detail where relevant)
- Number of completed migrations per service area
- Key team members and their relevant certifications
- Partner competencies and designations

---

## Azure Migration Services Reference

Include evidence covering services across the three migration pillars:

| Pillar | Key Services |
|---|---|
| Discovery & assessment | Azure Migrate (Discovery and assessment, Server Migration, Database Migration), DMA, SSMA, MAP Toolkit |
| Compute (IaaS) | Azure VMs, ASR, Azure Backup, Azure Arc-enabled servers |
| Azure SQL family | Azure SQL Managed Instance, Azure SQL Database, SQL Server on Azure VM |
| OSS DB PaaS | Azure Database for PostgreSQL Flexible Server, Azure Database for MySQL Flexible Server |
| Networking & identity | VNet, ExpressRoute, Private Endpoints, Private Link, Entra ID |
| Monitoring & ops | Azure Monitor, SQL Insights, Log Analytics |

---

## Evidence Status

| Evidence Item | Owner | Due Date | Status | Notes |
|---|---|---|---|---|
| Case study 1 | | | ⬜ | |
| Case study 2 | | | ⬜ | |
| Architecture diagram 1 | | | ⬜ | |
| Architecture diagram 2 | | | ⬜ | |
| Capability statement | | | ⬜ | |
| Sample deliverables (HLD/LLD/runbook) | | | ⬜ | |

---

## Common Gaps

| Gap | Remediation |
|---|---|
| Case studies exist but don't mention Azure migration tooling | Rewrite or annotate to explicitly list Azure Migrate, DMS, ASR, etc. |
| All case studies are rehost — no replatform | Add at least one replatform case (e.g. SQL Server → Azure SQL MI) |
| All case studies are from one industry | Identify a customer from a different industry — even a small PoC counts |
| Architecture diagrams are high-level only | Add a more detailed view showing migration tooling flow and target landing zone topology |
| No referenceable customer outcomes | Use internally measurable outcomes (cutover success rate, RTO/RPO achieved, TCO) if customer KPIs aren't available |
