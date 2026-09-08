---
title: "A.2.1 – Service Delivery Methodology"
linkTitle: "2.1 Service Delivery Methodology"
description: "Evidence requirements for control A.2.1 – documented delivery methodology used on migration engagements."
weight: 30
---

## What the Auditor Checks

The auditor verifies that your organisation follows a **documented, repeatable delivery methodology** for migration engagements — not ad-hoc per project.

**Typical questions:**
- Is the delivery methodology documented?
- Is it actually used? (Evidence on real engagements)
- Does it cover the migration lifecycle: discovery → plan → build → migrate → hypercare?

---

## Required Evidence Checklist

| # | Evidence Item | Accepted Formats | Status |
|---|---|---|---|
| 1 | **Delivery methodology / playbook** | PDF, Word | ⬜ |
| 2 | **Standard SOW / contract template** | PDF, Word | ⬜ |
| 3 | **Project artefacts (anonymised)** — kickoff deck, weekly status report, closeout deck | PDF, PowerPoint | ⬜ |
| 4 | **Project plan template** (with migration-specific wave structure) | PDF, MS Project, Excel | ⬜ |
| 5 | **RACI** for migration engagements | PDF, Excel | ⬜ |

{{% alert type="tip" %}}
The Engagement Playbook in this repository — discovery workshop, WAF assessment, HLD / LLD / runbook templates — is itself strong evidence for this control. Reference it explicitly in your methodology document.
{{% /alert %}}

---

## Evidence Guidance

### Delivery Methodology

Should align to the **Cloud Adoption Framework — Migrate scenario** (Plan → Ready → Adopt → Govern → Secure → Manage). Map your methodology stages explicitly to CAF.

Cover at minimum:

- Discovery (Azure Migrate appliance, DMA, SSMA)
- Assessment & business case
- Architecture (HLD)
- Detailed design (LLD)
- Landing zone readiness
- Wave planning
- Pilot wave
- Production waves
- Cutover (per-wave runbook)
- Knowledge transfer
- Hypercare

### Project Artefacts

Auditors love **before / during / after** evidence. Provide:

- Kickoff deck (with scope, RACI, governance)
- Weekly status report (showing risks, issues, decisions)
- Closeout deck (with outcomes, lessons learned)

---

## Evidence Status

| Evidence Item | Owner | Due Date | Status | Notes |
|---|---|---|---|---|
| Delivery methodology | | | ⬜ | |
| SOW template | | | ⬜ | |
| Project artefacts (anonymised) | | | ⬜ | |
| Project plan template | | | ⬜ | |
| RACI | | | ⬜ | |

---

## Common Gaps

| Gap | Remediation |
|---|---|
| Methodology is a slide deck only | Convert into a documented playbook (Word / PDF) with revision history |
| No CAF alignment | Add a one-page mapping of your stages to CAF Migrate scenario activities |
| Project artefacts are from a non-migration engagement | Provide at least one set from a real migration |
