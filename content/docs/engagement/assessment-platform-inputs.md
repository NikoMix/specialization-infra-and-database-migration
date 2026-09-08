---
title: "Assessment Platform Inputs (MAP / Azure Migrate / DMA / SSMA)"
linkTitle: "Assessment Platform Inputs"
description: "First-class chapter on using Microsoft Assessment Platform, Azure Migrate, Data Migration Assistant, and SQL Server Migration Assistant to feed the migration plan."
weight: 50
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the assessment platform inputs workbook](/templates/engagement/assessment-platform-inputs.xlsx) — a consolidated import sheet for Azure Migrate, DMA, and SSMA outputs, with mappings to HLD inputs.
{{% /alert %}}

## When to use this

Run the assessment **immediately after the discovery workshop**, before architecture sign-off. The output of this step is the **single source of truth** for SKU sizing, target tier selection, and wave grouping in the HLD.

## Inputs you need from the customer

| # | Input | Source | Format |
|---|---|---|---|
| 1 | Read-only credentials to hypervisor (vCenter for VMware, Hyper-V manager) | Customer infra team | Service account |
| 2 | Read-only DB credentials per SQL Server instance | Customer DBA team | Service account |
| 3 | Network ACL allowing appliance → vCenter / WMI / DB ports | Customer network team | Firewall change |
| 4 | Local appliance host VM (or Azure-side appliance VM) | Customer or partner | VM provisioned |
| 5 | Subscription with Migrate project created | Customer cloud lead | Azure resource |

---

## Tool selection cheat sheet

| Source signal | Use this tool |
|---|---|
| Discover unknown estate, build business case | **Azure Migrate — Discovery and assessment** |
| Lift-and-shift wave plan, rehost VMs | **Azure Migrate — Server Migration** (ASR-powered) |
| SQL Server modernization (MI / DB / VM) | **Azure Migrate — Database assessment** (DMA-powered) → **DMS** for migration |
| Standalone SQL Server compatibility scan (no Azure Migrate yet) | **DMA standalone** |
| Heterogeneous source DBs (Oracle, MySQL, DB2, Sybase, Access → SQL) | **SSMA** |
| Very large heterogeneous discovery without an Azure tenant yet | **MAP Toolkit** (legacy, still useful for pure inventory) |
| PostgreSQL → Azure DB for PostgreSQL Flex | **`pg_dump`** + `pg_restore` or **DMS preview** or **native logical replication** |
| MySQL → Azure DB for MySQL Flex | **`mysqldump`** / **MyDumper** / **DMS** / **Data-in replication** |

---

## Azure Migrate — appliance setup
{{< tabs >}}
{{% tab title="VMware" %}}
1. Download the Azure Migrate appliance OVA from the portal.
2. Deploy to a vCenter-connected host with internet egress (or private endpoint to Azure Migrate service).
3. Register the appliance to the Azure Migrate project.
4. Add vCenter read-only credentials.
5. Add guest OS credentials (Windows + Linux) for agentless dependency analysis.
6. Wait 24–48 h for first complete discovery + perf data.
{{% /tab %}}

{{% tab title="Hyper-V" %}}
1. Deploy the Hyper-V appliance VHD on a host in the SCVMM-managed cluster (or each standalone host).
2. Register to the Migrate project.
3. Add Hyper-V host credentials.
4. Add guest OS credentials for OS-level discovery and perf counters.
{{% /tab %}}

{{% tab title="Physical / other" %}}
1. Deploy the Physical / agent-based appliance.
2. Install discovery agent on each server (or use a service-account WMI/SSH path).
3. Stream inventory + perf counters to the Migrate project.
{{% /tab %}}
{{< /tabs >}}
## Database assessment (DMA / inside Azure Migrate)

| Step | Output |
|---|---|
| Run readiness assessment per SQL instance | Compatibility issue list (blockers / warnings / info) |
| Run performance assessment (collect for ≥ 7 days, ideally 14) | SKU recommendation for SQL MI / DB / VM |
| Export findings as JSON / Excel | Upload into the assessment workbook |

## DMS migration prep

For each SQL workload selected for replatform:
1. **Validate target** — SQL MI subnet has all required NSG rules, route table, no overlap with on-prem.
2. **Provision target tier** from DMA recommendation (validate manually for prod tiers).
3. **Set up DMS instance** in the same vNet (or peered) — typically `Premium_4vCores`.
4. **Create migration project** — choose online (continuous replication, minimal downtime) for prod.
5. **Run pre-validation** — fix any source SQL Agent / login / linked-server fixups.
6. **Start replication** — monitor seed completion and ongoing lag.
7. **Schedule cutover** — final apply + sequence reseed + DNS / connection-string swap.
## SSMA (Oracle / MySQL / others → SQL)

| Step | Output |
|---|---|
| Connect SSMA to source DB | Source schema inventory |
| Run conversion | Converted T-SQL schema + conversion report (manual fixups list) |
| Run data migration | Initial seed |
| Run validation | Row-count and checksum diff |

## OSS DB pre-migration (PostgreSQL / MySQL)

For PostgreSQL Flex:

- Use `pg_dump` + `pg_restore` for one-shot migrations.
- Use `pgcopydb` for large datasets with parallelism.
- Use **native logical replication** for low-downtime cutovers (publisher → subscriber).
- Use **Azure DMS PostgreSQL** (preview / where supported in region).

For MySQL Flex:

- Use `mysqldump` for small datasets.
- Use **MyDumper / MyLoader** for larger ones.
- Use **Data-in replication** for low-downtime cutovers.

## Consolidated output: the Assessment Report

The Assessment Report is the deliverable the customer signs off before HLD work begins. It contains:

| Section | Source |
|---|---|
| Estate inventory (servers, OS, dependencies) | Azure Migrate Discovery |
| Right-sized SKU recommendation per server | Azure Migrate Assessment |
| Per-DB readiness + target tier recommendation | DMA / Azure Migrate Database assessment |
| Heterogeneous DB conversion plan | SSMA |
| OSS DB migration approach per instance | DMS / native replication |
| Business case (TCO + ROI vs source DC) | Azure Migrate business case |
| Draft wave plan (with dependency clusters) | Workshop output + Azure Migrate dependency analysis |

## Step-by-step
1. **Deploy appliance** and seed discovery.
2. **Run DMA / SSMA** against in-scope databases.
3. **Wait 7–14 days** for perf data to stabilise.
4. **Export all data** into the assessment workbook.
5. **Annotate** with workshop classifications and constraints.
6. **Produce the Assessment Report** and walk through with the customer.
7. **Get sign-off** as a gate to HLD work.
## Output: customer-ready deliverable

The Assessment Report PDF + the underlying workbook (Excel) + raw exports archived in the engagement SharePoint.

## Reuse & contribute back

{{% alert type="tip" %}}
Found a new combination (DB engine + target service) that's not in the cheat sheet? A regional preview status update that changes the recommended tooling? Open a PR.
{{% /alert %}}
