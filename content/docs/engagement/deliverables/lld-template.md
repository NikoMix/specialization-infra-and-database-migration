---
title: "LLD Template"
description: "Low-Level Design template covering per-resource specifications for an Azure migration engagement."
weight: 20
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the LLD template](/templates/deliverables/lld-template.docx) — branded Word template with sectioned per-resource specs and IaC scaffolding pointers.
{{% /alert %}}

## When to use this

Use the LLD template **after HLD sign-off** and before build begins. The LLD is the engineering document a competent Azure engineer can implement from without guessing.

## LLD structure

1. **Subscription topology** — subscription IDs, RG layout, tag taxonomy
2. **vNet / subnet IPAM** — per-vNet CIDR, per-subnet purpose, NSG ID, UDR ID
3. **DNS** — private DNS zones, conditional forwarders, vNet links
4. **Identity** — Entra ID groups, RBAC role assignments, managed identity IDs
5. **Per-VM spec** — SKU, OS image, disk layout (OS / data / log), Backup policy, ASR pairing
6. **Per-DB spec (SQL MI / DB / VM)** — service tier, compute generation, storage size, backup / LTR policy, Defender for SQL state, audit destination
7. **Per-DB spec (OSS PaaS)** — tier, HA mode, storage size, backup retention, networking
8. **Connectivity** — ExpressRoute circuit, peerings, VPN tunnels, route tables
9. **Monitoring & alerting** — Log Analytics workspace, DCR, alert rules, action groups, on-call schedule
10. **Backup & DR** — Recovery Services Vault, vault policies, geo-replication, restore drill cadence
11. **Naming conventions** — full resource naming standard
12. **Tag taxonomy** — required tags + values
13. **IaC entrypoints** — Bicep / Terraform module paths in the customer repo
14. **Acceptance tests** — per-resource validation steps

## Reuse & contribute back

{{% alert type="tip" %}}
Added a per-resource spec section that isn't in the template (e.g. Azure NetApp Files volumes, Application Gateway WAF policies)? Open a PR.
{{% /alert %}}
