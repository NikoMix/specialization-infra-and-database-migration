## What does this PR change?

<!-- 1–3 sentences. What did you change, in plain language. -->

## Engagement phase

<!-- Tick all that apply -->

- [ ] Qualification / offering
- [ ] Discovery / assessment
- [ ] Architecture / HLD
- [ ] Build / LLD
- [ ] Migration / cutover runbook
- [ ] KT / hypercare
- [ ] Audit evidence
- [ ] Innersource governance / tooling

## Control mapping

<!-- If this PR changes audit content, name the controls (e.g. A.2.1, B.3.1). -->
<!-- If it's an engagement template, name the engagement page it relates to. -->

Controls touched:

- 

## Why?

<!-- The trigger: a customer engagement, an audit finding, a missing piece of guidance. -->

## How was this validated?

- [ ] `hugo --environment production` succeeds locally with no warnings
- [ ] `python3 scripts/check-tables.py` passes (every table rendered as a real `<table>`)
- [ ] Reviewed all changed pages in `hugo server`
- [ ] No new dotted filenames under `content/docs/`
- [ ] No table is indented, and no table sits inside a numbered list item
- [ ] Internal links are root-relative (`/docs/...`) with a trailing slash
- [ ] If evidence checklists changed: `.github/scripts/create-issues.sh` updated to match

## Reviewer hints

<!-- Specific files or sections to look at first. Open questions. -->
