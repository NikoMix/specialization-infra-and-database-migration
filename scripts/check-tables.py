#!/usr/bin/env python3
"""Assert every Markdown table in `content/` renders as a real HTML <table>.

This exists because tables are the primary payload of this site: every audit
control page is an evidence checklist, an evidence-status grid and a gap table.
In the previous Astro/MDX build they silently degraded -- a table indented
inside a `<Steps>`/`<TabItem>` block is four spaces past the list-item content
indent, so MDX parsed it as an *indented code block* and emitted the pipe
characters verbatim inside <pre><code>. The page still built, and the defect was
only visible by looking at it.

The check has two independent halves, because either alone can be fooled:

  1. COUNT   Per page, the number of Markdown delimiter rows (`|---|---|`)
             outside fenced code blocks must equal the number of <table>
             elements in that page's rendered HTML. Catches tables that
             vanished or were absorbed into something else.

  2. SYMPTOM No rendered page may contain a pipe-delimiter sequence in its text.
             Catches a table that "rendered" as literal text or as a code block,
             which the count alone would miss if the counts happened to line up.

Usage:
    hugo --environment production
    python scripts/check-tables.py

Exits non-zero and prints every offending page on failure.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
PUBLIC = ROOT / "public"

FENCE = re.compile(r"^\s*(?:```+|~~~+)")
# A GFM delimiter row: | --- | :---: | ---: |   (at least one column)
DELIMITER = re.compile(r"^\s*\|(?:\s*:?-{3,}:?\s*\|)+\s*$")
# The same shape surviving into rendered output means the table did not render.
SYMPTOM = re.compile(r"\|\s*:?-{3,}:?\s*\|")
TABLE_TAG = re.compile(r"<table[\s>]", re.I)


def markdown_tables(md: Path) -> int:
    """Count tables in a Markdown file, ignoring fenced code blocks."""
    count = 0
    in_fence = False
    for line in md.read_text(encoding="utf-8").splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence and DELIMITER.match(line):
            count += 1
    return count


def rendered_path(md: Path) -> Path:
    """content/docs/foo.md -> public/docs/foo/index.html"""
    rel = md.relative_to(CONTENT)
    if rel.name == "_index.md":
        return PUBLIC / rel.parent / "index.html"
    return PUBLIC / rel.parent / rel.stem / "index.html"


def main() -> int:
    if not PUBLIC.exists():
        print("public/ not found - run `hugo` first", file=sys.stderr)
        return 2

    failures: list[str] = []
    total_md = total_html = pages = 0

    for md in sorted(CONTENT.rglob("*.md")):
        expected = markdown_tables(md)
        html_file = rendered_path(md)
        rel = md.relative_to(ROOT).as_posix()

        if not html_file.exists():
            failures.append(f"{rel}: no rendered page at {html_file.relative_to(ROOT).as_posix()}")
            continue

        html = html_file.read_text(encoding="utf-8")
        actual = len(TABLE_TAG.findall(html))

        pages += 1
        total_md += expected
        total_html += actual

        if expected != actual:
            failures.append(
                f"{rel}: {expected} Markdown table(s) but {actual} <table> element(s) "
                f"in {html_file.relative_to(ROOT).as_posix()}"
            )

    # Symptom sweep across everything Hugo emitted, including pages with no
    # Markdown source of their own (section indexes, taxonomy pages).
    for html_file in sorted(PUBLIC.rglob("*.html")):
        text = html_file.read_text(encoding="utf-8", errors="replace")
        if SYMPTOM.search(text):
            failures.append(
                f"{html_file.relative_to(ROOT).as_posix()}: unrendered table markup "
                f"present in output (pipe delimiter row leaked into the page)"
            )

    if total_md == 0:
        print("FAIL: found 0 Markdown tables - the checker is not looking at anything", file=sys.stderr)
        return 1

    if failures:
        print(f"FAIL: {len(failures)} problem(s) across {pages} page(s):", file=sys.stderr)
        for f in failures:
            print(f"  {f}", file=sys.stderr)
        return 1

    print(f"OK: {total_md} Markdown tables -> {total_html} rendered <table> elements across {pages} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
