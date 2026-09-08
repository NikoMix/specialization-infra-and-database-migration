---
title: "Knowledge Transfer Plan Template"
linkTitle: "KT Plan Template"
description: "KT plan template for handing over operational ownership of migrated workloads."
weight: 40
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the KT plan template](/templates/deliverables/kt-plan-template.docx).
{{% /alert %}}

## When to use this

Start the KT plan **at HLD sign-off** so the customer team can shadow during build. Execute the KT sessions through build and migrate. Sign off on KT acceptance before hypercare ends.

## KT plan structure

1. **KT scope** — what's in scope (target state) and what's not (source DC, legacy operations)
2. **Audience** — per-role: SQL DBA, OSS DBA, infra ops, network, identity, monitoring & SRE
3. **Sessions** — agenda per session, owner, target audience, duration
4. **Hands-on labs** — restore drill, failover drill, scale up/down, RBAC change, secret rotation
5. **Runbooks handed over** — operate / patch / backup-restore / failover / scale / incident response
6. **Acceptance criteria** — per role: completed labs, signed-off competency
7. **Sign-off** — customer ops lead acknowledges KT acceptance

## Session catalogue (default)

| # | Session | Audience | Duration |
|---|---|---|---|
| 1 | Azure landing zone tour | All | 60 min |
| 2 | Azure SQL MI operate-and-patch | DBA | 90 min |
| 3 | Azure SQL DB operate-and-patch | DBA | 60 min |
| 4 | OSS DB PaaS operate-and-patch | DBA | 60 min |
| 5 | Azure VM operate (Update Manager, Defender, Backup) | Infra ops | 90 min |
| 6 | Azure Monitor & SQL Insights | SRE | 60 min |
| 7 | Identity & RBAC operations | Identity / security | 60 min |
| 8 | Backup & restore drill (hands-on lab) | DBA + Infra ops | 90 min |
| 9 | DR failover drill (hands-on lab) | DBA + Infra ops | 90 min |
| 10 | Incident response walkthrough | All | 60 min |

## Acceptance criteria template

| Role | Acceptance criteria |
|---|---|
| DBA | Successfully performs PITR restore, scale change, failover drill |
| Infra ops | Successfully performs VM patch, restore-from-backup, scale change |
| SRE | Demonstrates dashboard navigation, alert acknowledgement, runbook lookup |
| Identity | Performs RBAC role assignment + revocation, conditional access change |

## Reuse & contribute back

{{% alert type="tip" %}}
Found a hands-on lab that consistently fails or one that you wish you'd run? Open a PR with the lab steps.
{{% /alert %}}
