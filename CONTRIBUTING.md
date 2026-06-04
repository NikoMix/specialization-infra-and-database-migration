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

- Follow `.github/memories/mdx-content.md` for all MDX content rules.
- Tables: blank line before and after; consistent column count; escape `|` as `\|` inside cells; use `- [ ] Item` checklists.
- Escape `<` followed by letter/digit/space in prose as `&lt;` (MDX 3 parses it as a JSX tag otherwise).
- Filenames must not contain dots — Starlight strips them from URL slugs. Use `2-1-foo.mdx`.
- Cross-link controls with **relative** paths (Astro doesn't auto-prefix `base` on absolute links).

## Code of conduct

Be specific and prescriptive, not vague. Be kind. Assume your reviewer is a busy peer. Disagree by writing a better PR.

## Local development

```bash
npm install
npm run dev
```

Then run `npm run build` before opening your PR. The same build runs in CI; a green local build is the minimum bar.
