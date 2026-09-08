---
title: "HLD Template"
description: "High-Level Design template for an Azure migration engagement."
weight: 10
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the HLD template](/templates/deliverables/hld-template.docx) — branded Word template with sectioned headings, italic guidance prompts, and a placeholder TOC.
{{% /alert %}}

## When to use this

Use the HLD template **after Assessment Report sign-off**, before LLD work begins. The HLD is the customer-facing target-state document the executive sponsor signs.

## HLD structure (sections)

1. **Executive summary** — drivers, target outcomes, scope, success metrics, key decisions
2. **Scope & out-of-scope** — workload list with in/out status, with reference back to Assessment Report
3. **Target-state architecture** — landing zone, hub-spoke topology, identity, connectivity, regions
4. **Per-workload-class architecture** — one section per class (IaaS rehost / SQL MI / SQL DB / SQL on VM / PostgreSQL Flex / MySQL Flex / Oracle / AVS) — citing the reference architecture pattern
5. **Data architecture** — data classification, encryption (TDE / CMK), backup & restore strategy, retention
6. **Security architecture** — Entra ID / managed identities, RBAC baseline, Defender for Cloud, private endpoints, network policy
7. **Operations architecture** — Azure Monitor / SQL Insights baselines, alerting, runbook automation, on-call rota
8. **Cost model** — TCO comparison vs source, AHB / RI / SP usage, dev-test pricing
9. **Migration strategy** — pattern per workload class (the 7 R's), wave structure, key dependencies
10. **Risks & assumptions** — top 10 risks with mitigation, top 10 assumptions with validation owner
11. **WAF-pillar design decisions** — numbered list of decisions tagged with WAF pillar, traceable to the WAF assessment
12. **Sign-off** — customer + partner signatures, decision register attached

## Inputs

| Section | Source |
|---|---|
| Executive summary | Qualification + workshop |
| Scope | Assessment Report |
| Architecture sketches | Workshop + reference architecture catalogue |
| Per-DB target tier | DMA / Azure Migrate Database assessment |
| Per-VM SKU | Azure Migrate Assessment |
| Risks | Workshop risk register |
| WAF design decisions | [WAF Assessment](/docs/engagement/waf-assessment/) |

## Reuse & contribute back

{{% alert type="tip" %}}
Found a section your customer always asks for that isn't in the template (e.g. a sustainability statement, a sovereignty appendix)? Open a PR.
{{% /alert %}}
