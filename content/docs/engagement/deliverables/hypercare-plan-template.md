---
title: "Hypercare Plan Template"
description: "Post-cutover hypercare plan covering SLA, on-call rota, triage flow, and exit criteria."
weight: 50
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the hypercare plan template](/templates/deliverables/hypercare-plan-template.docx).
{{% /alert %}}

## When to use this

Use the hypercare plan template **before the first production wave cutover** so the on-call rota and triage flow are agreed when production load first hits the migrated workloads. Execute through the agreed hypercare duration (typically 2–4 weeks per wave). Exit on signed-off exit criteria.

## Hypercare plan structure

1. **Duration** — start (cutover T+0) → end (exit-criteria sign-off, typically T+14 to T+28)
2. **Coverage hours** — business hours / 24x7 (per workload tier)
3. **SLA** — response & resolution targets per severity (S1 / S2 / S3 / S4)
4. **On-call rota** — partner and customer named contacts per shift
5. **Triage flow** — detection → classification → escalation → resolution → post-mortem
6. **Comms channels** — incident bridge, chat channel, status page
7. **Daily check-in cadence** — 15-min standup for the first week, 2x weekly thereafter
8. **Metrics tracked** — incident count, resolution time, SLA adherence
9. **Exit criteria** — what must be true to close hypercare

## SLA defaults

| Severity | Definition | Response | Resolution target |
|---|---|---|---|
| S1 | Production down / data loss risk | 15 min | 4 hours |
| S2 | Major function degraded | 30 min | 8 hours |
| S3 | Minor function degraded / workaround exists | 4 hours | 2 business days |
| S4 | Cosmetic / question | 1 business day | 5 business days |

## Exit criteria

- [ ] Zero S1 incidents in the trailing 7 days
- [ ] All S2 incidents have a permanent resolution OR a customer-accepted workaround
- [ ] Operational dashboards green for trailing 7 days
- [ ] KT acceptance signed (see [KT plan](/docs/engagement/deliverables/kt-plan-template/))
- [ ] Customer ops lead confirms readiness to assume primary support
- [ ] Lessons-learned PR raised into this repo

## Reuse & contribute back

{{% alert type="tip" %}}
Found an SLA tier that consistently mismatches reality, or an exit criterion you've had to argue with customers about? Open a PR.
{{% /alert %}}
