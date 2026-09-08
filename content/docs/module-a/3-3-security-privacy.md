---
title: "A.3.3 – Security & Privacy"
linkTitle: "3.3 Security & Privacy"
description: "Evidence requirements for control A.3.3 – information security policy, data protection practices, and GDPR/privacy compliance."
weight: 70
---

## What the Auditor Checks

The auditor verifies that your organisation has **documented information security and data protection policies** in place, that staff are aware of them, and that they are actively maintained.

**Typical questions:**
- Is there a written information security policy?
- How is customer data protected during and after migration engagements?
- Is there a process for managing data breaches?
- Is the organisation compliant with applicable data protection law (e.g., GDPR)?

---

## Required Evidence Checklist

| # | Evidence Item | Accepted Formats | Status |
|---|---|---|---|
| 1 | **Information Security Policy** | PDF, Word | ⬜ |
| 2 | **Data Protection / Privacy Policy** | PDF, Word | ⬜ |
| 3 | **Data Processing Agreement (DPA) template** used with customers | PDF, Word | ⬜ |
| 4 | **Data Breach Response Procedure** | PDF, Word | ⬜ |
| 5 | **Evidence of staff security awareness** (training records or communications) | PDF, Excel | ⬜ |
| 6 | **ISO 27001 certificate** *(if applicable — fully satisfies this control)* | PDF | ⬜ |

{{% alert type="tip" %}}
**ISO 27001** or **SOC 2 Type II** certification will fully satisfy this control. Submit the certificate and a brief scope statement. No additional evidence is required.
{{% /alert %}}

---

## Evidence Guidance

### Information Security Policy

The policy should reference a recognised framework (NIST CSF, CIS Controls, ISO 27001, Cyber Essentials) and cover:

- **Access control** — who can access what systems and data, and how
- **Password and authentication standards** — MFA requirements, password complexity
- **Device management** — BYOD policy, MDM, encryption requirements
- **Data classification** — how data is categorised (Public, Internal, Confidential, Restricted)
- **Incident response** — how security incidents are reported and escalated
- **Third-party risk** — how supplier security is managed
- **Review cadence** — policy reviewed at least annually

### Data Protection Policy

Should cover:

- Lawful basis for processing personal data
- Data retention and deletion schedules
- Subject access request (SAR) process
- Cross-border data transfer controls (especially relevant for EU/UK organisations)
- Privacy by design principles applied to customer migration projects (anonymise dumps, restrict access to production data)

### Migration-specific privacy considerations

Migration engagements often touch **production data**. Document:

- How DB exports / BACPACs are stored and disposed
- How non-prod restore copies are scrubbed of PII
- How temporary connection strings and secrets are rotated post-cutover

### Data Breach Procedure

Must cover:

1. Detection and initial assessment
2. Containment actions
3. Notification to supervisory authority (e.g., ICO in UK, within 72 hours under GDPR)
4. Notification to affected data subjects
5. Post-incident review and corrective action

---

## Evidence Status

| Evidence Item | Owner | Due Date | Status | Notes |
|---|---|---|---|---|
| Information Security Policy | | | ⬜ | |
| Data Protection / Privacy Policy | | | ⬜ | |
| DPA template | | | ⬜ | |
| Data Breach Response Procedure | | | ⬜ | |
| Staff training records | | | ⬜ | |

---

## Common Gaps

| Gap | Remediation |
|---|---|
| Policy never mentions migration data handling | Add an annex covering BACPAC storage, non-prod restore scrubbing, secret rotation |
| No DPA template | Use a standard DPA template or have a legal advisor draft a one-page version |
| No staff training records | Run a 30-minute security awareness session and record attendance; use Microsoft Defender Training (free with M365) |
| No data breach procedure | A one-page procedure covering the 5 steps above is sufficient for most auditors |
| GDPR compliance not addressed | Add a GDPR section to the data protection policy; register with ICO (UK) if not already done |
