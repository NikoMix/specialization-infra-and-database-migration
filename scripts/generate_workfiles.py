"""Generate downloadable workfiles for the Infra & DB Migration specialization."""
import os
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB

REPO = Path(__file__).resolve().parents[1]
ENG = REPO / "public" / "templates" / "engagement"
DEL = REPO / "public" / "templates" / "deliverables"
AUD = REPO / "public" / "templates" / "audit"
for p in (ENG, DEL, AUD):
    p.mkdir(parents=True, exist_ok=True)

BLUE = RGBColor(0x1F, 0x4E, 0x79)
PBLUE = PRGB(0x1F, 0x4E, 0x79)


def _styles(doc):
    s = doc.styles["Normal"]
    s.font.name = "Calibri"
    s.font.size = Pt(11)


def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = BLUE
    return h


def add_prompt(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.italic = True
    r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)


def word_doc(path, title, sections, subtitle=""):
    doc = Document()
    _styles(doc)
    t = doc.add_paragraph()
    tr = t.add_run(title)
    tr.bold = True
    tr.font.size = Pt(28)
    tr.font.color.rgb = BLUE
    if subtitle:
        s = doc.add_paragraph()
        sr = s.add_run(subtitle)
        sr.italic = True
        sr.font.size = Pt(14)
    doc.add_paragraph()
    add_prompt(doc, "Customer: __________________   Engagement: __________________   Date: __________________")
    doc.add_page_break()
    add_heading(doc, "Table of Contents", level=1)
    add_prompt(doc, "[Right-click and update field in Word to populate the table of contents.]")
    doc.add_page_break()
    for sec_title, prompts in sections:
        add_heading(doc, sec_title, level=1)
        for prompt in prompts:
            add_prompt(doc, prompt)
            doc.add_paragraph()
    doc.save(path)


def ppt_deck(path, title, subtitle, sections):
    prs = Presentation()
    prs.slide_width = PInches(13.333)
    prs.slide_height = PInches(7.5)

    s = prs.slides.add_slide(prs.slide_layouts[0])
    s.shapes.title.text = title
    s.placeholders[1].text = subtitle

    def content_slide(heading, bullets):
        sl = prs.slides.add_slide(prs.slide_layouts[1])
        sl.shapes.title.text = heading
        tf = sl.placeholders[1].text_frame
        tf.text = bullets[0] if bullets else ""
        for b in bullets[1:]:
            p = tf.add_paragraph()
            p.text = b

    content_slide("Agenda", [name for name, _ in sections] + ["Next steps"])
    for heading, bullets in sections:
        content_slide(heading, bullets)
    content_slide("Next steps", [
        "Confirm scope and engagement size",
        "Schedule discovery workshop",
        "Identify executive sponsor",
        "Sign SOW",
    ])
    prs.save(path)


HDR_FONT = Font(bold=True, color="FFFFFF")
HDR_FILL = PatternFill("solid", fgColor="1F4E79")


def style_header(ws, row=1):
    for cell in ws[row]:
        cell.font = HDR_FONT
        cell.fill = HDR_FILL
        cell.alignment = Alignment(horizontal="left", vertical="center")
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def autosize(ws):
    for col_cells in ws.columns:
        col_cells = list(col_cells)
        if not col_cells:
            continue
        letter = col_cells[0].column_letter
        max_len = max((len(str(c.value)) for c in col_cells if c.value is not None), default=12)
        ws.column_dimensions[letter].width = min(max_len + 2, 50)


def status_dv(values=("Not started", "In progress", "Blocked", "Ready", "Approved")):
    return DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)


# ENGAGEMENT
ppt_deck(
    ENG / "offering-one-pager.pptx",
    "Infrastructure & Database Migration to Azure",
    "Partner offering one-pager",
    [
        ("Why migrate now", [
            "Datacenter exit, license renewal, end-of-support",
            "Cost optimization via Azure Hybrid Benefit + reservations",
            "Modernize data tier with Azure SQL MI / DB and OSS PaaS",
        ]),
        ("What we deliver", [
            "Assessment with Azure Migrate + DMA / SSMA",
            "Landing zone aligned to CAF",
            "Rehost / Replatform / Refactor execution",
            "Cutover runbook + hypercare",
        ]),
        ("Engagement shapes", [
            "S - single wave, < 50 VMs / < 20 DBs, 8 weeks",
            "M - multi-wave, < 250 VMs / < 100 DBs, 16 weeks",
            "L - programme, 250+ VMs / 100+ DBs, 6+ months",
        ]),
        ("Outcomes", [
            "Migrated estate in steady state",
            "Modernized database tier",
            "Operational runbook + KT acceptance",
            "Hypercare exit signed off",
        ]),
        ("Why us", [
            "Microsoft Advanced Specialization: Infra & DB Migration to Azure",
            "Certified DBAs and migration architects",
            "Reusable engagement playbook and reference architectures",
        ]),
    ],
)

word_doc(
    ENG / "qualification-questionnaire.docx",
    "Qualification Questionnaire",
    [
        ("1. Current estate inventory", [
            "Hypervisor (VMware / Hyper-V / physical) and version:",
            "OS mix (Windows Server versions, Linux distros):",
            "Total server count (prod / non-prod):",
            "Top 10 application dependencies:",
            "Current network topology (DC, branch, internet egress):",
        ]),
        ("2. Database inventory", [
            "Engines: SQL Server (editions), Oracle, PostgreSQL, MySQL, MariaDB, MongoDB:",
            "Versions and patch levels:",
            "Instance and DB counts; largest 10 DBs by size:",
            "HA/DR posture (Always On, Log shipping, native replication):",
            "Licensing (Software Assurance, BYOL eligibility):",
        ]),
        ("3. Migration urgency and drivers", [
            "Datacenter exit deadline:",
            "License renewal date:",
            "End-of-support events (Windows Server / SQL Server EOL):",
            "M&A or divestiture pressure:",
        ]),
        ("4. Connectivity and identity", [
            "ExpressRoute / VPN status:",
            "Identity (AD on-prem, Entra ID, hybrid):",
            "Network egress sensitivity / data exfiltration controls:",
        ]),
        ("5. Compliance and data residency", [
            "Regulated workloads (PCI, HIPAA, GDPR, sector regulators):",
            "Sovereign cloud requirements:",
            "Data classification posture:",
        ]),
        ("6. Existing Azure footprint", [
            "Existing subscriptions and landing zone maturity:",
            "Existing governance (Policy, Blueprints, management groups):",
        ]),
        ("7. Change-window and cutover constraints", [
            "RTO / RPO per workload tier:",
            "Blackout windows (quarter-end, peak season):",
            "Customer change-management process:",
        ]),
        ("8. Budget and funding", [
            "Approved budget envelope:",
            "MACC / ACE status:",
            "AMMP / Azure Migrate and Modernize incentives applied for:",
        ]),
        ("Sign-off", [
            "Customer sponsor: __________________ Date: __________",
            "Partner lead:      __________________ Date: __________",
        ]),
    ],
    subtitle="Use during pre-sales to size and qualify a migration engagement.",
)

ppt_deck(
    ENG / "discovery-workshop-deck.pptx",
    "Discovery Workshop",
    "3-day discovery - Infra & DB migration to Azure",
    [
        ("Day 1 - Estate walkthrough", [
            "Inventory review",
            "Azure Migrate appliance deployment plan",
            "DMA / SSMA scan plan",
            "Dependency analysis approach",
        ]),
        ("Day 2 - Strategy", [
            "Per-workload 7 R's matrix",
            "Landing zone gap analysis",
            "Target-state architecture sketch",
            "Identity & network alignment",
        ]),
        ("Day 3 - Plan", [
            "Wave plan draft",
            "Risk register",
            "Assumptions log",
            "Next-step proposal and engagement shape",
        ]),
        ("Assessment tooling we will use", [
            "Azure Migrate: Discovery and assessment",
            "Azure Migrate: Database assessment (DMA-powered)",
            "SSMA for heterogeneous migrations",
            "MAP toolkit when Azure Migrate isn't feasible",
        ]),
    ],
)

wb = Workbook()
ws = wb.active
ws.title = "Inventory"
ws.append(["Workload ID", "Application name", "Tier", "Hypervisor", "OS", "vCPU", "RAM (GB)", "Storage (GB)", "DB engine", "DB size (GB)", "Owner", "Notes"])
style_header(ws)
autosize(ws)

ws2 = wb.create_sheet("7Rs matrix")
ws2.append(["Workload ID", "Strategy", "Target service", "Wave", "RTO", "RPO", "Notes"])
style_header(ws2)
dv = DataValidation(type="list", formula1='"Rehost,Replatform,Refactor,Retire,Retain"', allow_blank=True)
ws2.add_data_validation(dv)
dv.add("B2:B500")
autosize(ws2)

ws3 = wb.create_sheet("Risks")
ws3.append(["Risk ID", "Description", "Likelihood", "Impact", "Mitigation", "Owner", "Status"])
style_header(ws3)
dv_lk = DataValidation(type="list", formula1='"Low,Medium,High"', allow_blank=True)
ws3.add_data_validation(dv_lk)
dv_lk.add("C2:D500")
dv_st = status_dv()
ws3.add_data_validation(dv_st)
dv_st.add("G2:G500")
autosize(ws3)

ws4 = wb.create_sheet("Assumptions")
ws4.append(["Assumption ID", "Description", "Validation owner", "Validated?"])
style_header(ws4)
autosize(ws4)
wb.save(ENG / "discovery-workshop-workbook.xlsx")

wb = Workbook()
wb.remove(wb.active)
pillars = {
    "Reliability": [
        ("R-01", "RTO/RPO per workload defined and accepted by customer"),
        ("R-02", "ASR replication tested for rehosted workloads"),
        ("R-03", "Always On AG / Auto-failover groups configured for SQL"),
        ("R-04", "Zone redundancy enabled where SKU supports"),
        ("R-05", "Backup + restore drill executed and signed off"),
    ],
    "Security": [
        ("S-01", "Private Endpoints / Private Link by default for PaaS"),
        ("S-02", "TDE enabled with CMK where required"),
        ("S-03", "Entra-only authentication where supported"),
        ("S-04", "Defender for SQL / Servers enabled and tuned"),
        ("S-05", "Migration pipeline uses managed identities, no embedded creds"),
    ],
    "Cost Optimization": [
        ("C-01", "Azure Hybrid Benefit applied where eligible"),
        ("C-02", "Reserved Instances / Savings Plans modelled"),
        ("C-03", "Dev/Test pricing applied to non-prod"),
        ("C-04", "Right-sizing recommendations from Azure Migrate applied"),
        ("C-05", "Budget + anomaly alerts configured"),
    ],
    "Operational Excellence": [
        ("O-01", "Landing zone deployed as IaC"),
        ("O-02", "Runbook automation in place for routine ops"),
        ("O-03", "Azure Monitor baselines captured pre-cutover"),
        ("O-04", "Change management process integrated"),
        ("O-05", "On-call rota documented"),
    ],
    "Performance Efficiency": [
        ("P-01", "SKU sizing driven by DMA performance counters"),
        ("P-02", "Storage tier chosen per workload (Premium SSD v2 / Ultra)"),
        ("P-03", "tempdb layout optimized for SQL MI / VM"),
        ("P-04", "Connection pooling reviewed (PgBouncer / app config)"),
        ("P-05", "Performance test executed against target"),
    ],
}
for pillar, rows in pillars.items():
    ws = wb.create_sheet(pillar)
    ws.append(["Check ID", "Check", "Status", "Evidence link", "Owner", "Notes"])
    style_header(ws)
    for cid, desc in rows:
        ws.append([cid, desc, "Not started", "", "", ""])
    dv = status_dv()
    ws.add_data_validation(dv)
    dv.add(f"C2:C{len(rows) + 1}")
    autosize(ws)
wb.save(ENG / "waf-assessment.xlsx")

wb = Workbook()
ws = wb.active
ws.title = "Azure Migrate"
ws.append(["Input", "Source", "Status", "Notes"])
style_header(ws)
for row in [
    ("Appliance deployed (server discovery)", "Customer infra team", "Not started", ""),
    ("Appliance deployed (SQL discovery)", "Customer infra team", "Not started", ""),
    ("Credentials provided (servers)", "Customer infra team", "Not started", ""),
    ("Credentials provided (SQL instances)", "Customer DBA team", "Not started", ""),
    ("Dependency analysis enabled", "Partner", "Not started", ""),
    ("Business case generated", "Partner", "Not started", ""),
    ("Assessment report exported", "Partner", "Not started", ""),
]:
    ws.append(list(row))
dv = status_dv()
ws.add_data_validation(dv)
dv.add("C2:C500")
autosize(ws)

for sheet_name, rows in {
    "DMA": [
        ("DMA installed on assessment server", "Partner", "Not started"),
        ("Source SQL instances inventoried", "Customer DBA", "Not started"),
        ("Readiness assessments run per DB", "Partner", "Not started"),
        ("Compatibility findings triaged", "Partner + Customer DBA", "Not started"),
        ("SKU recommendation captured per DB", "Partner", "Not started"),
    ],
    "SSMA": [
        ("Source engine confirmed (Oracle / MySQL / etc.)", "Customer DBA", "Not started"),
        ("SSMA installed", "Partner", "Not started"),
        ("Schema conversion executed", "Partner", "Not started"),
        ("Data migration tested", "Partner", "Not started"),
    ],
    "OSS DB": [
        ("pg_dump / pgcopydb plan agreed", "Partner + Customer DBA", "Not started"),
        ("mysqldump / MyDumper plan agreed", "Partner + Customer DBA", "Not started"),
        ("DMS for PostgreSQL/MySQL evaluated", "Partner", "Not started"),
        ("Replication lag baseline captured", "Partner", "Not started"),
    ],
    "MAP Toolkit": [
        ("MAP install confirmed (legacy estates only)", "Partner", "Not started"),
        ("Scope agreed (where Azure Migrate cannot reach)", "Partner + Customer", "Not started"),
        ("Output exported and merged into Assessment Report", "Partner", "Not started"),
    ],
}.items():
    ws = wb.create_sheet(sheet_name)
    ws.append(["Input", "Source", "Status"])
    style_header(ws)
    for r in rows:
        ws.append(list(r))
    dv = status_dv()
    ws.add_data_validation(dv)
    dv.add(f"C2:C{len(rows) + 1}")
    autosize(ws)
wb.save(ENG / "assessment-platform-inputs.xlsx")

word_doc(
    ENG / "definition-of-done.docx",
    "Definition of Done",
    [
        ("Per workload", [
            "Workload migrated to target and in steady-state for hypercare duration",
            "Backup + restore drill executed and signed off",
            "Monitoring and alerting active and acknowledged",
            "Documentation (HLD/LLD/runbook) updated to as-built",
        ]),
        ("Per wave", [
            "Cutover runbook executed with go/no-go gates green",
            "Post-cutover smoke tests passed",
            "Source environment placed in safety-net state",
            "Wave retrospective held",
        ]),
        ("Per engagement", [
            "All in-scope workloads migrated",
            "KT acceptance signed",
            "Hypercare exit criteria met",
            "Audit evidence archived per Module A controls",
            "Lessons-learned PR raised into the partner repo",
        ]),
    ],
    subtitle="Acceptance gates for an Azure infra + DB migration engagement.",
)

# DELIVERABLES
word_doc(
    DEL / "hld-template.docx",
    "High-Level Design",
    [
        ("Executive summary", ["Drivers, target outcomes, scope, success metrics, key decisions."]),
        ("Scope & out-of-scope", ["List in-scope workloads and explicitly out-of-scope items."]),
        ("Target-state architecture", ["Landing zone, hub-spoke topology, identity, connectivity, regions."]),
        ("Per-workload-class architecture", ["IaaS rehost, SQL MI, SQL DB, SQL on VM, PostgreSQL Flex, MySQL Flex, Oracle, AVS - cite reference patterns."]),
        ("Data architecture", ["Classification, encryption (TDE / CMK), backup strategy, retention."]),
        ("Security architecture", ["Entra ID, RBAC baseline, Defender for Cloud, private endpoints, network policy."]),
        ("Operations architecture", ["Azure Monitor / SQL Insights baselines, alerting, automation, on-call rota."]),
        ("Cost model", ["TCO comparison, AHB, reservations, dev-test pricing."]),
        ("Migration strategy", ["Pattern per workload class (7 R's), wave structure, dependencies."]),
        ("Risks & assumptions", ["Top 10 risks with mitigation; top 10 assumptions with owner."]),
        ("WAF-pillar design decisions", ["Numbered list of decisions tagged with WAF pillar."]),
        ("Sign-off", ["Customer + partner signatures, decision register attached."]),
    ],
    subtitle="Customer-facing target-state design for the engagement.",
)

word_doc(
    DEL / "lld-template.docx",
    "Low-Level Design",
    [
        ("Subscription topology", ["Subscription IDs, RG layout, tag taxonomy."]),
        ("vNet / subnet IPAM", ["Per-vNet CIDR, per-subnet purpose, NSG, UDR."]),
        ("DNS", ["Private DNS zones, conditional forwarders, vNet links."]),
        ("Identity", ["Entra groups, RBAC role assignments, managed identities."]),
        ("Per-VM spec", ["SKU, OS image, disk layout, Backup policy, ASR pairing."]),
        ("Per-DB spec (SQL MI / DB / VM)", ["Service tier, compute gen, storage, backup / LTR, Defender state, audit destination."]),
        ("Per-DB spec (OSS PaaS)", ["Tier, HA mode, storage, backup retention, networking."]),
        ("Connectivity", ["ExpressRoute, peerings, VPN tunnels, route tables."]),
        ("Monitoring & alerting", ["LAW, DCR, alert rules, action groups, on-call schedule."]),
        ("Backup & DR", ["RSV, vault policies, geo-replication, restore drill cadence."]),
        ("Naming conventions", ["Full naming standard."]),
        ("Tag taxonomy", ["Required tags + values."]),
        ("IaC entrypoints", ["Bicep / Terraform module paths in customer repo."]),
        ("Acceptance tests", ["Per-resource validation steps."]),
    ],
    subtitle="Engineering-grade per-resource specification.",
)

word_doc(
    DEL / "runbook-template.docx",
    "Migration Runbook - Wave Plan + Cutover",
    [
        ("Wave plan", ["Table of waves (W0..Wn) with workload set, risk tier, dependencies, owner, target date."]),
        ("T-14 (two weeks out)", ["Change management ticket, comms plan, rehearsal, S1/S2 closed, DMS seeded, source backup verified."]),
        ("T-7 (one week out)", ["Final go/no-go gate review, on-call rota confirmed, rollback walkthrough, war-room logistics."]),
        ("T-1 (day before)", ["Final DMS lag check, source freeze, last backup, end-of-day check-in."]),
        ("T-0 (cutover day)", ["Disable source writes, DMS complete, reseed sequences, swap connection strings/DNS, app reconnect, smoke tests, open to users, steady-state monitoring."]),
        ("T+1 (day after)", ["Overnight monitoring report, post-cutover findings logged, source placed read-only."]),
        ("T+7 (one week)", ["Source decommission scheduled, hypercare metrics reviewed."]),
        ("T+14 (two weeks)", ["Wave retro, lessons-learned PR raised, source decommission executed."]),
        ("Go / no-go gate checklist", ["DMS health, backup, target readiness, network, customer change approval, on-call rota, rollback plan, comms plan."]),
        ("Rollback decision tree", ["Detect -> classify (S1 immediate, S2 60-min fix-forward ceiling, S3 fix-forward) -> execute rollback or fix-forward."]),
    ],
    subtitle="Wave plan and T-14 to T+14 cutover runbook.",
)

word_doc(
    DEL / "kt-plan-template.docx",
    "Knowledge Transfer Plan",
    [
        ("KT scope", ["In-scope target state and explicitly out-of-scope items."]),
        ("Audience", ["DBA, OSS DBA, infra ops, network, identity, SRE."]),
        ("Sessions", ["Landing zone tour, SQL MI ops, SQL DB ops, OSS DB ops, VM ops, Monitor/Insights, Identity/RBAC, Backup/restore lab, DR failover lab, Incident response."]),
        ("Hands-on labs", ["Restore drill, failover drill, scale change, RBAC change, secret rotation."]),
        ("Runbooks handed over", ["Operate / patch / backup-restore / failover / scale / incident response."]),
        ("Acceptance criteria", ["Per role: completed labs, signed-off competency."]),
        ("Sign-off", ["Customer ops lead acknowledges KT acceptance."]),
    ],
    subtitle="Operational handover plan for migrated workloads.",
)

word_doc(
    DEL / "hypercare-plan-template.docx",
    "Hypercare Plan",
    [
        ("Duration", ["Start (cutover T+0) to end (exit-criteria sign-off)."]),
        ("Coverage hours", ["Business hours / 24x7 per workload tier."]),
        ("SLA", ["Response and resolution targets per severity (S1 / S2 / S3 / S4)."]),
        ("On-call rota", ["Partner and customer named contacts per shift."]),
        ("Triage flow", ["Detection -> classification -> escalation -> resolution -> post-mortem."]),
        ("Comms channels", ["Incident bridge, chat channel, status page."]),
        ("Daily check-in cadence", ["15-min standup first week, 2x weekly thereafter."]),
        ("Metrics tracked", ["Incident count, resolution time, SLA adherence."]),
        ("Exit criteria", ["Zero S1 in trailing 7 days, S2 resolved or accepted, dashboards green, KT signed, customer ops lead confirms readiness, lessons-learned PR raised."]),
    ],
    subtitle="Post-cutover hypercare structure and exit criteria.",
)

# AUDIT
wb = Workbook()
ws = wb.active
ws.title = "Evidence"
ws.append(["Control ID", "Title", "Module", "Customer", "Status", "Evidence Link", "Reviewer", "Review Date", "Notes"])
style_header(ws)
controls = [
    ("A.1.1", "Organizational data", "A"),
    ("A.1.2", "Financial documentation", "A"),
    ("A.2.1", "Service delivery methodology", "A"),
    ("A.2.2", "Quality management", "A"),
    ("A.3.1", "Customer satisfaction", "A"),
    ("A.3.2", "Complaint handling", "A"),
    ("A.3.3", "Security & privacy", "A"),
    ("B.1.1", "Migration delivery capability", "B"),
    ("B.2.1", "ACR performance", "B"),
    ("B.2.2", "Customer diversity", "B"),
    ("B.3.1", "Skilled individuals & certifications", "B"),
    ("B.4.1", "Audit readiness", "B"),
    ("B.4.2", "Partner onboarding & lifecycle", "B"),
]
for cid, title, module in controls:
    ws.append([cid, title, module, "", "Not started", "", "", "", ""])
dv = status_dv(("Not started", "In progress", "Ready for review", "Approved", "Blocked"))
ws.add_data_validation(dv)
dv.add(f"E2:E{len(controls) + 1}")
autosize(ws)
wb.save(AUD / "evidence-tracker.xlsx")

wb = Workbook()
ws = wb.active
ws.title = "Pre-qual"
ws.append(["Check ID", "Check", "Status", "Notes"])
style_header(ws)
for cid, desc in [
    ("PQ-01", "Solutions Partner designation (Infrastructure Azure) active"),
    ("PQ-02", "Solutions Partner designation (Data & AI Azure) active"),
    ("PQ-03", "Required skilled individuals on staff with valid certifications"),
    ("PQ-04", "Reference customers identified (minimum 3 - confirm in audit guide)"),
    ("PQ-05", "ACR performance threshold met for the trailing 12 months"),
    ("PQ-06", "Audit fee budgeted"),
    ("PQ-07", "Audit window booked with third-party auditor"),
    ("PQ-08", "Evidence repository identified and access provisioned"),
]:
    ws.append([cid, desc, "Not started", ""])
dv = status_dv()
ws.add_data_validation(dv)
dv.add("C2:C20")
autosize(ws)
wb.save(AUD / "pre-qual-checklist.xlsx")

print("All workfiles generated.")
