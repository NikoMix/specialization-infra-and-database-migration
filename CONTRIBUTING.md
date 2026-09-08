# Contributing

This repository is **innersource**. Every consultant who runs an engagement is expected to contribute back improvements they would have wanted when they started.

## What to contribute

- **Control evidence guidance** — clarifications, missing tips, regional variants
- **Engagement templates** — improved Word / PowerPoint / Excel workfiles
- **Reference architectures** — new patterns observed in the field
- **Lessons learned** — short post-engagement notes on what worked / what didn't
- **Audit feedback** — what the auditor actually asked vs. what we predicted

## Workflow

1. **Open an issue first** using one of the templates under `.github/ISSUE_TEMPLATE/`.
   Pick the right template: `control-improvement`, `template-improvement`, or `lesson-learned`.
2. **Branch from `main`** using the naming convention `<type>/<short-slug>`, e.g.
   `lesson-learned/sql-mi-private-dns-gotcha` or `control-improvement/b-3-1-cert-table`.
3. **One change per PR.** Small PRs get reviewed fast.
4. **Fill in the PR template** completely — including the engagement phase the
   improvement maps to and the control it relates to.
5. **Review SLA** — code owners aim to review within **3 business days**. Ping in
   the PR if it has been longer than 5.

## Branch naming

| Prefix | Use for |
|---|---|
| `control-improvement/` | Changes to audit control evidence guidance (Module A / B pages) |
| `template-improvement/` | Changes to engagement playbook templates or workfiles |
| `reference-architecture/` | New or updated reference architectures |
| `lesson-learned/` | Post-engagement learnings |
| `fix/` | Bug fixes (broken links, typos, build errors) |
| `chore/` | Dependencies, workflows, tooling |

## Style

Follow [`.github/memories/hugo-content.md`](.github/memories/hugo-content.md) for
all content rules. The essentials:

- **Tables**: blank line before and after; consistent column count; escape `|` as
  `\|` inside cells; use `- [ ] Item` for flat checklists.
- **Never indent a table**, and never put one inside a numbered list item. Four
  leading spaces turns it into a code block and the pipes render as literal text.
  Promote the step to a `###` heading and put the table after it at column 0.
- **No MDX escaping.** Write `RPO < 15 min` and `&` directly — Goldmark handles
  them. Only `<Word>` needs care; put it in backticks.
- **Internal links are root-relative** with a trailing slash:
  `/docs/module-b/3-1-certifications/`. Downloadable workfiles are
  `/templates/engagement/foo.xlsx`.
- **Filenames must not contain dots** — they end up in the URL slug. Use
  `2-1-foo.md`.
- If you change an evidence checklist, make the matching edit to
  `.github/scripts/create-issues.sh` so the generated issue stays in sync.

## Code of conduct

Be specific and prescriptive, not vague. Be kind. Assume your reviewer is a busy peer. Disagree by writing a better PR.

## Local development

Requires Hugo extended ≥ 0.146.0 and Go ≥ 1.23.

```bash
hugo mod graph     # fetch the remote theme pinned in go.mod
hugo server        # http://localhost:1313/
```

Before opening your PR:

```bash
hugo --environment production
python3 scripts/check-tables.py
```

Both run in CI on every pull request, and the table check blocks the deploy. A
green local build with a clean table check is the minimum bar. Read the build
output: unresolvable internal links warn rather than fail, so they are easy to
miss.
