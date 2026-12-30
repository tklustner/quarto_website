#!/usr/bin/env python3
"""Layout checks for the site's lists and figure entries. The rules are in lessons_learned.md, Part A,
"Lists and figure entries". Quarto runs this before every render (_quarto.yml); a failure stops the render."""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHARTS = "charts/index.qmd"
FIGURE_ENTRY = re.compile(r"^\*\*[^*\n]+\?\*\*<br>\n[^*\n]+ \([^()\n]*–[^()\n]*\d{4}\)<br>\n"
                          r"\*[^\n]+ · From: \[(?P<title>[^\]]+)\]\((?P<link>[^)]+)\)\*\n\n"
                          r"!\[\]\(/charts/assets/[^)]+\)(?:\{[^}\n]*\})?\n", re.M)
PROOF_LINE = re.compile(r"^- \[(?P<title>[^\]]+)\]\((?P<link>/(?:work|papers)/[^)]+)\)", re.M)

errors = []


def body(page):
    """Page text without the front matter and HTML comments."""
    text = (ROOT / page).read_text().split("---", 2)[2]
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def sections(text):
    """[(heading, text)] split at `## `. The text before the first heading has heading None."""
    parts = re.split(r"^## (.+)\n", text, flags=re.M)
    return [(None, parts[0])] + list(zip(parts[1::2], parts[2::2]))


def cite(page, title, link):
    """Check link text against the writeup's title; return the writeup's date."""
    path = ROOT / link.lstrip("/") if link.startswith("/") else (ROOT / page).parent / link
    path = next((p for p in (path.with_suffix(".md"), path.with_suffix(".qmd")) if p.exists()), None)
    if path is None:
        errors.append(f"{page}: no writeup at {link}")
        return None
    front = path.read_text().split("---", 2)[1]
    want = re.search(r'^title: *"?(.*?)"? *$', front, re.M)[1]
    if title != want:
        errors.append(f'{page}: link text "{title}" is not the page title "{want}"')
    day = re.search(r"^date: *(\S+)", front, re.M)
    if day is None:
        errors.append(f"{path.relative_to(ROOT)}: no date in the front matter")
        return None
    return date.fromisoformat(day[1])


def newest_first(where, dates):
    known = [d for d in dates if d]
    if known != sorted(known, reverse=True):
        errors.append(f"{where}: not newest first")


def check_charts():
    newest = []
    for head, text in sections(body(CHARTS)):
        dates = [cite(CHARTS, m["title"], m["link"]) for m in FIGURE_ENTRY.finditer(text)]
        left = FIGURE_ENTRY.sub("", text).replace("---", "").strip()
        if left:
            errors.append(f"{CHARTS}: not question, place (date range), method and credit, image: {left.splitlines()[0]}")
        newest_first(f"{CHARTS}, {head}", dates)
        if head:
            newest.append((head, max(filter(None, dates), default=None)))
    if newest[0][0] != "Satellite Imagery":
        errors.append(f"{CHARTS}: Satellite Imagery is not the first section")
    newest_first(f"{CHARTS}, section order", [d for _, d in newest[1:]])


check_charts()
for path in sorted(ROOT.glob("services/*.qmd")):
    page = str(path.relative_to(ROOT))
    newest_first(f"{page}, proof links", [cite(page, m["title"], m["link"]) for m in PROOF_LINE.finditer(body(page))])

for path in sorted(p for d in ("papers", "work") for p in ROOT.glob(f"{d}/**/*") if p.suffix in (".md", ".qmd")):
    if path.stem not in ("index", "skivu") and "](/services/" not in path.read_text():  # skivu is off the site
        errors.append(f"{path.relative_to(ROOT)}: no last line that links to its service")

if errors:
    sys.exit("check_layout failed (rules: lessons_learned.md, Part A):\n  " + "\n  ".join(errors))
print("check_layout: ok")
