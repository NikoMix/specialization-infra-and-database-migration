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

- **Documentation site** (Astro 6 + Starlight 0.39) with detailed evidence guidance for each control plus a full engagement playbook
- **GitHub Issues** as the engagement task board — one issue per control with evidence checklists
- **Engagement Agent** — an AI assistant that guides consultants through the audit and the migration engagement
- **Downloadable workfiles** — Word, PowerPoint, and Excel templates under `public/templates/`
- **Annual issue-creation workflow** — recreates audit issues 9 months before the next audit

---

## 🚀 Getting Started

This repo is a **GitHub Template**. Click **"Use this template"** (not Fork) to create your own copy.

### 1. Use this template

Click **Use this template → Create a new repository** and choose your GitHub organisation.

### 2. Set your site URL (optional)

`astro.config.mjs` derives `site` and `base` from `GITHUB_REPOSITORY` automatically — so a freshly forked template builds with zero config. To override, set repository variables:

- Go to your repo → **Settings → Secrets and variables → Actions → Variables**
- Add `ASTRO_SITE` = `https://YOUR_ORG.github.io/YOUR_REPO_NAME`
- Optionally `ASTRO_GITHUB_URL` = `https://github.com/YOUR_ORG/YOUR_REPO_NAME`

### 3. Enable GitHub Pages

Go to your repo → **Settings → Pages → Source** → select **GitHub Actions**.

### 4. Create the engagement issues

Go to **Actions → Create Audit Engagement Issues → Run workflow**.

This creates labelled issues and a milestone for the current audit cycle.

### 5. Done

- Issues appear as your engagement task board 📋
- The documentation site deploys automatically on push to `main` 🌐
- Use the Engagement Agent for guided assistance 🤖

---

## 🤖 Engagement Agent

This repo ships with a **GitHub Custom Agent** — a purpose-built Copilot agent that knows every audit control, evidence requirement, migration reference architecture, and engagement template for this specialization.

The agent profile is defined in [`.github/agents/engagement-agent.agent.md`](.github/agents/engagement-agent.agent.md).

---

## 📅 Annual Audit Cycle

The `Create Audit Engagement Issues` workflow runs automatically on a schedule (default: March 1st each year) to create a fresh set of issues for the next audit cycle, 9 months after the previous audit — giving your team 3 months to re-collect evidence.

To adjust the schedule to match your audit timing:

- Open `.github/workflows/create-issues.yml`
- Change the cron month: `0 9 1 3 *` → your audit month + 9

---

## 🖥️ Local Development

```bash
npm install
npm run dev
```

Node 24 is required (matches the GitHub Pages deploy workflow).

---

## 📁 Structure

```
├── .github/
│   ├── agents/engagement-agent.agent.md   # GitHub Custom Agent definition
│   ├── memories/mdx-content.md            # MDX authoring rules
│   ├── ISSUE_TEMPLATE/                    # Innersource issue templates
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── scripts/create-issues.sh           # Audit issue seeder
│   └── workflows/
│       ├── deploy.yml                     # Build & deploy to GitHub Pages
│       ├── create-issues.yml              # Annual issue creation
│       └── copilot-setup-steps.yml        # Copilot coding agent env
├── public/templates/                      # Downloadable Word / Excel / PPT workfiles
└── src/content/docs/
    ├── index.mdx / overview.mdx / requirements.mdx / audit-process.mdx
    ├── module-a/                          # General audit controls
    ├── module-b/                          # Infra & DB Migration controls
    ├── engagement/                        # Offering → discovery → WAF → architectures → deliverables
    ├── innersource/                       # Contribution + governance
    ├── evidence-tracker.mdx
    └── faq.mdx
```

---

## 🤝 Contributing (Innersource)

We treat this repo as **innersource**: every consultant who runs an engagement is expected to contribute back improvements. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and the [Content Governance](src/content/docs/innersource/content-governance.mdx) page.

---

## 📄 License

Content is provided for partner enablement purposes. Refer to your Microsoft Partner Agreement for usage terms.
