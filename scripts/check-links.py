#!/usr/bin/env python3
"""Assert every internal link in the built site resolves under the deployed base path.

This site is published to GitHub Pages at a *project subpath*
(`https://<owner>.github.io/<repo>/`), which is where internal links quietly go
wrong. Hugo's `relURL` treats a leading slash as "already relative to the host
root" and returns it unchanged:

    relURL "/templates/x.docx"  ->  /templates/x.docx          (404 under a subpath)
    relURL  "templates/x.docx"  ->  /<repo>/templates/x.docx   (correct)

So any template or shortcode that pipes a leading-slash path through `relURL`
emits a link that works locally at `/` and breaks on the deployed site. Nothing
in the build fails, and the page still renders -- only the link is dead.

Two assertions, per internal href/src in every rendered page:

  1. PREFIX   It must start with the deployed base path.
  2. TARGET   It must resolve to a file Hugo actually emitted, either directly
              or as `<path>/index.html`.

The base path is read from the canonical URL Hugo wrote into `public/index.html`,
so the check configures itself from the build it is checking.

Usage:
    hugo --environment production --baseURL "https://owner.github.io/repo/"
    python3 scripts/check-links.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

ATTR = re.compile(r"""\b(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))""", re.I)
CANONICAL = re.compile(
    r"""<link[^>]+rel=["']?canonical["']?[^>]*href=["']?([^"'\s>]+)""", re.I
)
SKIP_SCHEMES = ("http://", "https://", "//", "mailto:", "tel:", "data:", "javascript:")


def base_path() -> str:
    index = PUBLIC / "index.html"
    if not index.exists():
        print("public/index.html not found - run `hugo` first", file=sys.stderr)
        sys.exit(2)
    m = CANONICAL.search(index.read_text(encoding="utf-8", errors="replace"))
    if not m:
        print("no canonical URL in public/index.html - cannot determine base path", file=sys.stderr)
        sys.exit(2)
    path = urlsplit(m.group(1)).path
    if not path.endswith("/"):
        path += "/"
    return path


def resolves(rel: str) -> bool:
    """`docs/faq/` -> public/docs/faq/index.html; `templates/x.docx` -> that file."""
    target = PUBLIC / unquote(rel)
    if target.is_file():
        return True
    if (target / "index.html").is_file():
        return True
    return False


def main() -> int:
    base = base_path()
    print(f"base path: {base}")

    missing_prefix: list[str] = []
    unresolved: list[str] = []
    checked = 0

    for html in sorted(PUBLIC.rglob("*.html")):
        page = html.relative_to(PUBLIC).as_posix()
        text = html.read_text(encoding="utf-8", errors="replace")
        for m in ATTR.finditer(text):
            raw = (m.group(1) or m.group(2) or m.group(3) or "").strip()
            if not raw or raw.startswith("#") or raw.lower().startswith(SKIP_SCHEMES):
                continue
            if not raw.startswith("/"):
                continue  # document-relative; the browser resolves it correctly
            path = urlsplit(raw).path
            checked += 1
            if not path.startswith(base):
                missing_prefix.append(f"{page}: {raw}  (expected to start with {base})")
                continue
            if not resolves(path[len(base):]):
                unresolved.append(f"{page}: {raw}  (no such file in public/)")

    if checked == 0:
        print("FAIL: no internal links examined - the checker is not looking at anything",
              file=sys.stderr)
        return 1

    if missing_prefix or unresolved:
        print(f"FAIL: {len(missing_prefix)} link(s) missing the base path, "
              f"{len(unresolved)} unresolved, out of {checked} checked:", file=sys.stderr)
        for f in missing_prefix[:40]:
            print("  [prefix] " + f, file=sys.stderr)
        for f in unresolved[:40]:
            print("  [target] " + f, file=sys.stderr)
        extra = len(missing_prefix) + len(unresolved) - 80
        if extra > 0:
            print(f"  ... and {extra} more", file=sys.stderr)
        return 1

    print(f"OK: {checked} internal links all carry the base path and resolve to emitted files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
