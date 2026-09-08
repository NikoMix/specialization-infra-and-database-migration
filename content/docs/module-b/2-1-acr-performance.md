---
title: "B.2.1 – ACR Performance"
linkTitle: "2.1 ACR Performance"
description: "Evidence requirements for control B.2.1 – Azure Consumed Revenue across the three required migration pillars."
weight: 20
---

## What the Auditor Checks

The auditor verifies that your organisation generates Azure Consumed Revenue (ACR) across the three migration pillars independently, measured over the last three months.

**Typical questions:**
- Can you show Partner Center ACR reports for the last three months?
- Are the three migration pillars individually above their thresholds?
- Are the ACR figures associated via eligible partner types (DPOR, PAL, CSP)?

{{% alert type="warning" %}}
ACR data in Partner Center lags by **2–4 weeks**. Confirm exact figures with your PDM, especially if you are close to the thresholds.
{{% /alert %}}

{{% alert type="warning" title="TODO confirm from official guide" %}}
Exact threshold amounts per pillar must be verified against the latest official audit guide for the Infrastructure and Database Migration to Microsoft Azure Advanced Specialization.
{{% /alert %}}

---

## Required Evidence Checklist

| # | Evidence Item | Accepted Formats | Status |
|---|---|---|---|
| 1 | **Partner Center ACR export** — last 3 months, all pillars | PDF, Excel (exported) | ⬜ |
| 2 | **Pillar breakdown annotation** — annotated to show which services fall in each pillar | PDF, Excel | ⬜ |
| 3 | **Association type evidence** — showing DPOR, PAL, or CSP links | PDF, Screenshot | ⬜ |
| 4 | **PDM-confirmed ACR summary** *(optional but recommended if near threshold)* | Email, PDF | ⬜ |

---

## ACR Pillar Reference

### Pillar 1 – Infrastructure (IaaS) Migration

| Category | Eligible Services |
|---|---|
| Compute | Azure Virtual Machines (Windows, Linux) |
| Storage | Azure managed disks (Premium SSD, Premium SSD v2, Ultra) |
| Recovery | Azure Site Recovery, Azure Backup |
| Networking | Azure Virtual Network, ExpressRoute, VPN Gateway, Private Link |
| Hybrid | Azure Arc-enabled servers |

### Pillar 2 – Azure SQL Family

| Category | Eligible Services |
|---|---|
| PaaS — instance scope | Azure SQL Managed Instance (all service tiers) |
| PaaS — database scope | Azure SQL Database (General Purpose, Business Critical, Hyperscale) |
| IaaS DB | SQL Server on Azure VM (with Azure Hybrid Benefit where applicable) |

### Pillar 3 – Open-Source Database PaaS

| Category | Eligible Services |
|---|---|
| PostgreSQL | Azure Database for PostgreSQL Flexible Server |
| MySQL | Azure Database for MySQL Flexible Server |

---

## How to Export ACR Data from Partner Center

1. Navigate to **Partner Center → Insights → Azure Revenue**
2. Set date range to the last 3 full months (e.g. Feb 1 – Apr 30)
3. Export to Excel / download the report
4. Filter or annotate by service to show pillar alignment
5. Highlight the total per pillar

{{% alert type="tip" %}}
Use the **"Revenue by Customer"** view to identify unique customer contributions simultaneously — this saves time when preparing evidence for B.2.2 (Customer Diversity).
{{% /alert %}}

---

## Pillar ACR Summary Table

Use this table to track your progress against thresholds. Replace `$TBD` with the official threshold once confirmed from the audit guide.

| Pillar | 3-Month ACR (USD) | Threshold | Status |
|---|---|---|---|
| IaaS Migration | $0 | $TBD | ⬜ |
| Azure SQL Family | $0 | $TBD | ⬜ |
| OSS DB PaaS | $0 | $TBD | ⬜ |

---

## Evidence Status

| Evidence Item | Owner | Due Date | Status | Notes |
|---|---|---|---|---|
| Partner Center ACR export | | | ⬜ | |
| Pillar breakdown annotation | | | ⬜ | |
| Association type evidence | | | ⬜ | |

---

## Common Gaps

| Gap | Remediation |
|---|---|
| ACR below threshold in one pillar | Discuss with PDM whether eligible services are miscategorised; consider accelerating customer workloads in that pillar |
| Association type missing for some subscriptions | Work with the customer to establish DPOR or PAL links immediately |
| ACR report doesn't show service-level breakdown | Request a detailed report from PDM or use the Insights API |
| Revenue near threshold | Confirm with PDM — Partner Center may lag and actual figures may be higher |
