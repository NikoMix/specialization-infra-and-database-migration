---
title: "Discovery Workshop"
description: "Three-day discovery workshop covering estate walkthrough, target-state architecture sketch, and wave plan draft."
weight: 30
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the workshop deck](/templates/engagement/discovery-workshop-deck.pptx) and [📄 the workshop workbook](/templates/engagement/discovery-workshop-workbook.xlsx). Use them for the on-site / virtual sessions.
{{% /alert %}}

## When to use this

Run the discovery workshop **after qualification go-no-go**, with the customer technical leads, application owners, network team, DBA team, and a Microsoft PDM where possible.

## Inputs you need from the customer

| # | Input | Source | Format |
|---|---|---|---|
| 1 | Completed [qualification questionnaire](/docs/engagement/qualification-questionnaire/) | Customer technical lead | Word |
| 2 | Latest CMDB / inventory export | Customer infra team | CSV / Excel |
| 3 | Network topology diagram | Customer network team | PDF / Visio |
| 4 | Existing Azure tenant ID & subscription list | Customer cloud lead | Email |
| 5 | Application-to-database dependency map (if any) | Customer architecture | PDF / spreadsheet |

## Three-day workshop agenda

### Day 1 — Estate walkthrough & assessment plan

- Estate inventory walkthrough (CMDB import + gap discussion)
- Application criticality classification (Tier 0 / 1 / 2 / 3)
- Plan Azure Migrate appliance deployment (where, what scope, agent vs agentless)
- Plan DMA / SSMA database scan (which instances, what schedule)
- Identify quick-win pilot workload (W0 candidate)

### Day 2 — Target-state strategy

- Walk the 7 R's matrix per workload class (Rehost / Replatform / Refactor / Retire / Retain; Repurchase / Rebuild flagged)
- Landing zone gap analysis (existing → ALZ-compliant target)
- Sketch target-state architecture for top 3 workload classes
- Identify SQL MI subnet / private DNS / hub-spoke needs

### Day 3 — Wave plan, risks, next steps

- Draft wave plan (W0 = pilot non-prod, W1..Wn = production by dependency cluster)
- Risk register (top 10 risks, owner, mitigation)
- Define discovery output deliverables (assessment report, business case, target architecture, draft wave plan)
- Agree on engagement shape & next-step proposal

## Step-by-step (facilitator playbook)
1. **2 weeks before:** confirm attendees, send pre-read (qualification questionnaire + Azure Migrate primer).

2. **1 week before:** dry-run the agenda internally; assign facilitators per session.

3. **Day -1:** confirm room / Teams, verify customer pre-read completion, prep whiteboard / Miro.

4. **During workshop:** capture decisions and questions in the workbook (don't rely on memory).

5. **Day +2:** publish workshop notes + draft assessment plan to the customer.

6. **Week +1:** complete Azure Migrate appliance setup and DMA scans; book a follow-up to present findings.
## Output: customer-ready deliverable

A workshop output pack containing:

1. Annotated estate inventory
2. Application classification matrix
3. Target-state architecture sketch (3 patterns)
4. Draft wave plan
5. Risk register
6. Next-step proposal (discovery → build & migrate SOW)

## Reuse & contribute back

{{% alert type="tip" %}}
Spotted a workshop activity that consistently runs over time, or one your customer always asks for that isn't in the deck? Open a PR against the deck file and this MDX page.
{{% /alert %}}
