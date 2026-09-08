---
title: "Qualification – Customer Questionnaire"
linkTitle: "Qualification Questionnaire"
description: "Structured qualification questionnaire covering current estate inventory, DB inventory, migration urgency, connectivity, compliance, and funding."
weight: 20
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the qualification questionnaire](/templates/engagement/qualification-questionnaire.docx) (Word). Send to the customer before the qualification call.
{{% /alert %}}

## When to use this

Use this questionnaire **before the qualification call** so the customer's technical lead can pre-fill answers. The qualification call then becomes a clarification session, not a discovery session — which lets you scope and price the engagement in the same call.

## Inputs you need from the customer

The customer fills in this questionnaire. Below is the structure they should complete; each section maps to a discovery decision you will need to make.

### Section 1 — Current estate inventory

| Question | Why it matters |
|---|---|
| Hypervisor mix (VMware / Hyper-V / physical / nutanix / other) | Determines Azure Migrate appliance configuration and rehost path |
| Number of VMs / physical servers | Sizes the engagement and Azure Migrate assessment |
| OS mix (Windows Server versions, Linux distros + versions) | Identifies EOL / EOS workloads — usually a migration accelerator |
| Top 10 applications by business criticality | Drives wave ordering and risk-tier classification |
| Application dependency map exists? (Y/N) | Drives the Azure Migrate dependency analysis approach (agent vs agentless) |
| Network topology (single site / multi-site / hub-spoke) | Drives target landing-zone connectivity design |

### Section 2 — Database inventory

| Question | Why it matters |
|---|---|
| Database engines in use (SQL Server, Oracle, PostgreSQL, MySQL, MariaDB, MongoDB, Cassandra, other) | Determines DMA / SSMA / DMS path |
| SQL Server editions and versions | Determines AHB eligibility, EOL/EOS risk, MI/DB compatibility |
| SQL Server feature usage (cross-DB queries, CLR, FILESTREAM, Service Broker, linked servers, FCI) | Determines MI vs DB vs SQL-on-VM target |
| Instance count and database count per engine | Sizes assessment and DMS effort |
| Largest single database (size in GB) | Determines DMS strategy (online vs offline; storage planning) |
| HA/DR posture (AlwaysOn AG / FCI / Log Shipping / Mirroring) | Determines target reliability tier |
| Licensing (Software Assurance / BYOL eligibility) | Determines AHB savings and target SKU economics |

### Section 3 — Migration urgency & drivers

| Question | Why it matters |
|---|---|
| Datacenter exit deadline (Y/N, date) | Sets non-negotiable cutover dates |
| End-of-support events (Windows Server, SQL Server) | Drives wave ordering and risk |
| Licensing renewal trigger | Often a TCO accelerator |
| M&A driver | Affects scope volatility |
| Other regulatory or compliance trigger | Affects target region and architecture |

### Section 4 — Connectivity & identity

| Question | Why it matters |
|---|---|
| ExpressRoute / VPN / planning to procure | Drives landing zone connectivity sizing |
| AD domain controllers — on-prem / Azure / hybrid (Entra Connect / AD DS in Azure) | Drives identity migration approach |
| Network egress sensitivity (compliance, data sovereignty) | May require private endpoints + Azure private DNS |

### Section 5 — Compliance & data residency

| Question | Why it matters |
|---|---|
| Sovereign cloud requirement (Azure China / Azure Government / EU Data Boundary) | Constrains target region selection |
| Regulated workloads (PCI / HIPAA / GDPR / FCA / BaFin) | Drives WAF Security pillar emphasis and audit evidence |

### Section 6 — Existing Azure footprint

| Question | Why it matters |
|---|---|
| Existing landing zones (CAF-aligned? ALZ Bicep / Terraform / portal-built?) | Determines landing zone readiness work |
| Existing Azure subscriptions and tenants | Drives subscription topology decision |
| Existing governance maturity (Policy, RBAC baseline, Defender for Cloud) | Determines secure migration controls |

### Section 7 — Change-window & cutover constraints

| Question | Why it matters |
|---|---|
| RTO / RPO per workload class | Drives DR design and cutover strategy |
| Permitted change windows (weekends? quarter-end blackouts?) | Sets cutover calendar |
| Internal change-management process (CAB cadence, lead time) | Sets cutover lead time |

### Section 8 — Budget & funding

| Question | Why it matters |
|---|---|
| Approved migration budget range | Determines engagement size |
| AMMP / Azure Migrate and Modernize funding requested? | Drives PDM engagement |
| MACC (Microsoft Azure Consumption Commitment) in place? | Affects PaaS service eligibility and pricing |

## Step-by-step
1. **Send the questionnaire** to the customer's technical lead and account contact.

2. **Schedule the qualification call** 1 week later (gives them time).

3. **On the call**, walk through each section. Flag missing answers as discovery-tasks.

4. **Score the opportunity** using the scoring sheet on the second tab of the qualification workbook (size, urgency, complexity, fit).

5. **Decide go / no-go** with your practice lead within 48 hours.

6. **If go**: propose the discovery workshop using the [Discovery Workshop kit](/docs/engagement/discovery-workshop/).
## Output: customer-ready deliverable

The completed questionnaire becomes the **scope appendix** to the discovery workshop SOW. Keep an anonymised copy as audit evidence for B.1.1 / B.4.2.

## Reuse & contribute back

{{% alert type="tip" %}}
Found a question that you wish you had asked? A regulated industry that needs a separate sub-section? Open a PR against `src/content/docs/engagement/qualification-questionnaire.mdx` and the matching `.docx` workfile.
{{% /alert %}}
