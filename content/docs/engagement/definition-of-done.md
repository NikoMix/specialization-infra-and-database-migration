---
title: "Definition of Done"
description: "Exit criteria for an Infrastructure and Database Migration to Azure engagement."
weight: 80
---

{{% alert type="tip" title="Download the workfile" %}}
[📄 Download the definition-of-done sign-off](/templates/engagement/definition-of-done.docx) — branded Word version for customer signature.
{{% /alert %}}

## When to use this

Use the Definition of Done at **engagement kickoff** (to set expectations) and at **engagement close** (to obtain customer sign-off and trigger commercial closeout).

## Definition of Done — exit criteria

The engagement is **Done** when, and only when, all of the following are true.

### Migration completion

- [ ] 100% of in-scope workloads are migrated to Azure per the agreed wave plan
- [ ] Out-of-scope workloads explicitly documented and signed off as out-of-scope
- [ ] Source decommissioning plan handed over (partner is not necessarily executing it)

### Steady-state validation

- [ ] All migrated workloads have been in steady state in Azure for the agreed hypercare duration (typically 2–4 weeks)
- [ ] No outstanding S1 incidents
- [ ] All S2 incidents have an owner + remediation plan or have been formally accepted by the customer

### Operational handover

- [ ] Operational Readiness Review (ORR) signed by customer operations lead
- [ ] Knowledge transfer plan completed; customer team certified per KT-plan acceptance criteria
- [ ] Runbooks (operate / patch / restore / failover) handed over and rehearsed at least once with the customer team

### Documentation

- [ ] Final HLD, LLD, and runbooks updated to as-built and stored in the customer's SharePoint
- [ ] Final wave-by-wave cutover reports archived
- [ ] Post-implementation review (PIR) document signed by customer sponsor

### Audit-evidence loop

- [ ] Anonymised engagement artifacts captured for partner's audit pack (B.1.1, B.4.2 evidence)
- [ ] Lessons-learned PR raised into this repo (innersource contribution)

### Commercial

- [ ] Final invoice issued and acknowledged
- [ ] Customer reference / testimonial requested (A.3.1)
- [ ] CSAT / NPS survey sent
- [ ] AMMP funding closeout (if applicable)

## Customer sign-off

| Role | Name | Signature | Date |
|---|---|---|---|
| Customer Executive Sponsor | | | |
| Customer Operations Lead | | | |
| Partner Engagement Lead | | | |
| Partner Practice Lead | | | |

## Reuse & contribute back

{{% alert type="tip" %}}
Found an exit criterion that consistently slips ("we always forget the source DNS decommission") or one that's overkill for small engagements? Open a PR with size-band variants.
{{% /alert %}}
