---
title: "Frequently Asked Questions"
description: "Common questions from partners during the Infrastructure and Database Migration to Microsoft Azure Advanced Specialization engagement."
weight: 110
---

## Pre-Qualification

### How do I know if we already meet the ACR thresholds?

Check **Partner Center → Insights → Azure Revenue** and filter by the last 3 months. Note that Partner Center data typically lags by **2–4 weeks**, so plan accordingly. Your PDM can provide a more current view on request.

### Can we count ACR from multiple subscription types (CSP, DPOR, PAL)?

Yes. All three eligible association types count: **DPOR**, **PAL**, and **CSP**. A single customer may have multiple association types, but only counts as one unique customer for the diversity requirement.

### We have the Infrastructure (Azure) designation but not Data & AI. Is that enough?

Confirm with your PDM and against the official audit guide. For most cycles either designation can qualify — but the rules can vary year-on-year, so do not assume.

### Can a single individual's certifications count towards the five-person minimum if they hold multiple certs?

No. The requirement is **five unique individuals**, each holding at least one of the required certifications. One person holding all four counts as one individual.

---

## Audit Process

### How long does the audit take?

For well-prepared partners, the full process from audit request to badge publication is typically **6–8 weeks**. Unprepared partners who need to gather evidence during the audit process typically take **12–16 weeks**.

### What format does the auditor want evidence in?

Auditors generally accept **PDF, Word, Excel, and PowerPoint** documents. Screenshots should be exported as PDF where possible. All documents should be clearly named with control references (e.g., `B.3.1_CertificationMapping_v2.pdf`).

### What happens if we fail the audit?

You will receive a **remediation report** itemising the specific controls and gaps. You have approximately **30 days** to address and resubmit findings. If you fail to remediate in time, you may need to restart the audit process.

### Can we anonymise customer names in case studies and references?

Yes, for internal audit documents. However, the auditor may verify customer references directly with Microsoft Partner Center data. Work with your PDM to understand what level of anonymisation is acceptable.

### Is the audit conducted in English?

The audit is conducted in **English** by default. Some audit firms may offer interviews in other languages — confirm with your assigned auditor at kickoff.

---

## Migration Delivery

### Which migration assessment tool should we use — MAP, Azure Migrate, or DMA?

- **MAP Toolkit** — legacy, useful for very large heterogeneous discoveries without an Azure landing zone yet. Mostly superseded by Azure Migrate.
- **Azure Migrate (Discovery and Assessment)** — the default for any in-flight engagement. Appliance-based, agentless for VMware, includes business case + dependency analysis.
- **DMA (Data Migration Assistant)** — standalone, for SQL Server compatibility and performance assessment. Increasingly surfaced inside Azure Migrate's database assessment.
- **SSMA (SQL Server Migration Assistant)** — for heterogeneous source engines (Oracle, MySQL, DB2, Sybase, Access).

In practice: lead with **Azure Migrate** for the estate, **DMA** for SQL Server, **SSMA** for non-SQL sources.

### When do we pick Azure SQL Managed Instance vs Azure SQL Database vs SQL on Azure VM?

| Pick | When |
|---|---|
| Azure SQL Managed Instance | The customer needs SQL Server feature parity (SQL Agent, cross-DB queries, CLR, Service Broker, linked servers) but wants PaaS |
| Azure SQL Database | Single-database, modern app, willing to refactor / fix DMA findings, wants elastic scaling |
| SQL Server on Azure VM | Hard incompatibilities (FILESTREAM, Replication topologies, FCI, specific trace flags) or short-term lift-and-shift before refactor |

### What's the safest wave plan default for a multi-wave programme?

Start with **W0 = non-prod and low-business-impact systems** to validate the landing zone, then group production waves by **dependency cluster** (apps that talk to the same databases move together). Never put a high-RPO production database in W0.

### How do we minimise downtime for SQL Server cutover?

Use **DMS online migration** for SQL MI / SQL DB. The continuous replication catches up after the initial seed, so the cutover window is reduced to minutes (final delta apply + sequence/identity reseed + DNS / connection-string swap). Validate with a **rehearsal cutover** at least once before the real cutover weekend.

### Are we eligible for Azure Migrate and Modernize (AMMP) funding?

Often yes, especially for SQL migration and Windows Server migration. AMMP is the renamed/successor program for what used to be ECIF for migration. Confirm with your PDM — funding rules change periodically and depend on the customer size and ACR commitment.

---

## Evidence

### What counts as proof of a customer satisfaction survey?

Accepted formats include exported survey results from Microsoft Forms / SurveyMonkey / Qualtrics, CSAT data from your CRM (anonymised if needed), email correspondence confirming satisfaction scores, and reference letters from customers. The auditor is looking for a **systematic process**, not a one-off survey.

### Do we need ISO 27001 for the security control (A.3.3)?

ISO 27001 is the gold standard and will satisfy the security control. Equivalent evidence is accepted, including SOC 2 Type II, or an internal information security policy documented to a recognised framework (NIST, CIS) with evidence the policy is actively maintained.

### What if a certification is expiring soon?

Certifications must be **active at the time of audit submission**. If a certification expires during the audit process, have the individual renew it. Microsoft certifications typically have a 2-year validity and can be renewed via the free Microsoft Learn renewal exam.

### Our case study customer doesn't want to be named — is that a problem?

No. Anonymise as "Customer A — financial services — UK" or similar. The auditor will check that the engagement is real (typically by cross-referencing Partner Center ACR data), not that the customer is publicly named.

---

## Post-Specialization

### How long is the Advanced Specialization valid?

Advanced Specializations are valid for **one year** and must be renewed annually. The renewal process includes a re-audit or a lighter evidence update, depending on Microsoft's renewal policy at the time.

### Where does the specialization badge appear?

The badge appears on your **Microsoft AppSource partner profile**, in **Microsoft Partner Finder**, and can be downloaded from Partner Center for use on your website and marketing materials.

### Are there additional benefits beyond the badge?

Yes. Benefits typically include co-sell priority for migration scenarios, AMMP eligibility, partner-funded marketing opportunities, and access to Microsoft-led GTM programmes.

{{% alert type="note" %}}
Benefits and programmes change periodically. Confirm current benefits with your PDM or on the [Microsoft Partner Network benefits page](https://partner.microsoft.com/en-us/partnership/partner-network/benefits).
{{% /alert %}}

