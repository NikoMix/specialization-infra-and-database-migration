---
title: "Contributing (Innersource)"
linkTitle: "Contributing"
description: "How consultants contribute back improvements to this repository."
weight: 10
---

This page summarises the innersource contribution model. The full version lives at [CONTRIBUTING.md](https://github.com/NikoMix/specialization-infra-and-database-migration/blob/main/CONTRIBUTING.md) at the repo root.

## Why innersource?

Every consultant who runs a migration engagement learns things that the next consultant would have wanted to know. Innersource is the loop that turns those learnings into permanent repo improvements — so consultant N+1 starts ahead of where consultant N started.

## What to contribute

- **Control evidence guidance** — clarifications, missing tips, regional variants
- **Engagement templates** — improved Word / PowerPoint / Excel workfiles
- **Reference architectures** — new patterns observed in the field
- **Lessons learned** — short post-engagement notes
- **Audit feedback** — what the auditor actually asked vs. what we predicted

## Workflow at a glance

1. **Open an issue first** using one of the templates under `.github/ISSUE_TEMPLATE/`.
2. **Branch from `main`** using the naming convention `<type>/<short-slug>`.
3. **One change per PR.**
4. **Fill in the PR template** completely — including the engagement phase the improvement maps to.
5. **Review SLA — 3 business days** target.

## Where things live

| Content area | Path | Owner |
|---|---|---|
| Module A controls | `src/content/docs/module-a/` | Audit / compliance practice lead |
| Module B controls | `src/content/docs/module-b/` | Audit / compliance practice lead |
| Engagement playbook | `src/content/docs/engagement/` | Migration architect practice lead |
| Innersource governance | `src/content/docs/innersource/` | Practice operations lead |
| Workfiles | `public/templates/` | Engagement playbook owner per file |
| Issue automation | `.github/scripts/create-issues.sh` | Audit / compliance practice lead |

{{% alert type="tip" %}}
Pair every evidence-checklist change in MDX with a matching change to `.github/scripts/create-issues.sh` so the auto-created GitHub Issues stay aligned. They are a single source of truth in two forms.
{{% /alert %}}
