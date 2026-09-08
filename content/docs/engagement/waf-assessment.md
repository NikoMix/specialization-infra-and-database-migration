---
title: "Well-Architected Framework Assessment"
linkTitle: "WAF Assessment"
description: "WAF assessment template covering all five pillars with migration-specific emphasis."
weight: 40
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the WAF assessment workbook](/templates/engagement/waf-assessment.xlsx) — one Excel tab per WAF pillar with migration-tailored questions and a scoring rubric.
{{% /alert %}}

## When to use this

Run the WAF assessment **during discovery, before architecture sign-off**. The output drives concrete changes in the HLD (e.g. "we need zone-redundant SQL MI because Reliability target is RTO &lt; 4h") and gives Microsoft AMMP a defensible reason for the architecture choices.

## Inputs you need from the customer

| # | Input | Source | Format |
|---|---|---|---|
| 1 | Workload tier classification (T0 / T1 / T2 / T3) | Discovery output | Excel |
| 2 | Existing target architecture sketch | Workshop output | Visio / PDF |
| 3 | Compliance / regulatory constraints | Qualification questionnaire | Word |
| 4 | Cost targets / TCO model expectations | Customer finance / CFO office | Email |

## Pillar emphasis (migration-specific)

Each tab in the WAF workbook calls out the migration-specific questions in addition to the standard WAF questions.
{{< tabs >}}
{{% tab title="Reliability" %}}
- RTO / RPO per migrated workload tier
- Replication & failover model (ASR for IaaS rehost, AG for SQL on VM, auto-failover groups for SQL DB, geo-replicas for OSS PaaS)
- Zone redundancy choice per database tier (zone-redundant SQL MI / SQL DB Business Critical / OSS Flex with same-zone or different-zone HA)
- Cutover rehearsal & rollback plan exists?
{{% /tab %}}

{{% tab title="Security" %}}
- Identity: Entra-only auth on migrated databases? Managed identities for app → DB?
- Network: Private endpoints / Private Link by default? Public network access disabled?
- Data: TDE + CMK on SQL? Encryption at rest on storage? Backup encryption keys?
- Defender for SQL / Servers / Storage enabled?
- Migration tooling security: DMS endpoints private? Storage account for BACPACs locked down?
- Secret rotation post-cutover (connection strings, service accounts)?
{{% /tab %}}

{{% tab title="Cost Optimization" %}}
- Azure Hybrid Benefit applied per workload (Windows Server / SQL Server)?
- Reservations / savings plans planned for steady-state compute and DB?
- Right-sizing from Azure Migrate assessment performance counters used?
- Storage tier selection (Premium SSD v2 vs Ultra vs Standard) defended per workload?
- Dev/test pricing applied to non-prod subscriptions?
- Decommissioning plan for source DC costs aligned to cutover dates?
{{% /tab %}}

{{% tab title="Operational Excellence" %}}
- IaC for the landing zone (Bicep / Terraform / ALZ)?
- IaC or scripted deployment for migration workloads?
- Runbook automation for cutover and rollback?
- Azure Monitor baselines defined pre-cutover (resource health, perf, error rates)?
- Alerting & on-call rota active before W0?
- Lessons-learned loop after each wave (PR back into this repo)?
{{% /tab %}}

{{% tab title="Performance Efficiency" %}}
- SKU sizing from Azure Migrate / DMA performance data (not guesswork)?
- Storage tier selected to match IOPS / throughput / latency targets per workload?
- tempdb layout for SQL MI / SQL on VM optimised?
- Connection pooling and retry logic reviewed for OSS PaaS?
- Baseline perf captured pre-cutover for post-cutover comparison?
{{% /tab %}}
{{< /tabs >}}
## Step-by-step
1. **Pre-fill the workbook** with the customer's tier classification and existing constraints.

2. **Run a 2-hour session per pillar** with the relevant customer stakeholders (CISO for Security, CFO office for Cost, etc.).

3. **Score each question** on a 1–5 rubric. Capture rationale and proposed action.

4. **Aggregate findings** into a one-page heatmap.

5. **Feed findings into the HLD** as numbered design decisions with WAF-pillar tags.
## Output: customer-ready deliverable

A completed WAF workbook + a one-page heatmap PDF + a numbered list of HLD design decisions traceable back to WAF findings.

## Reuse & contribute back

{{% alert type="tip" %}}
Hit a WAF question you've now asked on 3+ engagements that isn't in the workbook? Add it. Open a PR against `waf-assessment.xlsx` and this MDX page.
{{% /alert %}}
