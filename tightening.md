# tightening.md – open gaps

**Waiting on you** (2026-11-30):

- [sudan-toll-source](tightening.md#sudan-toll-source): correct the attribution of the Sudan toll sentence?
- [sudan-gap-scope](tightening.md#sudan-gap-scope): check more points for the coverage gap, or narrow the sentence?
- [paper-dates-june-2025](tightening.md#paper-dates-june-2025): are the June 2025 dates correct?
- [camcar-road-input](tightening.md#camcar-road-input): measure the road input, or leave the claim?
- [site-figures-short](tightening.md#site-figures-short): leave the older figures that have no build script as they are?

Internal doc, not a site page (excluded in `_quarto.yml`). Open gaps only; a closed entry moves to [[change_log.md]].

## If picking next

Written 2026-12-30, after the chart restyle. Items 1 to 4 are older than it.

1. [sudan-toll-source](tightening.md#sudan-toll-source): a live attribution error. Open both source pages, then change one sentence (20 minutes).
2. [sudan-gap-scope](tightening.md#sudan-gap-scope), same paragraph.
3. The yes-or-no item: [paper-dates-june-2025](tightening.md#paper-dates-june-2025).
4. [legacy-alt-text](tightening.md#legacy-alt-text): draft alt text for the older figures, approved in one table.
5. [site-figures-short](tightening.md#site-figures-short): rebuild the two Honduras charts first (60 minutes, no Earth Engine).

## Open

### sudan-toll-source

> **Decision needed:** correct the attribution of the toll sentence?

The [toll sentence](work/sar_blindness/sar_blindness.md#L159) says "ACLED recorded at least 28,700 people killed and 12 million forcibly displaced". ACLED records conflict events and fatalities, not displacement. ACLED passed 28,700 fatalities by the end of November 2024 ([ACLED](https://acleddata.com/africa/horn-of-africa/sudan/)), so the count is a minimum for the longer gap. One search found no source for "12 million"; a UN OCHA analysis of December 2024 gives more than 14 million displaced ([ReliefWeb](https://reliefweb.int/report/sudan/sudan-crisis-situational-analysis-23-december-2024)). Both come from search summaries on 2026-11-30; the pages were not opened. Proposal: give the fatality count to ACLED and the displacement count to its publisher, each with its date and a citation. Recommendation: yes, after "verify source" on both pages.

### sudan-gap-scope

> **Decision needed:** check more points, or narrow the sentence?

The [gap sentence](work/sar_blindness/sar_blindness.md#L157) covers "much of Sudan" from December 2021, but the Copernicus catalogue was read at one point only (15.50° N, 32.56° E, 2021–2025). The next paragraph says that the imagery captures "exactly zero instances" of the violence, and the page now names one pass (26 August 2022). Proposal: read 3 more points in the catalogue (no Earth Engine quota, one request at a time); if a point shows more passes, narrow both sentences. Recommendation: check.

### paper-dates-june-2025

> **Decision needed:** are the June 2025 dates correct?

[mich_guer](papers/mich_guer.md#L4) is dated 2025-06-30 and [nshan](papers/nshan.md#L4) 2025-06-01, and the Cases list shows "June 2025" for both. The repository starts on 2026-06-01, so git cannot confirm the year. Recommendation: confirm, or give the months.

### camcar-road-input

> **Decision needed:** measure it, or leave the claim?

The paper says that the N10 [squeezes land at more than double the corridor-wide rate](papers/cam_car_border/cam_car_border.md#L55) (25.9% vs. 11%). The score script uses [closeness to the N10 as one of its three inputs](../cam_car_border/scripts/corridor_grazing_suitability.py#L77-L84). The part of the gap that comes from that input is not measured. Proposal: rerun on the local files without the road input. Recommendation: measure before the figure is quoted elsewhere; the Services proof line does not use it.

### phone-sideways-scroll

Written 2026-12-30, found by `claude_skills/tools/page_check.mjs` on its first run over the built site. On a phone (390 px wide), 11 writeup addresses are wider than the screen, so the whole page slides sideways: afg, cam_car_border, honduras, mich_guer, nshan, punjab_haryana_state_line, tin_rival_weighing (both addresses), sar_blindness, small_rocky_footprints, and war_risk_check. The causes are long web addresses in the reference lists that do not wrap (six pages) and tables wider than the screen (the rest). The Punjab page does it on a computer too. Proposal: in `styles.css`, let the links in the reference list wrap, and let a wide table scroll inside its own box; then run `page_check.mjs` on all pages. Smaller: the embedded map on the Honduras page is 7 px too wide on a computer, and on a phone the map cuts off its own two labels and its source line.

### site-figures-short

> **Decision needed:** leave the older figures that have no build script as they are?

The tin, Cameroon, and SAR footprint charts are in house style since 2026-12-30. Still in the old style:

- **Two Honduras charts:** the data is in `archived_projects/hond_palm_oil`, so they can be rebuilt with no Earth Engine call.
- **Storage-tank composite** (`war_risk_check_r1_tank_composite.png`): 508 px wide, so it opens small. Re-export it at 1800 px from its build script; state the Earth Engine image count first.
- **Radar image grids:** the font is Gill Sans, set in `composite.py`. `build_fig_b.py` and `build_fig_overview.py` need Earth Engine: state the image count first. The Alsen berm composite is also 1524 px wide, under the 1800 px minimum, so the Data Visualizations page does not show it.
- **Rocky-footprint charts:** some shades are near house values but not equal, and the cell-size chart uses gold. The Myanmar "Dump" color is gold too.
- **Cameroon orientation map:** made in QGIS, in the old font. Its N10 is gold; the charts draw the N10 in light red.
- **12 older figures with no build script found.** Recommendation: leave them, unless the owner still has the data or the QGIS projects.

### legacy-alt-text

15 figures on honduras, afg, mich_guer and nshan have no alt text, and no Data Visualizations image from before 2026-12-14 has any, except the coltan and forest loss charts. Proposal: draft alt text from each image and caption (as `fig-alt`), and approve all of it in one table. `inventory.py` of `update website` lists the writeup figures.
