#!/usr/bin/env python3
"""Write the rows of the Services page, one per offer, each with a small drawing. Quarto runs this before every render
(_quarto.yml).

A drawing shows one finding of a published case. `sentence` is that finding, word for word: when the case no longer
holds it, the render stops, so that a corrected case cannot leave an old number here. The colors and type are in
styles.css, "Services"."""
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "services/index.qmd"
LAND = ROOT / "charts/assets/globe/land_small.txt"  # Natural Earth, 1:110m, as a globe of radius 31 at (311, 35)
MARKED = re.compile(r"(<!-- services:start -->\n).*?(<!-- services:end -->)", re.S)


def svg(height, label, body):
    return f'<svg viewBox="0 0 440 {height}" role="img" aria-label="{escape(label)}">{body}</svg>'


def text(x, y, words, cls="", anchor="start"):
    return f'<text x="{x:g}" y="{y:g}" class="{cls}" text-anchor="{anchor}">{escape(words)}</text>'


def bar(x, y, w, cls, h=16):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h}" class="{cls}"/>'


def circle(x, y, r, cls):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/>'


def mirror_trade():
    k = 250 / 58  # width of one percentage point
    return svg(68, "Rwanda's reported 58% rise in tin ore exports is 25% once low-value lots are removed.",
               text(0, 12, "Rise in Rwanda’s tin ore exports, 2025")
               + bar(0, 24, 58 * k, "ref") + text(260, 37, "58%", "num") + text(298, 37, "as reported")
               + bar(0, 48, 25 * k, "hot") + bar(25 * k, 48.5, 33 * k, "gone", 15)
               + text(260, 61, "25%", "num") + text(298, 61, "low-value lots out"))


def war_risk():
    body = text(0, 12, "Six candidate strike sites, Ras Isa oil terminal, 2025")
    for x, n, label in ((0, 3, "traffic nearby"), (150, 2, "water or bare sand")):
        for cx in range(x + 11, x + 11 + n * 30, 30):
            body += circle(cx, 38, 10, "ring") + f'<path d="M{cx - 7} 45L{cx + 7} 31" class="line"/>'
        body += text(x, 68, label)
    return svg(74, "Of six candidate sites, three are screened out for traffic and two for water or bare sand. One, a "
               "cluster of storage tanks, passes.", body + circle(331, 38, 10, "hot") + text(320, 68, "passes: tanks", "num"))


def claim_check():
    body = (text(0, 12, "Punjab’s fires first detected before 15:00, about when the main")
            + text(0, 30, "satellite of the official count makes its last daytime pass"))
    for y, year, share in ((42, "2021", 39), (66, "2026", 1)):
        w = 250 * share / 100
        body += (text(0, y + 13, year) + bar(42, y, w, "hot") + bar(43 + w, y + 0.5, 249 - w, "gone", 15)
                 + text(302, y + 13, f"{share}%", "num"))
    return svg(86, "In 2021, 39% of Punjab's fires are first detected before 15:00, about when the official count's main "
               "satellite makes its last daytime pass. In 2026, 1% are.", body)


def ground_truth():
    def arrow(x):
        return f'<path d="M{x} 36h34m-7 -5l7 5l-7 5" class="line"/>'
    message = ('<path d="M9 14h60q8 0 8 8v20q0 8 -8 8h-42q-5 7 -13 9q3 -4 2 -9h-7q-8 0 -8 -8v-20q0 -8 8 -8z" '
               'class="ring"/><path d="M12 27h52M12 37h34" class="line"/>')
    report = bar(146, 8, 60, "ring", 54) + "".join(
        bar(156, y, 7, "hot", 7) + f'<path d="M171 {y + 3.5}h25" class="line"/>' for y in (17, 31, 45))
    # The dots are for show, not places where the system runs.
    dots = [(297, 31, "hot"), (316, 39, "light"), (313, 47, "hot"), (321, 23, "light"), (308, 13, "hot")]
    globe = (circle(311, 35, 31, "sea") + f'<path d="{LAND.read_text().strip()}" class="land"/>'
             + circle(311, 35, 31, "ring") + "".join(circle(x, y, 3.5, cls) for x, y, cls in dots))
    return svg(88, "A text message becomes a structured report, then a point on a live map.",
               message + arrow(92) + report + arrow(222) + globe + text(1, 82, "text message") + text(146, 82, "report")
               + text(311, 82, "live map", anchor="middle"))


OFFERS = [
    dict(page="mirror_trade_check", name="Mirror-trade check", draw=mirror_trade,
         line="A supplier’s declared mineral volumes against customs and partner-country records",
         scope="One origin country, one mineral",
         case="work/tin_rival_weighing/tin_rival_weighing.md",
         sentence="On the Group's own metric, with the low-value lots removed, the rise is 25%, not 58%."),
    dict(page="war_risk_screen", name="War-risk screen", draw=war_risk,
         line="Reported strike damage against open satellite images, before commercial imagery is bought",
         scope="One strike, one site",
         case="work/war_risk_check/war_risk_check.md",
         sentence="Of the six, only R1, a set of storage tanks 201 m from mapped water, passes the war-risk screen"),
    dict(page="claim_check", name="Claim check", draw=claim_check,
         line="A published number against a record collected another way",
         scope="One claim, one place, one period",
         case="papers/punjab_haryana_state_line/punjab_haryana_state_line.md",
         sentence="In 2021, GK2A first detects 39% of Punjab's fires before 15:00, about when Suomi NPP ends its last "
                  "daytime pass. In 2026, it is 1%."),
    dict(page="ground_truth_infra", name="Ground truth infrastructure", draw=ground_truth,
         line="Field reports by SMS from underconnected communities",
         scope="One organization, one geography"),
]


def problems(offer):
    if not (ROOT / f"services/{offer['page']}.qmd").exists():
        yield f"no page services/{offer['page']}.qmd"
    if "case" in offer and offer["sentence"] not in (ROOT / offer["case"]).read_text():
        yield f"{offer['name']}: {offer['case']} no longer says \"{offer['sentence']}\". Correct the drawing, then the sentence"


def row(offer):
    return (f'<a class="offer" href="/services/{offer["page"]}.html"><div><b>{offer["name"]}</b><span>{offer["line"]}</span>'
            f'<small>{offer["scope"]}</small></div>{offer["draw"]()}</a>')


def main():
    errors = [e for offer in OFFERS for e in problems(offer)]
    if errors:
        sys.exit("build_services failed:\n  " + "\n  ".join(errors))
    block = "\n".join(["```{=html}", '<div id="offers">', *map(row, OFFERS), "</div>", "```", ""])
    old = PAGE.read_text()
    new, n = MARKED.subn(lambda m: m[1] + block + m[2], old)
    if n != 1:
        sys.exit(f"build_services failed: {PAGE.relative_to(ROOT)} needs one pair of services:start and services:end markers")
    if new != old:  # an unchanged file does not make a running preview render again
        PAGE.write_text(new)
    print(f"build_services: {len(OFFERS)} offers")


if __name__ == "__main__":
    main()
