#!/usr/bin/env bash
# create-issues.sh
#
# Seeds every audit requirement for the Infrastructure and Database Migration to
# Microsoft Azure Advanced Specialization as a GitHub issue:
#
#   1 pre-qualification gate issue
#   7 Module A issues  (A.1.1 .. A.3.3)
#   6 Module B issues  (B.1.1 .. B.4.2)
#
# Each Module A / Module B issue carries one checkbox per evidence item, worded
# to match the "Required Evidence Checklist" table on the corresponding
# documentation page. Doc and issue are a single source of truth in two forms:
# if you change an evidence item on a page, change it here in the same PR.
#
# Re-runs are safe: any issue whose title already exists in the current cycle is
# skipped, so the workflow can run every year without creating duplicates.
#
# Environment variables expected:
#   GH_TOKEN     - GitHub token with issues:write permission
#   CYCLE_LABEL  - e.g. "audit-2026"
#   MILESTONE    - milestone title (e.g. "Audit 2026"), passed by title
#   REPO         - owner/repo

set -euo pipefail

: "${GH_TOKEN:?GH_TOKEN is required}"
: "${CYCLE_LABEL:?CYCLE_LABEL is required}"
: "${MILESTONE:?MILESTONE is required}"
: "${REPO:?REPO is required}"

# ─── Documentation base URL ───────────────────────────────────────────────────
# Derived from the repository being seeded, so a fork links to its own published
# site rather than to the upstream one. GitHub Pages hosts are lower-case.
OWNER="${REPO%%/*}"
NAME="${REPO##*/}"
OWNER_LC="$(printf '%s' "$OWNER" | tr '[:upper:]' '[:lower:]')"
if [ "$(printf '%s' "$NAME" | tr '[:upper:]' '[:lower:]')" = "${OWNER_LC}.github.io" ]; then
  DOCS="https://${OWNER_LC}.github.io/docs"
else
  DOCS="https://${OWNER_LC}.github.io/${NAME}/docs"
fi

created=0
skipped=0

# ─── helpers ──────────────────────────────────────────────────────────────────
create_issue() {
  local title="$1"
  local labels="$2"
  local body="$3"

  # Dedup: list this cycle's issues and compare titles with jq --arg, so a title
  # containing quotes, dashes or emoji cannot break the filter expression.
  local existing
  existing=$(gh issue list \
    --repo "$REPO" \
    --state all \
    --label "$CYCLE_LABEL" \
    --limit 200 \
    --json title \
    | jq --arg t "$title" '[.[] | select(.title == $t)] | length')

  if [ "${existing:-0}" -gt 0 ]; then
    echo "SKIP (exists): $title"
    skipped=$((skipped + 1))
    return
  fi

  gh issue create \
    --repo "$REPO" \
    --title "$title" \
    --label "$labels" \
    --milestone "$MILESTONE" \
    --body "$body" \
    > /dev/null

  echo "CREATED: $title"
  created=$((created + 1))
}

# ─── Pre-Qualification Gate ───────────────────────────────────────────────────
create_issue \
  "🎯 Pre-Qualification Gate" \
  "pre-qualification,$CYCLE_LABEL" \
  "## Pre-Qualification Gate

Confirm all pre-qualification requirements are met **before** requesting the audit from Partner Center.
Once every checkbox is ticked, close this issue and proceed to request the audit.

📖 [Pre-qualification requirements]($DOCS/requirements/) · [Audit process]($DOCS/audit-process/)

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

> ⚠️ **TODO** confirm pillar definitions and threshold amounts against the official audit guide.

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
create_issue "📋 A.1.1 – Organisational Data" "module-a,audit-evidence,$CYCLE_LABEL" "## A.1.1 – Organisational Data

📖 [Control page]($DOCS/module-a/1-1-organizational-data/)

### Required evidence

- [ ] Certificate of Incorporation
- [ ] Company registration number visible
- [ ] Organisational chart with reporting lines
- [ ] List of key personnel (names, titles, responsibilities)
- [ ] Registered address matching official records
"

create_issue "📋 A.1.2 – Financial Documentation" "module-a,audit-evidence,$CYCLE_LABEL" "## A.1.2 – Financial Documentation

📖 [Control page]($DOCS/module-a/1-2-financial-documentation/)

### Required evidence

- [ ] Latest annual financial statements
- [ ] Professional indemnity insurance certificate (in date)
- [ ] Evidence of going-concern status
"

create_issue "📋 A.2.1 – Service Delivery Methodology" "module-a,audit-evidence,$CYCLE_LABEL" "## A.2.1 – Service Delivery Methodology

📖 [Control page]($DOCS/module-a/2-1-service-delivery-methodology/)

### Required evidence

- [ ] Documented delivery methodology / playbook
- [ ] Standard SOW template
- [ ] Sample project artefacts (anonymised) — kickoff deck, status report, closeout deck
"

create_issue "📋 A.2.2 – Quality Management" "module-a,audit-evidence,$CYCLE_LABEL" "## A.2.2 – Quality Management

📖 [Control page]($DOCS/module-a/2-2-quality-management/)

### Required evidence

- [ ] QMS policy
- [ ] CSAT / quality process documentation
- [ ] Escalation procedure
- [ ] ISO 9001 certificate (if applicable)
"

create_issue "📋 A.3.1 – Customer Satisfaction" "module-a,audit-evidence,$CYCLE_LABEL" "## A.3.1 – Customer Satisfaction

📖 [Control page]($DOCS/module-a/3-1-customer-satisfaction/)

### Required evidence

- [ ] CSAT or NPS results from recent engagements
- [ ] Customer references / testimonials
- [ ] Survey process documentation
"

create_issue "📋 A.3.2 – Complaint Handling" "module-a,audit-evidence,$CYCLE_LABEL" "## A.3.2 – Complaint Handling

📖 [Control page]($DOCS/module-a/3-2-complaint-handling/)

### Required evidence

- [ ] Complaint register
- [ ] At least one resolved case with root cause analysis
- [ ] Documented escalation procedure
"

create_issue "📋 A.3.3 – Security & Privacy" "module-a,audit-evidence,$CYCLE_LABEL" "## A.3.3 – Security & Privacy

📖 [Control page]($DOCS/module-a/3-3-security-privacy/)

### Required evidence

- [ ] Information security policy
- [ ] Data protection / privacy policy
- [ ] Data Processing Agreement template
- [ ] Data breach response procedure
- [ ] Staff security awareness training evidence
- [ ] ISO 27001 / SOC 2 certificate (if applicable)
"

# ─── Module B ─────────────────────────────────────────────────────────────────
# One checkbox per row of the "Required Evidence Checklist" table on each
# control page, plus the supporting sub-items that page calls out.

create_issue "🛠 B.1.1 – Migration Delivery Capability" "module-b,audit-evidence,$CYCLE_LABEL" "## B.1.1 – Migration Delivery Capability

Demonstrated technical capability to deliver server estate and database migrations to Azure across rehost, replatform and refactor patterns.

📖 [Control page]($DOCS/module-b/1-1-migration-delivery-capability/) · [Reference architectures]($DOCS/engagement/reference-architectures/)

### Required evidence

- [ ] **1. Solution case studies** — at least 2, migration-to-Azure focused, covering rehost **and** replatform/refactor *(PDF, PowerPoint)*
- [ ] **2. Architecture diagrams** from delivered migrations, source state → target state *(PDF, Visio, Draw.io)*
- [ ] **3. Service capability statement** listing the migration services your team delivers *(PDF, Word)*
- [ ] **4. Sample deliverables (anonymised)** — HLD, LLD, cutover runbook, KT plan *(PDF, Word)*
- [ ] **5. Azure migration service mapping** — services used in production, mapped to customers *(PDF, Excel)*

### Case study quality bar

Each case study must name the **Azure migration services actually used**. Generic \"Azure migration\" wording is weak evidence.

- [ ] Azure Migrate (Discovery and assessment / Server Migration) named
- [ ] Database migration tooling named (DMS, DMA, SSMA) where databases were in scope
- [ ] Target platform named (Azure SQL MI / SQL DB / SQL on VM / PostgreSQL Flex / MySQL Flex)
- [ ] Wave structure and cutover approach described
- [ ] Business and technical outcomes quantified (TCO, RPO/RTO achieved, cutover success rate)
- [ ] At least two different industries represented across the case studies

### Coverage across the three ACR pillars

- [ ] Pillar 1 — IaaS / compute migration represented
- [ ] Pillar 2 — Azure SQL family represented
- [ ] Pillar 3 — Open-source DB PaaS (PostgreSQL / MySQL Flexible Server) represented

### Architecture diagram content

- [ ] Source state: hypervisor, hosts, network segments, database instances
- [ ] Target state: subscription, landing zone, VNet/subnet topology, compute and DB tier
- [ ] Migration tooling path (Azure Migrate appliance → ASR / DMS → cutover)
- [ ] Identity (Entra ID), connectivity (ExpressRoute / VPN), private endpoints
- [ ] Each diagram cites the published reference architecture it derives from, by name and URL
"

create_issue "🛠 B.2.1 – ACR Performance (three pillars)" "module-b,audit-evidence,$CYCLE_LABEL" "## B.2.1 – ACR Performance

Azure Consumed Revenue across the three migration pillars **independently**, measured over the last three months.

📖 [Control page]($DOCS/module-b/2-1-acr-performance/)

### Required evidence

- [ ] **1. Partner Center ACR export** — last 3 full months, all pillars *(PDF, Excel)*
- [ ] **2. Pillar breakdown annotation** — annotated to show which services fall in each pillar *(PDF, Excel)*
- [ ] **3. Association type evidence** — DPOR, PAL or CSP links *(PDF, screenshot)*
- [ ] **4. PDM-confirmed ACR summary** — optional, but do this if you are near a threshold *(email, PDF)*

### Per-pillar confirmation

- [ ] **Pillar 1 — IaaS migration**: VMs, managed disks, ASR, Azure Backup, VNet/ExpressRoute/VPN Gateway, Azure Arc-enabled servers
- [ ] **Pillar 2 — Azure SQL family**: SQL Managed Instance, SQL Database, SQL Server on Azure VM
- [ ] **Pillar 3 — OSS DB PaaS**: Azure Database for PostgreSQL Flexible Server, Azure Database for MySQL Flexible Server

### Method

- [ ] Exported from Partner Center → Insights → Azure Revenue for the last 3 full months
- [ ] Totals highlighted per pillar
- [ ] \"Revenue by Customer\" view exported at the same time (reused for B.2.2)
- [ ] Figures reconciled with PDM — Partner Center data lags 2–4 weeks

> ⚠️ **TODO** confirm the exact threshold amount per pillar against the official audit guide before closing this issue.
"

create_issue "🛠 B.2.2 – Customer Diversity" "module-b,audit-evidence,$CYCLE_LABEL" "## B.2.2 – Customer Diversity

At least **3 unique customers** contributing ACR through eligible association types in the last three months.

📖 [Control page]($DOCS/module-b/2-2-customer-diversity/)

### Required evidence

- [ ] **1. Customer list** with ACR contribution and association type *(PDF, Excel)*
- [ ] **2. Partner Center association screenshots** for each customer *(PDF, screenshot)*
- [ ] **3. PDM-confirmed customer summary** — recommended if near the threshold *(email, PDF)*

### Confirmation

- [ ] ≥ 3 unique customers, counted at tenant / legal-entity level
- [ ] Each customer has a current DPOR, PAL or CSP association
- [ ] No expired associations in the reporting window
- [ ] Customer set is **consistent with the B.2.1 pillar evidence** — auditors cross-reference these two controls
"

create_issue "🛠 B.3.1 – Certifications" "module-b,audit-evidence,$CYCLE_LABEL" "## B.3.1 – Certifications

At least **five unique individuals** holding the required certifications, each certification represented by at least one person, all active at submission.

📖 [Control page]($DOCS/module-b/3-1-certifications/)

### Required evidence

- [ ] **1. Microsoft Learn transcripts** for each individual *(PDF)*
- [ ] **2. Certification mapping table** — Name → Cert → Expiry → Verify link *(PDF, Excel)*
- [ ] **3. Employment / engagement evidence** linking each individual to your organisation *(PDF)*

### Certification coverage

- [ ] **AZ-104** Azure Administrator Associate — at least one holder
- [ ] **AZ-305** Azure Solutions Architect Expert — at least one holder
- [ ] **DP-300** Azure Database Administrator Associate — at least one holder
- [ ] **AZ-800 / AZ-801** Windows Server Hybrid Administrator — recommended
- [ ] ≥ 5 unique certified individuals in total

### Validity

- [ ] Every certification is active at the audit submission date
- [ ] Nothing expires between submission and the expected audit completion date
- [ ] A Microsoft Learn verify URL is recorded per individual — auditors spot-check these

> ⚠️ **TODO** confirm the required certification list and minimum holder count against the official audit guide.
"

create_issue "🛠 B.4.1 – Audit Readiness" "module-b,audit-evidence,$CYCLE_LABEL" "## B.4.1 – Audit Readiness

A structured, indexed evidence package, internally reviewed before submission.

📖 [Control page]($DOCS/module-b/4-1-audit-readiness/) · [Evidence tracker]($DOCS/evidence-tracker/)

### Required evidence

- [ ] **1. Evidence index** mapping every control → file → version → date *(PDF, Excel)*
- [ ] **2. Folder structure** with one folder per control *(SharePoint / OneDrive link, ZIP)*
- [ ] **3. Internal pre-audit review record** — reviewer name, date, findings *(PDF, Word)*
- [ ] **4. Submission confirmation** from the auditor *(email, PDF)*
- [ ] **5. Single point of contact** assigned and named *(PDF, Word)*

### Internal pre-audit review

- [ ] Walk through the evidence index (engagement lead) → gap checklist
- [ ] Spot-check each control page against the collected evidence (quality lead) → pass/fail per control
- [ ] Verify all dates, version numbers and names (quality lead) → correction list
- [ ] Sign off (practice lead) → signed review record

### Packaging

- [ ] File naming follows \`[ControlRef]_[DocumentType]_v[N].pdf\`
- [ ] Module A and Module B folders complete, one folder per control
- [ ] Nothing left only in email or a personal drive
"

create_issue "🛠 B.4.2 – Partner Onboarding Assets" "module-b,audit-evidence,template,$CYCLE_LABEL" "## B.4.2 – Partner Onboarding Assets

Productised customer onboarding and delivery assets — not rebuilt from scratch each engagement.

📖 [Control page]($DOCS/module-b/4-2-partner-onboarding/) · [Engagement playbook]($DOCS/engagement/)

### Required evidence

- [ ] **1. Customer onboarding pack** *(PDF, PowerPoint, Word)*
- [ ] **2. Discovery workshop kit** — deck + workbook *(PDF, PowerPoint, Excel)*
- [ ] **3. Wave plan template** *(PDF, Excel)*
- [ ] **4. Cutover runbook template** — T-14 → T-0 → T+14 *(PDF, Word)*
- [ ] **5. Knowledge transfer plan template** *(PDF, Word)*
- [ ] **6. Hypercare plan template** *(PDF, Word)*

### Source templates in this repository

Every template this control requires ships in the Engagement Playbook. Branch a customer-specific copy per engagement and keep the redacted final version in the audit pack.

- [ ] [Offering one-pager]($DOCS/engagement/offering-one-pager/) → \`offering-one-pager.pptx\`
- [ ] [Discovery workshop]($DOCS/engagement/discovery-workshop/) → \`discovery-workshop-deck.pptx\`, \`discovery-workshop-workbook.xlsx\`
- [ ] [Runbook template]($DOCS/engagement/deliverables/runbook-template/) → \`runbook-template.docx\` (wave plan + cutover)
- [ ] [KT plan template]($DOCS/engagement/deliverables/kt-plan-template/) → \`kt-plan-template.docx\`
- [ ] [Hypercare plan template]($DOCS/engagement/deliverables/hypercare-plan-template/) → \`hypercare-plan-template.docx\`

### Proof of use

- [ ] Templates cross-reference the case studies submitted under B.1.1
- [ ] Cutover runbook includes the T-14 / T-0 / T+14 structure and a rollback decision tree
- [ ] Hypercare plan states SLA, on-call rota and exit criteria
"

# ─── Summary ──────────────────────────────────────────────────────────────────
echo
echo "Done. Created $created issue(s), skipped $skipped existing."
echo "Milestone: $MILESTONE   Cycle label: $CYCLE_LABEL"
echo "Docs base: $DOCS"

if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
  {
    echo "### Audit issue seeding"
    echo
    echo "| Metric | Value |"
    echo "|---|---|"
    echo "| Created | $created |"
    echo "| Skipped (already existed) | $skipped |"
    echo "| Milestone | $MILESTONE |"
    echo "| Cycle label | \`$CYCLE_LABEL\` |"
  } >> "$GITHUB_STEP_SUMMARY"
fi
