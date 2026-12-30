#!/usr/bin/env python3
"""Write the list on the Cases page from the writeups' front matter. Quarto runs this before every render (_quarto.yml).

Every writeup in papers/ and work/ is a case and needs `countries: [...]` and `category:`. Country names are those of the
map file (Natural Earth). An error stops the render."""
import difflib
import json
import re
import sys
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "papers/index.qmd"
MAP = ROOT / "charts/assets/globe/countries-110m.json"
CATEGORIES = ["Compliance", "Supply chain", "Land use", "Security", "Monitoring"]  # owner, 2026-12-30: a buyer's words
INSTRUMENT = {"Monitoring"}  # these cases test what a sensor can detect, not a claim: the second color
KEY = """<div id="case-globe">
<p id="case-key"><span>Is the claim right?</span> <span class="instrument">Could the satellite detect it?</span></p>
</div>"""
OFF_SITE = {"index", "skivu"}
MARKED = re.compile(r"(<!-- cases:start -->\n).*?(<!-- cases:end -->)", re.S)


def field(front, name):
    m = re.search(rf'^{name}: *"?(.*?)"? *$', front, re.M)
    return m and m[1]


def read_case(path, known):
    """(case, errors) for one writeup."""
    front = path.read_text().split("---", 2)[1]
    where = path.relative_to(ROOT)
    countries, category = field(front, "countries"), field(front, "category")
    if not countries or not category:
        return None, [f"{where}: a case needs `countries: [...]` and `category:`"]
    names = [n.strip() for n in countries.strip("[]").split(",")]
    errors = [f"{where}: {n!r} is not on the map; closest: {difflib.get_close_matches(n, known, cutoff=0.4)}"
              for n in names if n not in known]
    if category not in CATEGORIES:
        errors.append(f"{where}: category {category!r} is not one of {CATEGORIES}")
    return {"title": field(front, "title"), "date": date.fromisoformat(field(front, "date")), "countries": names,
            "category": category, "href": "/" + str(where.with_suffix(".html"))}, errors


def entry(case):
    title = escape(case["title"].replace("'", "’"), quote=False)
    kind = ' class="instrument"' if case["category"] in INSTRUMENT else ""
    return (f'<li><a{kind} href="{case["href"]}" data-countries="{escape("|".join(case["countries"]))}">'
            f'<span class="case-title">{title}</span>'
            f'<small>{case["date"]:%B %Y} | <span class="case-category">{case["category"]}</span></small></a></li>')


def main():
    known = [g["properties"]["name"] for g in json.loads(MAP.read_text())["objects"]["countries"]["geometries"]]
    paths = [p for d in ("papers", "work") for p in sorted((ROOT / d).glob("**/*"))
             if p.suffix in (".md", ".qmd") and p.stem not in OFF_SITE]
    read = [read_case(p, known) for p in paths]
    errors = [e for _, es in read for e in es]
    if errors:
        sys.exit("build_cases failed:\n  " + "\n  ".join(errors))
    cases = sorted((c for c, _ in read), key=lambda c: c["date"], reverse=True)
    block = "\n".join(["```{=html}", '<div id="cases">', KEY, "<ul>", *map(entry, cases),
                       "</ul>", "</div>", '<div id="case-tip" hidden></div>', "```", ""])
    old = PAGE.read_text()
    new, n = MARKED.subn(lambda m: m[1] + block + m[2], old)
    if n != 1:
        sys.exit(f"build_cases failed: {PAGE.relative_to(ROOT)} needs one pair of cases:start and cases:end markers")
    if new != old:  # an unchanged file does not make a running preview render again
        PAGE.write_text(new)
    print(f"build_cases: {len(cases)} cases")


if __name__ == "__main__":
    main()
