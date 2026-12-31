#!/usr/bin/env python3
"""Recount each paper's main numbers from its data and find them in the page (owner, 2026-12-30, papers board d3).
Quarto runs this before every render (_quarto.yml); a mismatch stops the render. The entries, and how to write one, are
in numbers.toml. A writeup dated after SINCE needs FEWEST entries; an older one may have some.

Data lives in the project folders beside this one. In a copy without those folders nothing can be recounted, so it says
how many numbers were left out and does not stop.
Test: python3 -m pytest -q test_check_numbers.py
"""
import csv
import re
import sys
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SINCE, FEWEST = date(2026, 12, 30), 5
STATS = {"count": len, "sum": sum, "mean": lambda v: sum(v) / len(v), "min": min, "max": max}


def value(rows, entry, where):
    """One cell, or a statistic of the cells, in the rows that match `where`."""
    hits = [r for r in rows if all(r[k] == str(v) for k, v in where.items())]
    if not hits or ("stat" not in entry and len(hits) > 1):
        raise ValueError(f"{len(hits)} rows match {where}")
    if entry.get("stat") == "count":
        return len(hits)
    cells = [float(r[entry["column"]]) for r in hits]
    return STATS[entry["stat"]](cells) if "stat" in entry else cells[0]


def recount(rows, entry):
    """The number the page should print: the value, or with `fall_from` the percent fall from those rows."""
    now = value(rows, entry, entry["where"])
    return 100 * (1 - now / value(rows, entry, entry["fall_from"])) if "fall_from" in entry else now


def check(root, entries):
    """(errors, entries whose project folder is not beside this copy)"""
    errors, absent = [], []
    for e in entries:
        path = root / e["file"]
        project = root.parent / Path(e["file"]).parts[1]
        if not project.exists():
            absent.append(e)
            continue
        try:
            with open(path, encoding="utf-8", newline="") as f:
                want = e["text"].format(recount(list(csv.DictReader(f)), e))
        except (OSError, KeyError, ValueError, ZeroDivisionError) as why:
            errors.append(f'{e["page"]}: "{e["text"]}" cannot be recounted from {e["file"]}: {why!r}')
            continue
        found = (root / e["page"]).read_text(encoding="utf-8").count(want)
        if want == e["text"] or found != 1:
            errors.append(f'{e["page"]}: the data gives "{want}"; the page has it {found} times, not once ({e["file"]})')
    return errors, absent


def too_few(root, entries):
    """Writeups dated after SINCE that have fewer than FEWEST entries."""
    out = []
    for path in sorted(p for d in ("papers", "work") for p in (root / d).rglob("*") if p.suffix in (".md", ".qmd")):
        parts = path.read_text(encoding="utf-8").split("---", 2)
        day = re.search(r"^date: *(\d{4}-\d\d-\d\d)", parts[1], re.M) if len(parts) == 3 else None
        page = path.relative_to(root).as_posix()
        n = sum(e["page"] == page for e in entries)
        if day and date.fromisoformat(day[1]) > SINCE and n < FEWEST:
            out.append(f"{page}: {n} of {FEWEST} main numbers in numbers.toml")
    return out


if __name__ == "__main__":
    entries = tomllib.loads((ROOT / "numbers.toml").read_text(encoding="utf-8"))["number"]
    errors, absent = check(ROOT, entries)
    if errors := errors + too_few(ROOT, entries):
        sys.exit("check_numbers failed (how to fix: top of numbers.toml):\n  " + "\n  ".join(errors))
    print(f"check_numbers: {len(entries) - len(absent)} recounted, ok"
          + (f"; {len(absent)} NOT RECOUNTED, their project folders are not beside this copy" if absent else ""))
