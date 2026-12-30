#!/usr/bin/env python3
"""Write the reel and the globe on the Data Visualizations page, and the small copy of each figure. Quarto runs this
before every render (_quarto.yml).

The entries in charts/index.qmd are the source: write one as before (rules: lessons_learned.md, Part A). Its country and
color come from the paper that its "From:" credit names. check_layout.py runs next and stops a malformed entry."""
import re
import sys
from pathlib import Path

from build_cases import card, drop_stale, known_countries, read_case, reel, thumb

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "charts/index.qmd"
THUMBS = ROOT / "charts/assets/thumbs"  # holds only what this script makes
KIND = {"Satellite Imagery": "Satellite", "Charts": "Chart", "Maps": "Map", "Models": "Model", "Animated": "Animation"}
ENTRY = re.compile(r"^\*\*(?P<question>[^*\n]+\?)\*\*<br>\n[^*\n]+<br>\n\*[^\n]+ · From: \[[^\]]+\]\((?P<link>[^)]+)\)\*\n\n"
                   r"!\[\]\(/(?P<image>charts/assets/[^)]+)\)", re.M)
MARKED = re.compile(r"(<!-- reel:start -->\n).*?(<!-- reel:end -->)", re.S)


def paper_of(link):
    base = (PAGE.parent / link).resolve()
    return next(p for p in (base.with_suffix(".md"), base.with_suffix(".qmd")) if p.exists())


def figure(kind, entry, case):
    image = ROOT / entry["image"]
    small = THUMBS / f"{image.stem}.jpg"
    thumb(image, small)
    places = ", ".join(c.replace("Central African Rep.", "CAR") for c in case["countries"])
    return card("button", f'data-image="{image.name}"', case, small, entry["question"], f"{kind} | {places}")


def deal(rows):
    """Order the figures so that no two neighbors come from one case (owner, 2026-12-30): one figure of each case in
    turn, newest case first, in the page's order within a case. A case that holds more than half of what is left goes
    next, or its last figures would end up side by side."""
    left = {}
    for row in sorted(rows, key=lambda row: row[2]["date"], reverse=True):
        left.setdefault(row[2]["href"], []).append(row)
    dealt, turns, last = [], dict.fromkeys(left, 0), None
    while left:
        free = [c for c in left if c != last] or list(left)
        total = sum(map(len, left.values()))
        last = next((c for c in free if 2 * len(left[c]) > total), None) or min(free, key=turns.get)
        turns[last] += 1
        dealt.append(left[last].pop(0))
        if not left[last]:
            del left[last]
    return dealt


def main():
    THUMBS.mkdir(exist_ok=True)
    known, page = known_countries(), PAGE.read_text()
    parts = re.split(r"^## (.+)\n", page, flags=re.M)
    unknown = [head for head in parts[1::2] if head not in KIND]
    if unknown:
        sys.exit(f"build_charts failed: section {unknown} is not one of {list(KIND)}")
    rows = [(KIND[head], entry, read_case(paper_of(entry["link"]), known)[0])
            for head, text in zip(parts[1::2], parts[2::2]) for entry in ENTRY.finditer(text)]
    cards = [figure(*row) for row in deal(rows)]
    drop_stale(THUMBS, [Path(e["image"]).stem + ".jpg" for _, e, _ in rows])
    block = reel("viz", "figure", cards, '<dialog><button class="close" aria-label="Close">×</button><div class="figure"></div></dialog>')
    new, n = MARKED.subn(lambda m: m[1] + block + m[2], page)
    if n != 1:
        sys.exit("build_charts failed: charts/index.qmd needs one pair of reel:start and reel:end markers")
    if new != page:  # an unchanged file does not make a running preview render again
        PAGE.write_text(new)
    print(f"build_charts: {len(cards)} figures")


if __name__ == "__main__":
    main()
