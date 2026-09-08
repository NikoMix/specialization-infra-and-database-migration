# Hugo content authoring rules

**Scope:** `content/**/*.md`

This site is built with **Hugo** (extended, >= 0.146.0) and the
[`NikoMix/ms-hugo-theme`](https://github.com/NikoMix/ms-hugo-theme) theme,
consumed as a **Hugo Module** pinned in `go.mod` / `go.sum`. There is no
vendored copy of the theme and no submodule.

Documentation pages follow a **strict template** for control pages so that the
Engagement Agent and the auto-generated GitHub Issues stay synchronised.

## Tables are the priority

Tables are the payload of this site: every control page is an evidence
checklist, an evidence-status grid and a gap table. `scripts/check-tables.py`
runs in CI and **blocks the deploy** if any Markdown table fails to become a
real `<table>`.

Rules that keep tables working:

- Leave a blank line **before and after** every table.
- **Never indent a table.** Four leading spaces makes Goldmark parse it as an
  indented code block, and the pipes are emitted as literal text. This is
  exactly how tables broke in the previous Astro/MDX build: tables nested inside
  `<Steps>` / `<TabItem>` sat four spaces past the list-item content indent and
  silently degraded.
- Inside a shortcode body, keep table rows at column 0.
- Do not put a table inside a numbered list item. Promote the step to a heading
  (`### 3. Do the thing`) and put the table after it at column 0. See
  `content/docs/audit-process.md`.
- Keep the column count consistent across all rows.
- Escape a literal `|` inside a cell as `\|`.
- Restructure or split any table wider than 5 columns; wide tables render poorly
  on mobile even inside the theme's scroll container.
- Use `- [ ] Item` for flat checklists, not table cells with empty checkboxes.

Run it locally before opening a PR:

```sh
hugo --environment production && python3 scripts/check-tables.py
```

## No MDX escaping

The old MDX build required `&lt;` for a bare `<`. Goldmark does not. Write
`RPO < 15 min` and `&` directly. Never write `&lt;` inside a fenced code block:
it is shown literally there.

The one thing to avoid is `<Word>` in prose. `unsafe = true` is enabled (the
theme needs it), so Goldmark swallows `<Word>` as raw HTML. Put it in backticks
or rephrase.

## Front matter

```yaml
---
title: "B.1.1 - Migration Delivery Capability"   # full control title, H1 on the page
linkTitle: "1.1 Migration Delivery Capability"   # short label for the nav rail
description: "One sentence, used for SEO and the page lede."
weight: 10                                       # ordering within the section
---
```

- `weight` drives nav order (`.Pages.ByWeight`). Use multiples of 10 so a page
  can be inserted later without renumbering.
- Omit `linkTitle` when it would duplicate `title`.
- `toc: false` suppresses the table of contents on a page that does not need one.

## Shortcodes

The theme ships: `alert`, `cards`, `card`, `tabs`, `tab`, `accordion`, `badge`,
`button`, `columns`, `icon`, `figure`, `video`.

Use the percent form when the body is Markdown and the angle form when it is
not. Bodies must be at column 0.

| Old Starlight component | Hugo equivalent |
|---|---|
| `<Aside type="note">` | `alert` with `type="note"` (percent form) |
| `<Aside type="tip">` | `alert` with `type="tip"` |
| `<Aside type="caution">` | `alert` with `type="warning"` |
| `<Aside type="danger">` | `alert` with `type="caution"` |
| `:::caution[Title]` | `alert` with `type="warning" title="Title"` |
| `<CardGrid>` | `cards` (angle form) |
| `<Card title="X" icon="y">` | `card` with `title="X" icon="y"` (percent form) |
| `<Tabs>` | `tabs` (angle form) |
| `<TabItem label="X">` | `tab` with `title="X"` (percent form) |
| `<Steps>` | nothing: a plain ordered list, or `###` headings |

Alert types are `note`, `tip`, `important`, `warning`, `caution`. Prefer the
Markdown alert syntax where no custom title is needed:

```md
> [!NOTE]
> Useful information a reader should know.
```

Icon names must exist in the theme's `assets/svg/icons/`, for example
`checkmark`, `document`, `star`, `flash`, `grid`, `list`, `info`, `lightbulb`,
`shield`, `warning`, `collections`, `settings`, `book`, `github`.

## Links

- Internal links are **root-relative** and end with a trailing slash:
  `/docs/module-a/2-1-service-delivery-methodology/`.
  Relative `../foo/` links do **not** work reliably: Hugo resolves them against
  the content tree, not the URL, and every page now sits one level deeper under
  `/docs/`.
- Downloadable workfiles live in `static/templates/` and are linked as
  `/templates/engagement/foo.xlsx`. `layouts/_markup/render-link.html` applies
  `relURL` so these survive the `/<repo>/` GitHub Pages subpath.
- A link that does not resolve to a page **warns during a production build**.
  Read the build output.

## Control page template (Module A / Module B)

Every file in `content/docs/module-a/` and `content/docs/module-b/` follows this
structure:

```md
---
title: "<MODULE>.<SECTION>.<ITEM> - <Short Title>"
linkTitle: "<SECTION>.<ITEM> <Short Title>"
description: "<One-sentence summary>"
weight: <integer, multiple of 10>
---

## What the Auditor Checks

<Short prose paragraph>

**Typical questions:**
- <Q1>
- <Q2>

---

## Required Evidence Checklist

| # | Evidence Item | Accepted Formats | Status |
|---|---|---|---|
| 1 | **<Item name>** | PDF, Word, Excel | ⬜ |

---

## Evidence Guidance

### <Item 1 name>
<How to produce or collect it>

---

## Evidence Status

| Evidence Item | Owner | Due Date | Status | Notes |
|---|---|---|---|---|
| <Item 1> | | | ⬜ | |

---

## Common Gaps

| Gap | Remediation |
|---|---|
| <Gap> | <Fix> |
```

## Engagement playbook page template

Every file in `content/docs/engagement/` follows the same shape: a download
alert at the top, then `When to use this`, `Inputs you need from the customer`
(a table), `Step-by-step` (an ordered list), `Output: customer-ready
deliverable`, and `Reuse & contribute back`.

## Status icons (mandatory)

Use only these three icons in a `Status` column:

| Icon | Meaning |
|---|---|
| `⬜` | Not started |
| `🟡` | In progress |
| `✅` | Complete |

## Cross-references

- Control numbers in prose always use dots: `A.2.1`, `B.3.1`. Never `A2.1`.
- **Filenames must not contain dots**: they end up in the URL slug. Use
  `2-1-foo.md` (URL `/docs/module-a/2-1-foo/`), not `2.1-foo.md`.
- Never link to GitHub Issues by hard-coded number: they vary per fork.

## Section index pages

Every content directory needs an `_index.md` with a `title`, `description` and
`weight`, otherwise the section renders with a generated title and sorts last.

## The vendored chroma partial

`assets/scss/vendor/_chroma.scss` is a copy of a theme file. It is required
because Hugo Modules are Go modules and the Go toolchain refuses to package any
directory named `vendor/`, so the theme's own copy never reaches consumers. The
file's header comment explains it in full. Delete it if the theme ever moves
that file out of `vendor/`.

## When evidence requirements change

If you add, remove, or reword an evidence item on a control page, you **must**
make the matching edit to `.github/scripts/create-issues.sh` so the
auto-created issue checkboxes stay aligned. The doc and the issue are a single
source of truth in two forms.
