#!/usr/bin/env python3
"""Link every stylesheet and script that the site owns by the hash of its content (styles.css?v=6b34f0c4). Quarto runs
this after every render (_quarto.yml).

A browser keeps a file for 10 minutes, so without the hash a returning visitor gets a new page with the old styles.
A changed file now has a new address, and the browser asks for it. site_libs/ is Quarto's own and is left alone."""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
LINK = re.compile(r'((?:href|src)=")([^":?#]+\.(?:css|js))(?:\?v=\w+)?"')


def stamp(page, text):
    def link(m):
        built = (DOCS / m[2].lstrip("/") if m[2].startswith("/") else page.parent / m[2]).resolve()
        if not built.is_relative_to(DOCS) or built.is_relative_to(DOCS / "site_libs"):
            return m[0]
        name = built.relative_to(DOCS)
        source = ROOT / name if (ROOT / name).exists() else built  # the source is newer than its built copy
        return f'{m[1]}{m[2]}?v={hashlib.sha1(source.read_bytes()).hexdigest()[:8]}"'
    return LINK.sub(link, text)


def main():
    changed = 0
    for page in DOCS.rglob("*.html"):
        old = page.read_text()
        new = stamp(page, old)
        if new != old:
            page.write_text(new)
            changed += 1
    print(f"stamp_assets: {changed} pages changed")


if __name__ == "__main__":
    main()
