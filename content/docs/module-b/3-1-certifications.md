---
title: "B.3.1 – Certifications"
linkTitle: "3.1 Certifications"
description: "Evidence requirements for control B.3.1 – certified individuals covering Azure administration, architecture, and database administration."
weight: 40
---

## What the Auditor Checks

The auditor verifies that your organisation has **at least five unique individuals** holding the required Microsoft certifications, with each certification represented by at least one individual.

**Typical questions:**
- How many unique individuals hold the required certifications?
- Are all certifications **active** at the audit submission date?
- Are individuals employees / sub-contractors of your organisation?

---

## Required Evidence Checklist

| # | Evidence Item | Accepted Formats | Status |
|---|---|---|---|
| 1 | **Microsoft Learn transcripts** for each individual | PDF | ⬜ |
| 2 | **Certification mapping table** (Name → Cert → Expiry → Verify link) | PDF, Excel | ⬜ |
| 3 | **Employment / engagement evidence** linking each individual to your organisation | PDF | ⬜ |

{{% alert type="tip" %}}
Each individual can publish a verification link from Microsoft Learn. Include the URL in the mapping table — the auditor will spot-check.
{{% /alert %}}

{{% alert type="warning" title="TODO confirm from official guide" %}}
Required certification list and minimum holder count must be verified against the latest official audit guide. The working set below — AZ-104, AZ-305, DP-300 (+ AZ-800/AZ-801) and ≥ 5 individuals — is the partner team's best understanding pending verification.
{{% /alert %}}

---

## Required Certifications (working assumption)

| Certification | Exam Code | Why required |
|---|---|---|
| Azure Administrator Associate | AZ-104 | Day-to-day Azure ops for migrated workloads |
| Azure Solutions Architect Expert | AZ-305 | Target architecture and landing zone design |
| Azure Database Administrator Associate | DP-300 | SQL MI / DB / OSS DB PaaS operations |
| Windows Server Hybrid Administrator (recommended) | AZ-800 / AZ-801 | Hybrid + lift-and-shift Windows server scenarios |

Optional but valued:

| Certification | Exam Code | Why valued |
|---|---|---|
| DevOps Engineer Expert | AZ-400 | IaC for landing zone, automated runbooks |
| Cybersecurity Architect Expert | SC-100 | Secure migration design |

---

## Certification Mapping Template

| Individual | Role | AZ-104 | AZ-305 | DP-300 | AZ-800/801 | Expiry (earliest) | Verify URL |
|---|---|:---:|:---:|:---:|:---:|---|---|
| | Migration architect | | | | | | |
| | Lead DBA | | | | | | |
| | Infrastructure engineer | | | | | | |
| | Cutover lead | | | | | | |
| | Cloud ops engineer | | | | | | |

> ✅ = holds cert (active), ⬜ = does not hold.

---

## Evidence Status

| Evidence Item | Owner | Due Date | Status | Notes |
|---|---|---|---|---|
| Microsoft Learn transcripts collected | | | ⬜ | |
| Certification mapping table | | | ⬜ | |
| Employment evidence | | | ⬜ | |

---

## Common Gaps

| Gap | Remediation |
|---|---|
| One cert held by no individual | Identify the strongest candidate and schedule the exam; renewal exams are free on Microsoft Learn |
| Cert expires before audit date | Renew now — typically 1–2 days of study for the free renewal exam |
| Only 4 individuals — fewer than 5 | Have an additional team member pass any one of the required certs |
| Mapping table doesn't list verify URLs | Add the Microsoft Learn verify URL per individual — auditors spot-check |
