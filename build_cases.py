#!/usr/bin/env python3
"""Write the reel on the Cases page from the writeups. Quarto runs this before every render (_quarto.yml).

Every writeup in papers/ and work/ is a case and needs `countries: [...]`, `category:` and a figure: the reel shows its first
one, or the one that `image:` in its front matter names. Country names are those of the map file (Natural Earth). An
error stops the render."""
import difflib
import json
import re
import sys
from datetime import date
from html import escape
from pathlib import Path

from PIL import Image, ImageSequence

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "papers/index.qmd"
MAP = ROOT / "charts/assets/globe/countries-110m.json"
CATEGORIES = ["Compliance", "Supply chain", "Land use", "Security", "Monitoring"]  # owner, 2026-12-30: a buyer's words
INSTRUMENT = {"Monitoring"}  # these cases test what a sensor can detect, not a claim: the second color
KEY = """<div class="globe">
<p class="globe-key"><span>Verification</span> <span class="instrument">Detectability</span></p>
</div>"""
OFF_SITE = {"index", "skivu"}
THUMBS = ROOT / "charts/assets/case_thumbs"  # holds only what this script makes
THUMB_BOX = (520, 400)
FIGURE = re.compile(r"^!\[.*?\]\(([^)\s]+\.(?:png|jpe?g|gif))\)", re.M)
MARKED = re.compile(r"(<!-- cases:start -->\n).*?(<!-- cases:end -->)", re.S)


def field(front, name):
    m = re.search(rf'^{name}: *"?(.*?)"? *$', front, re.M)
    return m and m[1]


def read_case(path, known):
    """(case, errors) for one writeup."""
    _, front, text = path.read_text().split("---", 2)
    where = path.relative_to(ROOT)
    countries, category = field(front, "countries"), field(front, "category")
    if not countries or not category:
        return None, [f"{where}: a case needs `countries: [...]` and `category:`"]
    names = [n.strip() for n in countries.strip("[]").split(",")]
    errors = [f"{where}: {n!r} is not on the map; closest: {difflib.get_close_matches(n, known, cutoff=0.4)}"
              for n in names if n not in known]
    if category not in CATEGORIES:
        errors.append(f"{where}: category {category!r} is not one of {CATEGORIES}")
    first = FIGURE.search(text)
    named = field(front, "image") or (first and first[1])
    image = named and (ROOT / named.lstrip("/") if named.startswith("/") else path.parent / named)
    if not image or not image.exists():
        errors.append(f"{where}: a case needs a figure; found {named}")
    return {"title": field(front, "title"), "date": date.fromisoformat(field(front, "date")), "countries": names,
            "category": category, "image": image, "href": "/" + str(where.with_suffix(".html"))}, errors


def thumb(image, small):
    """Make the small copy when it is missing or older than the figure. An animation gives its last frame."""
    if not small.exists() or small.stat().st_mtime < image.stat().st_mtime:
        with Image.open(image) as full:
            for frame in ImageSequence.Iterator(full):
                last = frame.convert("RGB")
            last.thumbnail(THUMB_BOX)
            last.save(small, quality=84)


def drop_stale(folder, keep):
    for name in {p.name for p in folder.iterdir()} - set(keep):
        (folder / name).unlink()


def card(tag, attributes, case, small, title, detail):
    """One small figure of a reel: a link on the Cases page, a button on the Data Visualizations page."""
    color = ' class="instrument"' if case["category"] in INSTRUMENT else ""
    return (f'<{tag}{color} {attributes} data-countries="{escape("|".join(case["countries"]))}">'
            f'<img src="/{small.relative_to(ROOT)}" alt="" loading="lazy">'
            f'<b>{escape(title.replace("'", "’"), quote=False)}</b><small>{detail}</small></{tag}>')


def reel(name, noun, cards, *rest):
    """The page's block: the reel, the globe under it, and the line that a chosen country shows. Script: reel_globe.js."""
    return "\n".join([
        "```{=html}", f'<div id="{name}" data-noun="{noun}">',
        f'<div class="reel"><button class="arrow" aria-label="Earlier {noun}s" hidden>‹</button><div class="reel-strip">',
        *cards, f'</div><button class="arrow" aria-label="More {noun}s">›</button></div>', KEY,
        '<p class="globe-note" hidden><span></span> · <button>Show all</button></p>', *rest, "</div>", "```", ""])


def small_copy(case):
    """Named for the case and its figure, so that another figure makes a new copy."""
    return THUMBS / f"{Path(case['href']).stem}_{case['image'].stem}.jpg"


def entry(case):
    small = small_copy(case)
    thumb(case["image"], small)
    return card("a", f'href="{case["href"]}"', case, small, case["title"], f'{case["date"]:%B %Y} | {case["category"]}')


def known_countries():
    return [g["properties"]["name"] for g in json.loads(MAP.read_text())["objects"]["countries"]["geometries"]]


def main():
    known = known_countries()
    paths = [p for d in ("papers", "work") for p in sorted((ROOT / d).glob("**/*"))
             if p.suffix in (".md", ".qmd") and p.stem not in OFF_SITE]
    read = [read_case(p, known) for p in paths]
    errors = [e for _, es in read for e in es]
    if errors:
        sys.exit("build_cases failed:\n  " + "\n  ".join(errors))
    cases = sorted((c for c, _ in read), key=lambda c: c["date"], reverse=True)
    THUMBS.mkdir(exist_ok=True)
    block = reel("cases", "case", map(entry, cases))
    drop_stale(THUMBS, [small_copy(c).name for c in cases])
    old = PAGE.read_text()
    new, n = MARKED.subn(lambda m: m[1] + block + m[2], old)
    if n != 1:
        sys.exit(f"build_cases failed: {PAGE.relative_to(ROOT)} needs one pair of cases:start and cases:end markers")
    if new != old:  # an unchanged file does not make a running preview render again
        PAGE.write_text(new)
    print(f"build_cases: {len(cases)} cases")


if __name__ == "__main__":
    main()
