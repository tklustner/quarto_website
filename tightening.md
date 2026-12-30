# tightening.md – open gaps

**Waiting on you** (2026-11-30):

- [sudan-gap-scope](tightening.md#sudan-gap-scope): narrow the two coverage sentences to Khartoum and Wad Madani? (checked 2026-12-30: yes)
- [paper-dates-june-2025](tightening.md#paper-dates-june-2025): are the June 2025 dates correct?
- [camcar-road-input](tightening.md#camcar-road-input): measure the road input, or leave the claim?
- [site-figures-short](tightening.md#site-figures-short): leave the older figures that have no build script as they are?

Internal doc, not a site page (excluded in `_quarto.yml`). Open gaps only; a closed entry moves to [[change_log.md]].

## If picking next

Written 2026-12-30, after the Services and About pages. All 24 site pages pass `page_check.mjs`; ship with `ship_site.py` (both in `claude_skills/tools/`).

1. [sudan-gap-scope](tightening.md#sudan-gap-scope): a live claim that is too wide. The check is done and the new sentences are drafted; the owner picks (5 minutes).
2. The yes-or-no item: [paper-dates-june-2025](tightening.md#paper-dates-june-2025).
3. [legacy-alt-text](tightening.md#legacy-alt-text): draft alt text for the older figures, approved in one table.
4. [site-figures-short](tightening.md#site-figures-short): rebuild the two Honduras charts first (60 minutes, no Earth Engine).

## Open

### sudan-gap-scope

> **Decision needed:** narrow the two coverage sentences as below?

The [gap sentence](work/sar_blindness/sar_blindness.md#L157) says that "much of Sudan" was blacked out from December 2021 to April 2025, and the end of the [next paragraph](work/sar_blindness/sar_blindness.md#L159) says that the imagery captures "exactly zero instances of this violence". Checked on 2026-12-30 in the Copernicus catalogue (Sentinel-1 ground-range images, by day, one point per city):

| City | Images, 24 Dec 2021 to 31 Mar 2025 | Of these, in the war |
|---|---|---|
| Khartoum | 1 (26 Aug 2022) | 0 |
| Wad Madani | 1 (26 Aug 2022) | 0 |
| El Fasher | 1 (5 Oct 2024) | 1 |
| Nyala | 90 | 60 |

So the gap holds for Khartoum and Wad Madani, and both sentences are too wide: Nyala was imaged throughout, and El Fasher once in the war. Proposal, sentence 1: "Sentinel-1 coverage over central Sudan, including the capital Khartoum, was blacked out between December 2021 and April 2025, from the failure of the ESA's Sentinel-1B satellite to the start of Sentinel-1C (outside a single pass in August 2022)." Sentence 2: "Over Khartoum and Wad Madani, open-access Sentinel-1 has no image of the war's first 23 months." Recommendation: yes.

### paper-dates-june-2025

> **Decision needed:** are the June 2025 dates correct?

[mich_guer](papers/mich_guer.md#L4) is dated 2025-06-30 and [nshan](papers/nshan.md#L4) 2025-06-01, and the Cases list shows "June 2025" for both. The repository starts on 2026-06-01, so git cannot confirm the year. Recommendation: confirm, or give the months.

### camcar-road-input

> **Decision needed:** measure it, or leave the claim?

The paper says that the N10 [squeezes land at more than double the corridor-wide rate](papers/cam_car_border/cam_car_border.md#L55) (25.9% vs. 11%). The score script uses [closeness to the N10 as one of its three inputs](../cam_car_border/scripts/corridor_grazing_suitability.py#L77-L84). The part of the gap that comes from that input is not measured. Proposal: rerun on the local files without the road input. Recommendation: measure before the figure is quoted elsewhere; the Services proof line does not use it.

### site-figures-short

> **Decision needed:** leave the older figures that have no build script as they are?

The tin, Cameroon, and SAR footprint charts are in house style since 2026-12-30. Still in the old style:

- **Two Honduras charts:** the data is in `archived_projects/hond_palm_oil`, so they can be rebuilt with no Earth Engine call.
- **Storage-tank composite** (`war_risk_check_r1_tank_composite.png`): 508 px wide, so it opens small. Re-export it at 1800 px from its build script; state the Earth Engine image count first.
- **Radar image grids:** the font is Gill Sans, set in `composite.py`. `build_fig_b.py` and `build_fig_overview.py` need Earth Engine: state the image count first. The Alsen berm composite is also 1524 px wide, under the 1800 px minimum, so the Data Visualizations page does not show it.
- **Rocky-footprint charts:** some shades are near house values but not equal, and the cell-size chart uses gold. The Myanmar "Dump" color is gold too.
- **Cameroon orientation map:** made in QGIS, in the old font. Its N10 is gold; the charts draw the N10 in light red.
- **12 older figures with no build script found.** Recommendation: leave them, unless the owner still has the data or the QGIS projects.

### stale-stylesheet

Logged here 2026-12-30, after the owner saw the new About list with no styles. GitHub Pages lets a browser keep `styles.css` for 10 minutes, and the page and its stylesheet are kept apart, so just after a push a returning visitor can get the new page with the old styles. The scripts in `charts/assets/globe/` have the same gap. `page_check.mjs` does not see it, because it opens a fresh browser. Proposal: a post-render script that adds the file's hash to each link (`styles.css?v=6b34f0c4`), so that a changed file has a new address.

### legacy-alt-text

15 figures on honduras, afg, mich_guer and nshan have no alt text, and no Data Visualizations image from before 2026-12-14 has any, except the coltan and forest loss charts. Proposal: draft alt text from each image and caption (as `fig-alt`), and approve all of it in one table. `inventory.py` of `update website` lists the writeup figures.
