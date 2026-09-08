---
title: "Reference Architectures"
linkTitle: "Reference Architectures"
description: "Nine migration patterns mapped to the published Microsoft architectures that actually cover them — with the gaps, the type labels, and the retired URLs named explicitly."
weight: 60
---

## When to use this

Use this catalogue at the **start of HLD work**: pick the closest published
pattern, cite it by name in the HLD, then adapt. Do not draw from scratch, and
do not cite a URL you have not opened.

Auditors reviewing **B.1.1 Migration Delivery Capability** look for architecture
diagrams that trace back to a recognised Microsoft pattern. Naming the pattern
and its Learn URL in the HLD is the cheapest way to make that traceable.

## Does Microsoft publish an architecture for every part of this specialization?

No — and knowing exactly where the gaps are is worth more than a longer list.

The Azure Architecture Center's `reference-architectures/migration/` folder
contains only mainframe data-sync content. Microsoft has consolidated migration
architecture guidance into the **Cloud Adoption Framework (CAF)** and into
**service documentation**. An audit narrative built on "Architecture Center =
migration architectures" will not survive review. **CAF is the anchor.**

Microsoft also labels these documents differently, and the distinction matters
when you cite them:

| Label | What it means | Weight as evidence |
|---|---|---|
| **Reference architecture** | Fully specified, deployable design with components and data flow | Strongest |
| **Landing zone / accelerator** | Prescriptive platform baseline, often with IaC | Strong |
| **Example workload** | A worked scenario, narrower than a reference architecture | Moderate |
| **Solution idea** | A conceptual sketch, deliberately incomplete | Weak — never present as a reference architecture |
| **Guide / best practice / service doc** | Operational or service-level guidance | Supporting |

### Coverage against the audit checklist

| Audit technology area | Best published anchor | Type |
|---|---|---|
| IaaS rehost | [Azure Virtual Machines baseline architecture](https://learn.microsoft.com/en-us/azure/architecture/virtual-machines/baseline) | Reference architecture |
| IaaS rehost, in a landing zone | [VM baseline in an Azure landing zone](https://learn.microsoft.com/en-us/azure/architecture/virtual-machines/baseline-landing-zone) | Guide |
| Replication mechanics (ASR-based) | [Agent-based migration in the Migration and modernization tool](https://learn.microsoft.com/en-us/azure/migrate/agent-based-migration-architecture) | Service doc |
| Azure SQL Managed Instance | [SQL Server to Azure SQL Managed Instance migration guide](https://learn.microsoft.com/en-us/data-migration/sql-server/managed-instance/guide) | Migration guide |
| Azure SQL Database | [SQL Server to Azure SQL Database migration guide](https://learn.microsoft.com/en-us/data-migration/sql-server/database/guide) | Migration guide |
| SQL MI networking baseline | [Connectivity architecture — Azure SQL Managed Instance](https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/connectivity-architecture-overview) | Guide |
| PostgreSQL Flexible Server | [Migration service for PostgreSQL flexible server](https://learn.microsoft.com/en-us/azure/postgresql/migrate/migration-service/overview-migration-service-postgresql) | Service doc |
| MySQL Flexible Server | [Data-in replication](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-data-in-replication) + [DMS online tutorial](https://learn.microsoft.com/en-us/azure/dms/tutorial-mysql-azure-external-to-flex-online-portal) | Service docs |
| Oracle rehost | [Migrate an Oracle database to an Azure VM](https://learn.microsoft.com/en-us/azure/architecture/databases/idea/migrate-oracle-azure-iaas) | Solution idea |
| Oracle landing zone | [Oracle on Azure IaaS landing zone accelerator](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/oracle-on-azure/oracle-landing-zone-accelerator) | Landing zone |
| VMware estate (AVS) | [AVS in an Azure landing zone](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/azure-vmware-solution/architecture-landing-zone) | Landing zone |
| AVS connectivity patterns | [Enterprise-scale example architectures for AVS](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/azure-vmware/example-architectures) | Reference architectures |
| Network foundation | [Hub-spoke network topology in Azure](https://learn.microsoft.com/en-us/azure/architecture/networking/architecture/hub-spoke) | Reference architecture |
| Landing zone foundation | [What is an Azure landing zone?](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/) | CAF hub |
| Private DNS at scale | [Private Link and DNS integration at scale](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/azure-best-practices/private-link-and-dns-integration-at-scale) | Best practice |
| Wave planning | [Migration wave planning](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/migration-wave-planning) | CAF guidance |

### Where nothing suitable is published

State these as gaps in the HLD rather than citing a weak substitute.

| Gap | What to do instead |
|---|---|
| No architecture for **PostgreSQL / MySQL Flexible Server migration** | Cite the service migration docs and carry your own diagram. This is the thinnest area of the three ACR pillars |
| No **MySQL "Migration Service"** overview page (PostgreSQL has one) | Assemble the story from Data-in replication + the DMS tutorial + the Import CLI doc |
| No migration-specific **IaaS rehost** reference architecture | Anchor on the VM baseline pair, and cite Azure Migrate service docs for the replication path |
| No architecture for the **Oracle → SQL MI refactor (SSMA)** path | All three published Oracle architectures cover rehost or Oracle Database@Azure. Document the refactor delta yourself in the LLD |
| No Architecture Center content for **AVS** at all | AVS architecture is CAF-only now. See the retired URLs below |

## Pattern catalogue

Each pattern below is a brief; the full diagram and IaC sample live in the
engagement SharePoint per customer. Cite the pattern **by number** in the HLD.

{{< cards >}}

{{% card title="1. Rehost — IaaS lift-and-shift" icon="settings" %}}
Azure Migrate Server Migration (ASR-based replication) into landing-zone VMs. Hub-spoke topology, AD- or Entra-joined, Backup vault per region, Defender for Servers on.
[VM baseline](https://learn.microsoft.com/en-us/azure/architecture/virtual-machines/baseline) · [in a landing zone](https://learn.microsoft.com/en-us/azure/architecture/virtual-machines/baseline-landing-zone)
{{% /card %}}

{{% card title="2. Replatform to Azure SQL Managed Instance" icon="collections" %}}
DMS online migration. MI subnet delegated, NSG with management traffic rules, route table to internet/NVA, private DNS zone, private endpoint for the app tier. Backup retention + LTR per workload.
[Migration guide](https://learn.microsoft.com/en-us/data-migration/sql-server/managed-instance/guide) · [connectivity architecture](https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/connectivity-architecture-overview)
{{% /card %}}

{{% card title="3. Replatform to Azure SQL Database" icon="collections" %}}
DMS online migration or BACPAC. Elastic pool for many small databases. Auto-failover groups for cross-region DR. Private endpoint + Defender for SQL.
[Migration guide](https://learn.microsoft.com/en-us/data-migration/sql-server/database/guide)
{{% /card %}}

{{% card title="4. SQL Server on Azure VM" icon="settings" %}}
For workloads with incompatible features (cross-DB queries, CLR, Service Broker, FCI, FILESTREAM). Azure Hybrid Benefit applied. Always On AG across availability zones. Premium SSD v2 for data and log on separate disks. SQL IaaS Agent extension installed.
[Always On AG overview](https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/availability-group-overview) · [FCI overview](https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/failover-cluster-instance-overview)
{{% /card %}}

{{% card title="5. PostgreSQL to Azure DB for PostgreSQL Flexible Server" icon="collections" %}}
Migration service, logical replication, or `pg_dump` + `pg_restore` depending on size. Same-zone or zone-redundant HA per tier. Private access via VNet integration. PgBouncer in-service.
[Migration service](https://learn.microsoft.com/en-us/azure/postgresql/migrate/migration-service/overview-migration-service-postgresql) · [logical replication](https://learn.microsoft.com/en-us/azure/postgresql/configure-maintain/concepts-logical)
{{% /card %}}

{{% card title="6. MySQL to Azure DB for MySQL Flexible Server" icon="collections" %}}
Data-in replication, DMS, or `mysqldump`. Zone-redundant HA for production. Private access. Connection pooling at the app layer.
[Data-in replication](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-data-in-replication) · [DMS online tutorial](https://learn.microsoft.com/en-us/azure/dms/tutorial-mysql-azure-external-to-flex-online-portal)
{{% /card %}}

{{% card title="7. Oracle — rehost to VM, or refactor to SQL MI" icon="settings" %}}
Oracle on Azure VM with Data Guard for a pure rehost; Oracle Database@Azure for Exadata parity. SSMA conversion for the SQL MI refactor path — note that Microsoft publishes **no** architecture for that path, so document the delta in the LLD.
[Oracle to Azure VM](https://learn.microsoft.com/en-us/azure/architecture/databases/idea/migrate-oracle-azure-iaas) · [to OD@A Exadata](https://learn.microsoft.com/en-us/azure/architecture/databases/idea/migrate-oracle-odaa-exadata) · [CAF Oracle scenario](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/oracle-on-azure/)
{{% /card %}}

{{% card title="8. VMware estate to Azure VMware Solution" icon="grid" %}}
AVS as a rehost target where the customer wants ESXi parity. Sibling specialization — engage the AVS team for the AVS-specific design; this repo covers the migration layer (Azure Migrate to AVS).
[AVS landing zone](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/azure-vmware-solution/architecture-landing-zone) · [migrate workloads](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/azure-vmware-solution/migration) · [example architectures](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/azure-vmware/example-architectures)
{{% /card %}}

{{% card title="9. SQL MI landing zone — foundation pattern" icon="grid" %}}
The prerequisite to pattern 2: subnet delegation, NSG rules, UDR, private DNS zone, hub-spoke peering, Defender for SQL, audit and LTR. Baseline table below.
[Hub-spoke topology](https://learn.microsoft.com/en-us/azure/architecture/networking/architecture/hub-spoke) · [Private Link and DNS at scale](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/azure-best-practices/private-link-and-dns-integration-at-scale)
{{% /card %}}

{{< /cards >}}

## SQL MI landing zone — required baseline

A dedicated section because SQL MI networking has more invariants than the other
PaaS databases. Every row here is checked by the service or by the auditor.

| Element | Required setting | Why |
|---|---|---|
| Subnet | Dedicated, delegated to `Microsoft.Sql/managedInstances` | Required by the service |
| Subnet size | ≥ /27, ≥ /26 recommended | Allows an in-place tier change without a rebuild |
| NSG | Allow management traffic per the published port list; default-deny otherwise | Required for service health |
| Route table | UDR for `0.0.0.0/0` to internet, or via NVA per service guidance | Required for management traffic egress |
| Private DNS zone | `privatelink.<region>.database.windows.net` linked to hub and spoke VNets | App-tier name resolution |
| Private Link / service endpoint policies | Endpoint-only access from app subnets | Security baseline |
| TDE | Service-managed, or CMK with Key Vault soft-delete and purge protection | A.3.3 and B.1.1 evidence |
| Backups | PITR ≥ 7 days; LTR per workload retention policy | Reliability and audit |
| Defender for SQL | Enabled at subscription scope | Security baseline |

See [Connectivity architecture — Azure SQL Managed Instance](https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/connectivity-architecture-overview) for the authoritative port list and topology.

## Assessment and wave planning inputs

The architecture choice is an output of the assessment, not an input. These are
the published anchors for that half of the work.

| Activity | Reference |
|---|---|
| Discovery and assessment | [About Azure Migrate](https://learn.microsoft.com/en-us/azure/migrate/migrate-services-overview) |
| Dependency analysis | [Dependency analysis in Azure Migrate](https://learn.microsoft.com/en-us/azure/migrate/concepts-dependency-visualization) |
| Right-sizing calculations | [Azure VM assessments in Azure Migrate](https://learn.microsoft.com/en-us/azure/migrate/concepts-assessment-calculation?view=migrate-classic) |
| Business case / TCO | [Business case in Azure Migrate](https://learn.microsoft.com/en-us/azure/migrate/concepts-business-case-calculation) |
| Wave planning | [Migration wave planning](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/migration-wave-planning) |
| Workload assessment | [Assess workloads for cloud migration](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/plan/assess-workloads-for-cloud-migration) |
| Execution | [Execute migration to cloud](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/execute-migration) |

{{% alert type="important" title="The migrate-classic moniker is not optional" %}}
The two Azure Migrate calculation pages require `?view=migrate-classic`. Without
it the URL returns **HTTP 200** and silently serves the Azure Migrate landing
page instead — so a link checker will pass while the reader lands on the wrong
document.
{{% /alert %}}

## Retired URLs — do not cite

These return HTTP 200 and redirect to different content, so they survive a naive
link check while delivering the wrong page. If an older HLD or case study of
yours cites one, update it before submitting evidence.

| Retired URL | Now serves |
|---|---|
| `architecture/reference-architectures/n-tier/n-tier-sql-server` | A generic databases landing page — the architecture is retired |
| `architecture/solution-ideas/articles/azure-vmware-solution-foundation-landing-zone` | CAF AVS enterprise-scale landing zone |
| `architecture/solution-ideas/articles/azure-vmware-solution-foundation-capacity` | CAF AVS enterprise-scale landing zone |
| `architecture/solution-ideas/articles/azure-vmware-solution-foundation-networking` | CAF AVS enterprise-scale landing zone |
| `azure-sql/migration-guides/managed-instance/sql-server-to-managed-instance-guide` | `/data-migration/sql-server/managed-instance/guide` |
| `mysql/migrate/how-to-decide-on-right-migration-tools` | A MySQL "what's new" page — the guidance is retired |
| `cloud-adoption-framework/migrate/assess` | `plan/assess-workloads-for-cloud-migration` |

## Step-by-step, per engagement

1. Identify the dominant workload class from the Assessment Report.
2. Pick the matching pattern from the catalogue above.
3. Open the linked Microsoft article and confirm it still says what you expect.
4. Branch the diagram and IaC stub into the engagement SharePoint.
5. Adapt for customer constraints: regions, sovereign cloud, existing landing zone.
6. Cite the pattern **by number and URL** in the HLD, and name its type
   (reference architecture, landing zone, solution idea) honestly.

## Reuse & contribute back

{{% alert type="tip" %}}
Built a new variant during your engagement — cross-tenant migration,
sovereign-cloud target, MI with Always Encrypted? Add a card and a one-page
write-up, with the Learn URL you verified. Open a PR.

If you find one of the links above has moved, fix it in the same PR and add the
old URL to the retired table. That table is the accumulated cost of everyone
else's dead links.
{{% /alert %}}
