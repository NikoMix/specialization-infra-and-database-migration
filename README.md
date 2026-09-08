# Infrastructure and Database Migration to Microsoft Azure — Advanced Specialization

> Engagement toolkit for Microsoft partners pursuing the **Infrastructure and Database Migration to Microsoft Azure Advanced Specialization** audit and delivering migration engagements to customers.

---

## 🎯 Purpose

This repository gives consultants a structured, repeatable framework to:

1. **Pass the audit** — every control mapped to evidence and tracked via GitHub Issues.
2. **Deliver to ≥3 reference customers** — engagement playbook from offering one-pager through hypercare exit.
3. **Stand up a productised migration offering** even when the consultancy has no prior migration experience.
4. **Innersource** — every consultant who runs an engagement can contribute back controls, templates, and lessons learned.

It includes:

- **Documentation site** — [Hugo](https://gohugo.io/) with the [`NikoMix/ms-hugo-theme`](https://github.com/NikoMix/ms-hugo-theme) Fluent 2 theme, pulled at build time as a Hugo Module
- **GitHub Issues** as the engagement task board — one issue per control with evidence checklists
- **Engagement Agent** — an AI assistant that guides consultants through the audit and the migration engagement
- **Downloadable workfiles** — Word, PowerPoint, and Excel templates under `static/templates/`
- **Annual issue-creation workflow** — recreates audit issues 9 months before the next audit

---

## 🚀 Getting started

This repo is a **GitHub Template**. Click **"Use this template"** (not Fork) to create your own copy.

### 1. Use this template

Click **Use this template → Create a new repository** and choose your GitHub organisation.

### 2. Enable GitHub Pages

Go to your repo → **Settings → Pages → Source** → select **GitHub Actions**.

There is nothing else to configure. The deploy workflow reads the site URL from
`actions/configure-pages` and passes it to Hugo as `--baseURL`, so a fork
publishes at its own `https://<owner>.github.io/<repo>/` with zero edits. The
"Edit this page" links are derived from `${{ github.repository }}` the same way.

### 3. Create the engagement issues

Go to **Actions → Create Audit Engagement Issues → Run workflow**.

This creates labelled issues and a milestone for the current audit cycle: one
issue per Module A control, one per Module B control (with a checkbox per
evidence item, mirroring the docs), and a pre-qualification gate issue.

### 4. Done

- Issues appear as your engagement task board 📋
- The documentation site deploys automatically on push to `main` 🌐
- Use the Engagement Agent for guided assistance 🤖

---

## 🖥️ Local development

Requires **Hugo extended ≥ 0.146.0** and **Go ≥ 1.23** (Go resolves the theme
module; there is no vendored theme and no submodule).

```bash
# Fetch the remote theme pinned in go.mod / go.sum
hugo mod graph

# Live-reloading dev server on http://localhost:1313/
hugo server

# Production build + the table check that CI enforces
hugo --environment production
python3 scripts/check-tables.py
```

To move the theme pin forward:

```bash
hugo mod get -u github.com/NikoMix/ms-hugo-theme
```

### Tables are a build gate

Every audit control page is an evidence checklist, an evidence-status grid and a
gap table, so table rendering is load-bearing. `scripts/check-tables.py` asserts
that every Markdown table becomes a real `<table>` element and that no pipe
markup leaks into the rendered page. It runs on every push **and every pull
request**, and blocks the deploy on failure.

Authoring rules that keep it green are in
[`.github/memories/hugo-content.md`](.github/memories/hugo-content.md). The one
that matters most: **never indent a table**, and never put one inside a numbered
list item.

---

## 🤖 Engagement Agent

This repo ships with a **GitHub Custom Agent** — a purpose-built Copilot agent that knows every audit control, evidence requirement, migration reference architecture, and engagement template for this specialization.

The agent profile is defined in [`.github/agents/engagement-agent.agent.md`](.github/agents/engagement-agent.agent.md).

---

## 📅 Annual audit cycle

The `Create Audit Engagement Issues` workflow runs automatically on a schedule (default: March 1st each year) to create a fresh set of issues for the next audit cycle, 9 months after the previous audit — giving your team 3 months to re-collect evidence.

To adjust the schedule to match your audit timing:

- Open `.github/workflows/create-issues.yml`
- Change the cron month: `0 9 1 3 *` → your audit month + 9

Re-runs are safe: the seeder skips any issue whose title already exists in the
current cycle.

---

## 📁 Structure

```
├── .github/
│   ├── agents/engagement-agent.agent.md   # GitHub Custom Agent definition
│   ├── memories/hugo-content.md           # Hugo content authoring rules
│   ├── ISSUE_TEMPLATE/                    # Innersource issue templates
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── scripts/create-issues.sh           # Audit issue seeder
│   └── workflows/
│       ├── deploy.yml                     # Build, check tables, deploy to Pages
│       ├── create-issues.yml              # Annual issue creation
│       └── copilot-setup-steps.yml        # Copilot coding agent env
├── config/_default/                       # Hugo configuration
│   ├── hugo.toml                          # Site + module import of the theme
│   ├── markup.toml                        # Goldmark; table extension lives here
│   ├── params.toml                        # Theme parameters
│   └── menus.en.toml                      # Header / footer navigation
├── assets/scss/vendor/_chroma.scss        # Theme shim — see the file's header
├── layouts/_markup/render-link.html       # Makes /static links subpath-safe
├── scripts/
│   ├── check-tables.py                    # CI gate: tables must render
│   └── generate_workfiles.py              # Regenerates the Office templates
├── static/templates/                      # Downloadable Word / Excel / PPT workfiles
├── go.mod / go.sum                        # Pinned theme module
└── content/
    ├── _index.md                          # Home page
    └── docs/
        ├── overview.md / requirements.md / audit-process.md
        ├── module-a/                      # General audit controls
        ├── module-b/                      # Infra & DB Migration controls
        ├── engagement/                    # Offering → discovery → WAF → architectures → deliverables
        ├── innersource/                   # Contribution + governance
        ├── evidence-tracker.md
        └── faq.md
```

---

## 🤝 Contributing (Innersource)

We treat this repo as **innersource**: every consultant who runs an engagement is expected to contribute back improvements. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and the Content Governance page under `content/docs/innersource/`.

---

## 📄 License

Content is provided for partner enablement purposes. Refer to your Microsoft Partner Agreement for usage terms.

This repository is not affiliated with, endorsed by, or sponsored by Microsoft Corporation. Microsoft, Azure and the Microsoft logo are trademarks of the Microsoft group of companies.
