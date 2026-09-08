---
title: "Reference Architectures"
description: "Catalogue of reference architectures for rehost, replatform, and refactor migrations — plus a dedicated SQL MI landing zone pattern and AVS interop pattern."
weight: 60
---

## When to use this

Use the reference architecture catalogue at the **start of HLD work** to pick the closest matching pattern, then adapt — don't draw from scratch. Cite the pattern explicitly in the HLD so reviewers know what shape to expect.

## Pattern catalogue

Use the cards below to navigate. Each pattern is described as a brief here; the full diagram and IaC sample live in the engagement SharePoint per customer.
{{< cards >}}
{{% card title="1. Rehost (IaaS lift-and-shift)" icon="settings" %}}
Azure Migrate Server Migration (ASR-based replication) → Azure VMs in landing zone subscription. Standard hub-spoke topology, AD-joined or Entra-joined, Backup vault per region, Defender for Servers on.
{{% /card %}}

{{% card title="2. Replatform to Azure SQL Managed Instance" icon="collections" %}}
DMS online migration. MI subnet delegated, NSG with management traffic rules, route table to internet/NVA, private DNS zone, private endpoint for app tier. Backup retention + LTR per workload.
{{% /card %}}

{{% card title="3. Replatform to Azure SQL Database" icon="collections" %}}
DMS online migration or BACPAC. Elastic pool for many small DBs. Auto-failover groups for cross-region DR. Private endpoint + Defender for SQL.
{{% /card %}}

{{% card title="4. SQL Server on Azure VM" icon="settings" %}}
For incompatible workloads (cross-DB queries, CLR, Service Broker, FCI, FILESTREAM). AHB applied. AlwaysOn AG across AZs. Premium SSD v2 for data + log on separate disks. SQL IaaS Agent extension installed.
{{% /card %}}

{{% card title="5. PostgreSQL → Azure DB for PostgreSQL Flex" icon="collections" %}}
Logical replication / DMS / `pg_dump`+`pg_restore` based on size. Same-zone or zone-redundant HA per tier. Private access (VNet integration). PgBouncer in-service.
{{% /card %}}

{{% card title="6. MySQL → Azure DB for MySQL Flex" icon="collections" %}}
Data-in replication / DMS / `mysqldump`. Zone-redundant HA for prod. Private access. Connection pooling at the app layer.
{{% /card %}}

{{% card title="7. Oracle → SQL MI (refactor) or Oracle on Azure VM (rehost)" icon="settings" %}}
SSMA conversion to MI for refactor path. Oracle on Azure VM with Marketplace images for pure rehost. Document the refactor delta in the LLD if going to MI.
{{% /card %}}

{{% card title="8. VMware estate → Azure VMware Solution" icon="settings" %}}
AVS as a rehost target where the customer wants ESXi parity. Sibling specialization — engage the AVS partner / spec team for the AVS-specific design.
{{% /card %}}

{{% card title="9. SQL MI landing zone (foundation pattern)" icon="grid" %}}
Dedicated diagram for the SQL MI subnet baseline: delegation, NSG rules, UDR, private DNS zone, hub-spoke peering, Defender for SQL, audit + LTR. This pattern is the prerequisite to (2).
{{% /card %}}
{{< /cards >}}
## SQL MI landing zone — required baseline

A dedicated section because SQL MI networking has more invariants than other PaaS DBs.

| Element | Required setting | Why |
|---|---|---|
| Subnet | Dedicated, delegated to `Microsoft.Sql/managedInstances` | Required by service |
| Subnet size | ≥ /27 (≥ /26 recommended) | Allows in-place tier change without rebuild |
| NSG | Allow management traffic per published port list; default-deny otherwise | Required for service health |
| Route table | UDR for `0.0.0.0/0` → internet (or via NVA) per service guidance | Required for management traffic egress |
| Private DNS zone | `privatelink.<region>.database.windows.net` linked to hub & spoke VNets | App-tier name resolution |
| Service endpoint policies / Private Link | Endpoint-only access from app subnets | Security baseline |
| TDE | Service-managed or CMK with Key Vault soft-delete + purge protection | A.3.3 + B.1.1 evidence |
| Backups | PITR ≥ 7 days; LTR per workload retention policy | Reliability + audit |
| Defender for SQL | Enabled at subscription scope | Security baseline |

## AVS interop pattern

For estates with deep VMware investment, the AVS pattern is sometimes the right rehost target. Engage the AVS specialization partner / team for the detailed AVS HLD; this repo provides the migration-layer guidance (Azure Migrate → AVS).

## Step-by-step (per engagement)

1. Identify the dominant workload class from the Assessment Report.
2. Pick the matching pattern from the catalogue.
3. Branch the diagram + IaC stub into the engagement SharePoint.
4. Adapt for customer constraints (regions, sovereign cloud, existing landing zone).
5. Cite the pattern by number in the HLD.

## Reuse & contribute back

{{% alert type="tip" %}}
Built a new variant during your engagement (e.g. cross-tenant migration, sovereign-cloud target, MI + Always Encrypted)? Add a card and a one-page write-up. Open a PR.
{{% /alert %}}
