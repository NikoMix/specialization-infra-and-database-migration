---
title: "Runbook Template — Wave Plan + Cutover"
linkTitle: "Runbook Template"
description: "Migration runbook covering the wave plan and the T-14 → T-0 → T+14 cutover timeline with go/no-go gates and rollback decision tree."
weight: 30
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the runbook template](/templates/deliverables/runbook-template.docx) — branded Word template with wave plan tables, T-14 → T+14 cutover timeline, go/no-go gate checklist, and rollback decision tree.
{{% /alert %}}

## When to use this

The runbook has two parts you produce in sequence:

1. **Wave plan** — produced during HLD, covers the whole programme
2. **Cutover runbook** — produced per wave, covers one cutover weekend

## Part 1 — Wave plan

| Wave | Workload set | Risk tier | Dependencies | Owner | Target date |
|---|---|---|---|---|---|
| W0 (pilot) | Non-prod / low-impact | Low | None | | |
| W1 | Tier 3 production cluster A | Medium | None | | |
| W2 | Tier 2 production cluster B | Medium-High | W1 (shared DB) | | |
| W3 | Tier 1 production cluster C | High | W2 | | |
| Wn | … | | | | |

Wave plan rules:

- W0 is **always** non-prod and **never** has hard external dependencies.
- Group production workloads by **dependency cluster** — apps that share a DB move together.
- Leave at least 1 weekend gap between waves for steady-state observation.
- Tier-0 workloads are never in the same wave as Tier-3 workloads.

## Part 2 — Cutover runbook (T-14 → T-0 → T+14)

### T-14 (two weeks out)

- [ ] Customer change-management ticket raised
- [ ] Communication plan distributed (customer comms, end-user comms, downstream system owners)
- [ ] Rehearsal cutover completed in non-prod-equivalent target
- [ ] All open S1/S2 issues from previous wave closed or accepted
- [ ] DMS replication verified seeded for in-scope DBs (online migrations)
- [ ] Backup of source taken and verified restorable

### T-7 (one week out)

- [ ] Final go/no-go gate review (see gate checklist below)
- [ ] On-call rota confirmed for cutover weekend
- [ ] Rollback decision tree walked through with team
- [ ] War-room logistics confirmed (bridge, chat channel, runbook editable copy)

### T-1 (day before)

- [ ] Final DMS lag check — &lt; 5 min lag
- [ ] Source freeze window starts per the comms plan (no schema changes, no large batch jobs)
- [ ] Last backup taken and verified
- [ ] Team confirms readiness at the end-of-day check-in

### T-0 (cutover day)

| Time | Step | Owner | Verify |
|---|---|---|---|
| T+0:00 | Disable source application writes | App team | App health check shows read-only |
| T+0:15 | DMS — stop, final apply, complete | DBA lead | DMS state = completed, target row counts match |
| T+0:30 | Reseed sequences / identities on target | DBA lead | Spot-check sequence values |
| T+0:45 | Swap connection strings / DNS to target | App team | App config updated, DNS TTL respected |
| T+1:15 | App tier reconnects | App team | Health checks green |
| T+1:30 | Smoke tests | QA | All P1 tests pass |
| T+2:00 | Open to users | Comms lead | End-user notification sent |
| T+2:30 | Steady-state monitoring | Ops | Dashboards green for 30 min |

### T+1 (day after)

- [ ] Overnight monitoring report reviewed
- [ ] Any post-cutover findings logged and triaged
- [ ] Source environment placed in read-only "safety net" state

### T+7 (one week)

- [ ] Source environment decommission scheduled (or extended if needed)
- [ ] Hypercare metrics reviewed (see [Hypercare plan](/docs/engagement/deliverables/hypercare-plan-template/))

### T+14 (two weeks)

- [ ] Wave retrospective held — what went well / what to change for next wave
- [ ] Lessons-learned PR raised into this repo
- [ ] Source decommission executed (or scheduled if customer-led)

## Go / no-go gate checklist (T-7)

Hold a 30-minute call with all leads. Every box must be **green** to proceed.

| Gate | Owner | Green criteria |
|---|---|---|
| DMS / replication health | DBA lead | Lag &lt; 5 min, no errors in last 24 h |
| Backup verification | DBA lead | Latest source backup test-restored to scratch in last 7 days |
| Target environment readiness | Infra lead | All resources match LLD, smoke tests green |
| Network connectivity | Network lead | All required NSG / firewall changes deployed and tested |
| Customer change approval | Customer change lead | CAB approval recorded |
| On-call rota | Engagement lead | Named owner per role for the full window |
| Rollback plan | Engagement lead | Walked through &lt; 7 days ago, all owners confirm |
| Communication plan | Customer comms lead | Stakeholder list, drafts ready, send times scheduled |

## Rollback decision tree
1. **Detect** — automated alert OR smoke test fail OR customer escalation.

2. **Classify within 15 min**:
   - **S1 (cutover impossible / data integrity at risk)** → trigger rollback immediately
   - **S2 (functionality impaired but cutover salvageable)** → fix-forward with 60-min ceiling, then rollback if not resolved
   - **S3 (cosmetic / non-blocking)** → fix-forward post-cutover

3. **If rollback**:
   - Restore source connection strings / DNS
   - Re-enable source writes
   - Notify stakeholders per comms plan
   - Capture the failure in the runbook for the retro
   - Re-schedule cutover (typically next available change window)
## Reuse & contribute back

{{% alert type="tip" %}}
Found a rollback trigger you wish was in the tree? A T-14 task you always have to add? Open a PR.
{{% /alert %}}
