# MDX content authoring rules

**Scope:** `src/content/docs/**/*.mdx`

This repository's documentation pages follow a **strict template** for control pages so that the Engagement Agent and the auto-generated GitHub Issues stay synchronised. Follow these rules whenever editing or creating MDX files.

## ⚠️ MDX syntax gotchas

MDX 3 (Astro 6 / Starlight 0.39) parses `<` followed by a letter, digit, or space as the start of a JSX tag. This breaks the build with `Unexpected character '...' before name`.

**Always escape these patterns:**

| ❌ Wrong | ✅ Right |
|---|---|
| `target <2 business days` | `target &lt; 2 business days` |
| `latency <100ms` | `latency &lt; 100ms` |
| `<6 months coverage` | `&lt; 6 months coverage` |
| `if x < 5 then` (in prose) | `if x &lt; 5 then` |
| `&` standalone in prose | `&amp;` |

Inside fenced code blocks (` ``` `) characters are NOT parsed as MDX — so you don't need to escape there.

## Tables

- Always leave a blank line **before AND after** every table.
- Keep column count consistent across all rows.
- Escape literal `|` characters inside cells as `\|`.
- Restructure or split any table that exceeds 5 columns — wide tables render poorly on mobile.
- Use `- [ ] Item` for checklists, not table cells with empty checkboxes, when the items are flat (no extra metadata).

## Starlight components

- Always include a short prose sentence **before** any component block (Aside, Steps, Tabs, CardGrid) so the surrounding context is clear.
- Allowed components: `Aside`, `Steps`, `Card`, `CardGrid`, `Tabs`, `TabItem` (import from `@astrojs/starlight/components`).
- Do not introduce third-party React components or build-time data fetchers.

## Links

- Use **relative** paths (`../module-a/2-1-foo/`), not absolute (`/module-a/2-1-foo/`). Astro doesn't auto-prefix `base` on absolute markdown links.
- Always end internal page links with a trailing slash.

## Control page template (Module A / Module B)

Every file in `src/content/docs/module-a/` and `src/content/docs/module-b/` must follow this exact structure:

```mdx
---
title: "<MODULE>.<SECTION>.<ITEM> – <Short Title>"
description: <One-sentence summary used by Starlight + search engines>
sidebar:
  label: "<SECTION>.<ITEM> <Short Title>"
  order: <integer>
---

import { Aside } from '@astrojs/starlight/components';

## What the Auditor Checks

<Short prose paragraph>

**Typical questions:**
- <Q1>
- <Q2>
- <Q3>

---

## Required Evidence Checklist

| # | Evidence Item | Accepted Formats | Status |
|---|---|---|---|
| 1 | **<Item name>** | PDF, Word, Excel | ⬜ |

<Aside type="tip">
  <Optional shortcut or pro tip>
</Aside>

---

## Evidence Guidance

### <Item 1 name>
<How to produce / collect it>

---

## Evidence Status

| Item | Owner | Status | Last Updated | Notes |
|---|---|---|---|---|
| <Item 1> | | ⬜ Not started | | |

---

## Common Gaps

| Gap | Remediation |
|---|---|
| <Gap> | <Fix> |
```

## Engagement playbook page template

Every file in `src/content/docs/engagement/` follows:

```mdx
---
title: "<Section> – <Title>"
description: <One-sentence summary>
sidebar:
  label: "<Short label>"
  order: <integer>
---

import { Aside, Steps } from '@astrojs/starlight/components';

## When to use this

<Short paragraph — which engagement phase, which customer signal>

## Inputs you need from the customer

| # | Input | Source | Format |
|---|---|---|---|

## Step-by-step

<Steps>
1. ...
</Steps>

## Output: customer-ready deliverable

<What the consultant hands to the customer at the end of this step — link to a template>

## Reuse & contribute back

<Aside type="tip">
  Found a missing question, control, or template variant during your engagement?
  Open a PR against `src/content/docs/engagement/...` or raise an issue with the
  `innersource` label.
</Aside>
```

## Status icons (mandatory)

Use only these three icons in the `Status` column:

| Icon | Meaning |
|---|---|
| `⬜` | Not started |
| `🟡` | In progress |
| `✅` | Complete |

## Cross-references

- Control numbers in prose always use dots: `A.2.1`, `B.3.1`. Never `A2.1` or just `2.1`.
- Cross-link controls with **relative** paths.
- **Filenames must NOT contain dots** — Starlight strips them from URL slugs. Use `2-1-foo.mdx` (slug `/module-a/2-1-foo/`) not `2.1-foo.mdx`.
- Never link to GitHub Issues by hard-coded number — they vary per fork.

## Downloadable workfiles

Reference downloadable Word / Excel / PowerPoint templates from MDX using:

```mdx
<Aside type="tip" title="Download the workfile">
  [📄 Download the foo template](${import.meta.env.BASE_URL}templates/engagement/foo.docx)
</Aside>
```

The `BASE_URL` interpolation ensures the link works when the site is served from a `/repo/` subpath on GitHub Pages.

## When evidence requirements change

If you add, remove, or reword an evidence item in a control page, you **must** make the matching edit to `.github/scripts/create-issues.sh` so the auto-created issue checkboxes stay aligned. The doc and the issue are a single source of truth in two forms.
