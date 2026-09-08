---
title: "Content Governance"
description: "Lifecycle, endorsers, and review cadence for content in this repository."
weight: 20
---

## Content lifecycle

Every piece of content in this repository moves through these states.

| State | Meaning | Visible in repo as |
|---|---|---|
| **Draft** | Newly added, not yet reviewed by a practice lead | PR open, or merged with a `draft:` prefix in the page title |
| **Reviewed** | Peer-reviewed by another consultant in the practice | Merged, no banner |
| **Endorsed** | Endorsed by the relevant practice lead — safe to use on customer engagements as-is | Page contains an "Endorsed" Aside at the top with date + endorser |
| **Deprecated** | Superseded by newer content; left in place for traceability for at least 6 months | Page contains a "Deprecated" Aside at the top with date + replacement link |

## Who endorses what

| Content area | Endorser |
|---|---|
| Module A controls | Audit / compliance practice lead |
| Module B controls | Audit / compliance practice lead |
| Engagement playbook | Migration architect practice lead |
| Deliverable templates | Migration architect practice lead + DBA practice lead jointly |
| Reference architectures | Migration architect practice lead |
| Innersource governance | Practice operations lead |
| Workflows / build | Platform / CI lead |

## Review cadence

| Cadence | What |
|---|---|
| Per PR | Peer review (3-day SLA) |
| Monthly | Practice lead review of `Draft` content — promote to `Endorsed` or send back |
| Quarterly | Review all `Endorsed` content for staleness (Azure service updates, audit guide updates) |
| Annually | Full audit-pack walkthrough ahead of the next audit cycle |

## Deprecation policy

When superseding a page or template:

1. Add the `Deprecated` Aside at the top of the old page with a link to the new one.
2. Add a redirect from the old slug to the new one if the URL changed.
3. Keep the old page in the repo for at least 6 months.
4. Remove after 6 months if no incoming links remain.

## Working with the auto-created GitHub Issues

The `Create Audit Engagement Issues` workflow creates one issue per control per audit cycle. The issue text is the same evidence checklist as the MDX page.

{{% alert type="warning" %}}
When you change an evidence checklist on an MDX page, you **must** also update the corresponding section in `.github/scripts/create-issues.sh`. The doc and the issue are a single source of truth in two forms. PRs that change one without the other are blocked at review.
{{% /alert %}}
