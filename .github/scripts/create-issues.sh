#!/usr/bin/env bash
# create-issues.sh
# Creates all audit engagement issues for the Infrastructure and Database Migration
# to Microsoft Azure Advanced Specialization. Skips any issue whose title already
# exists (open or closed) to avoid duplicates across re-runs.
#
# Environment variables expected:
#   GH_TOKEN     - GitHub token with issues:write permission
#   CYCLE_LABEL  - e.g. "audit-2026"
#   MILESTONE    - milestone title (e.g. "Audit 2026") — passed by title for safety
#   REPO         - owner/repo

set -euo pipefail

# ─── helpers ──────────────────────────────────────────────────────────────────
create_issue() {
  local title="$1"
  local labels="$2"
  local body="$3"

  # Dedup check: list all issues with this cycle's label and compare titles locally.
  local existing
  existing=$(gh issue list \
    --repo "$REPO" \
    --state all \
    --label "$CYCLE_LABEL" \
    --limit 200 \
    --json title \
    --jq "[.[] | select(.title == \"$title\")] | length")

  if [ "${existing:-0}" -gt 0 ]; then
    echo "⏭  Skipping (exists): $title"
    return
  fi

  gh issue create \
    --repo "$REPO" \
    --title "$title" \
    --label "$labels" \
    --milestone "$MILESTONE" \
    --body "$body"

  echo "✅ Created: $title"
}

# ─── Pre-Qualification Gate ───────────────────────────────────────────────────
create_issue \
  "🎯 Pre-Qualification Gate" \
  "pre-qualification,$CYCLE_LABEL" \
  "## Pre-Qualification Gate

Confirm all pre-qualification requirements are met **before** requesting the audit from Partner Center.
Once every checkbox is ticked, close this issue and proceed to request the audit.

📖 See the Pre-Qualification Requirements page in the published docs site.

---

### 1 – Solutions Partner Designation

- [ ] Active **Solutions Partner for Infrastructure (Azure)** and/or **Data & AI (Azure)** confirmed in Partner Center
- [ ] Screenshot of active designation exported from Partner Center → Overview → Membership

---

### 2a – ACR Pillar 1: IaaS Migration

- [ ] ACR for IaaS / compute migration confirmed in Partner Center → Insights → Azure Revenue
- [ ] ACR figure verified with PDM (data may lag 2–4 weeks)
- [ ] Partner Center ACR export saved for evidence

### 2b – ACR Pillar 2: Azure SQL Family (SQL DB / SQL MI / SQL on Azure VM)

- [ ] ACR for Azure SQL family confirmed
- [ ] ACR figure verified with PDM

### 2c – ACR Pillar 3: Open-Source DB PaaS (PostgreSQL Flex / MySQL Flex)

- [ ] ACR for Azure Database for PostgreSQL / MySQL Flexible Server confirmed
- [ ] ACR figure verified with PDM

> ⚠️ TODO confirm pillar definitions and thresholds against the official audit guide.

### 2d – Customer Diversity

- [ ] At least 3 unique customers contributing ACR via DPOR, PAL, or CSP

---

### 3 – Certifications (≥ 5 individuals)

- [ ] **AZ-104** Azure Administrator Associate held by at least one person
- [ ] **AZ-305** Azure Solutions Architect Expert held by at least one person
- [ ] **DP-300** Azure Database Administrator Associate held by at least one person
- [ ] (Recommended) **AZ-800/AZ-801** Hybrid Administrator held by at least one person
- [ ] Total of ≥ 5 certified individuals

---

### 4 – Audit Requested

- [ ] Audit requested via Partner Center → Benefits → Advanced Specializations
- [ ] Auditor introductory email received
"

# ─── Module A ─────────────────────────────────────────────────────────────────
create_issue "📋 A.1.1 – Organisational Data" "module-a,$CYCLE_LABEL" "## A.1.1 – Organisational Data

- [ ] Certificate of Incorporation
- [ ] Company registration number visible
- [ ] Organisational chart with reporting lines
- [ ] List of key personnel (names, titles, responsibilities)
- [ ] Registered address matching official records
"

create_issue "📋 A.1.2 – Financial Documentation" "module-a,$CYCLE_LABEL" "## A.1.2 – Financial Documentation

- [ ] Latest annual financial statements
- [ ] Professional indemnity insurance certificate (in date)
- [ ] Evidence of going-concern status
"

create_issue "📋 A.2.1 – Service Delivery Methodology" "module-a,$CYCLE_LABEL" "## A.2.1 – Service Delivery Methodology

- [ ] Documented delivery methodology / playbook
- [ ] Standard SOW template
- [ ] Sample project artefacts (anonymised) — kickoff deck, status report, closeout deck
"

create_issue "📋 A.2.2 – Quality Management" "module-a,$CYCLE_LABEL" "## A.2.2 – Quality Management

- [ ] QMS policy
- [ ] CSAT/quality process documentation
- [ ] Escalation procedure
- [ ] ISO 9001 cert (if applicable)
"

create_issue "📋 A.3.1 – Customer Satisfaction" "module-a,$CYCLE_LABEL" "## A.3.1 – Customer Satisfaction

- [ ] CSAT or NPS results from recent engagements
- [ ] Customer references / testimonials
- [ ] Survey process documentation
"

create_issue "📋 A.3.2 – Complaint Handling" "module-a,$CYCLE_LABEL" "## A.3.2 – Complaint Handling

- [ ] Complaint register
- [ ] At least one resolved case with root cause analysis
- [ ] Documented escalation procedure
"

create_issue "📋 A.3.3 – Security & Privacy" "module-a,$CYCLE_LABEL" "## A.3.3 – Security & Privacy

- [ ] Information security policy
- [ ] Data protection / privacy policy
- [ ] Data Processing Agreement template
- [ ] Data breach response procedure
- [ ] Staff security awareness training evidence
- [ ] ISO 27001 / SOC 2 cert (if applicable)
"

# ─── Module B ─────────────────────────────────────────────────────────────────
create_issue "🛠 B.1.1 – Migration Delivery Capability" "module-b,$CYCLE_LABEL" "## B.1.1 – Migration Delivery Capability

- [ ] At least 2 anonymised migration case studies (rehost / replatform / refactor)
- [ ] Architecture diagrams from delivered migrations
- [ ] Capability statement listing services delivered (Azure Migrate, DMS, SQL MI, OSS DB PaaS, ASR, Backup)
- [ ] Sample deliverables (HLD, LLD, runbook, KT plan, hypercare plan — anonymised)
- [ ] Mapping of Azure services to case studies
"

create_issue "🛠 B.2.1 – ACR Performance (3 pillars)" "module-b,$CYCLE_LABEL" "## B.2.1 – ACR Performance

- [ ] Partner Center ACR export (last 3 months, all pillars)
- [ ] Pillar breakdown annotated (IaaS migration / Azure SQL family / OSS DB PaaS)
- [ ] Association type evidence (DPOR / PAL / CSP)
- [ ] PDM-confirmed ACR summary (if near threshold)
"

create_issue "🛠 B.2.2 – Customer Diversity" "module-b,$CYCLE_LABEL" "## B.2.2 – Customer Diversity

- [ ] Customer list with ACR associations
- [ ] ≥ 3 unique customers
- [ ] Eligible association type (DPOR / PAL / CSP) per customer
"

create_issue "🛠 B.3.1 – Certifications Mapping" "module-b,$CYCLE_LABEL" "## B.3.1 – Certifications Mapping

- [ ] AZ-104 holder identified
- [ ] AZ-305 holder identified
- [ ] DP-300 holder identified
- [ ] AZ-800/AZ-801 holder identified (recommended)
- [ ] ≥ 5 unique certified individuals
- [ ] Microsoft Learn transcripts collected per individual
"

create_issue "🛠 B.4.1 – Audit Readiness" "module-b,$CYCLE_LABEL" "## B.4.1 – Audit Readiness

- [ ] Evidence package assembled and indexed
- [ ] Internal review completed
- [ ] Submitted to auditor
- [ ] Single point of contact assigned for auditor comms
"

create_issue "🛠 B.4.2 – Partner Onboarding Assets" "module-b,$CYCLE_LABEL" "## B.4.2 – Partner Onboarding Assets

- [ ] Customer onboarding pack
- [ ] Discovery workshop kit (deck + workbook)
- [ ] Wave plan template
- [ ] Cutover runbook template (T-14 → T-0 → T+14)
- [ ] Knowledge transfer plan template
- [ ] Hypercare plan template
"
