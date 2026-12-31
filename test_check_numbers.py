"""check_numbers.py: a wrong number on the page, or in the data, stops the render; a right one passes."""
import pytest

import check_numbers as c

ROWS = "place,year,ha\nA,2022,200\nA,2025,30\nB,2025,5\n"
ENTRY = {"page": "papers/p.md", "text": "to {:,.0f} ha by 2025", "file": "../proj/d.csv",
         "where": {"place": "A", "year": 2025}, "column": "ha"}


@pytest.fixture
def world(tmp_path):
    def make(words, day="2026-01-01", rows=ROWS):
        root = tmp_path / "site"
        for folder in (root / "papers", root / "work", tmp_path / "proj"):
            folder.mkdir(parents=True, exist_ok=True)
        (root / "papers/p.md").write_text(f"---\ntitle: P\ndate: {day}\n---\n{words}\n")
        (tmp_path / "proj/d.csv").write_text(rows)
        return root
    return make


def test_a_right_number_passes(world):
    assert c.check(world("It fell to 30 ha by 2025."), [ENTRY]) == ([], [])


@pytest.mark.parametrize("words", ["It fell to 31 ha by 2025.", "Nothing.", "to 30 ha by 2025, to 30 ha by 2025"])
def test_a_wrong_missing_or_doubled_number_stops(world, words):
    errors, _ = c.check(world(words), [ENTRY])
    assert len(errors) == 1 and "to 30 ha by 2025" in errors[0]


def test_changed_data_stops(world):
    assert c.check(world("to 30 ha by 2025", rows=ROWS.replace(",30", ",44")), [ENTRY])[0]


@pytest.mark.parametrize("change, words", [
    ({"text": "a fall of {:.0f}%", "fall_from": {"place": "A", "year": 2022}}, "a fall of 85%"),
    ({"text": "{:.0f} in all", "where": {"year": 2025}, "stat": "sum"}, "35 in all"),
    ({"text": "{} places", "where": {"year": 2025}, "stat": "count"}, "2 places")])
def test_falls_and_statistics(world, change, words):
    assert c.check(world(words), [ENTRY | change]) == ([], [])


@pytest.mark.parametrize("change", [{"where": {"year": 2025}}, {"where": {"place": "Z"}}, {"column": "km"},
                                    {"file": "../proj/gone.csv"}, {"text": "It fell"}])
def test_an_entry_that_cannot_be_recounted_stops(world, change):
    """Two rows with no statistic, no row, no column, no file in a folder that is there, no place for the number."""
    assert len(c.check(world("It fell to 30 ha by 2025."), [ENTRY | change])[0]) == 1


def test_a_copy_without_the_project_folder_says_so_and_goes_on(world):
    entry = ENTRY | {"file": "../elsewhere/d.csv"}
    assert c.check(world("no number"), [entry]) == ([], [entry])


@pytest.mark.parametrize("day, n, stops", [("2026-12-30", 0, False), ("2026-12-31", 4, True), ("2026-12-31", 5, False)])
def test_a_new_paper_needs_five(world, day, n, stops):
    assert bool(c.too_few(world("x", day), [ENTRY] * n)) == stops
