# tightening.md – open gaps

**Waiting on you** (2026-11-30):

- [paper-dates-june-2025](tightening.md#paper-dates-june-2025): are the June 2025 dates correct?
- [camcar-road-input](tightening.md#camcar-road-input): measure the road input, or leave the claim?
- [site-figures-short](tightening.md#site-figures-short): rebuild five charts, then four maps, and leave three as they are?
- [old-paper-numbers](tightening.md#old-paper-numbers): correct five numbers in the Mexico and North Shan papers?

Internal doc, not a site page (excluded in `_quarto.yml`). Open gaps only; a closed entry moves to [[change_log.md]].

## If picking next

Written 2026-12-30, after the Cases reel. After a change to About, Cases or Data Visualizations, run `globe_steps.mjs` (command in its header); look at the pictures in one view with `tile.py`; ship with `ship_site.py` (both in `claude_skills/tools/`).

1. The yes-or-no item: [paper-dates-june-2025](tightening.md#paper-dates-june-2025).
2. [legacy-alt-text](tightening.md#legacy-alt-text): draft alt text for the older figures, approved in one table.

## Open

### paper-dates-june-2025

> **Decision needed:** are the June 2025 dates correct?

[mich_guer](papers/mich_guer.md#L4) is dated 2025-06-30 and [nshan](papers/nshan.md#L4) 2025-06-01, and the Cases page shows "June 2025" for both. The repository starts on 2026-06-01, so git cannot confirm the year. Recommendation: confirm, or give the months.

### camcar-road-input

> **Decision needed:** measure it, or leave the claim?

The paper says that the N10 [squeezes land at more than double the corridor-wide rate](papers/cam_car_border/cam_car_border.md#L55) (25.9% vs. 11%). The score script uses [closeness to the N10 as one of its three inputs](../cam_car_border/scripts/corridor_grazing_suitability.py#L77-L84). The part of the gap that comes from that input is not measured. Proposal: rerun on the local files without the road input. Recommendation: measure before the figure is quoted elsewhere; the Services proof line does not use it.

### site-figures-short

> **Decision needed:** rebuild five charts, then four maps, and leave three as they are?

The tin, Cameroon, SAR footprint, Honduras (Figures 2 and 4), and Afghanistan (Figure 1) charts are in house style since 2026-12-30. Still in the old style:

- **Storage-tank composite** (`war_risk_check_r1_tank_composite.png`): 508 px wide, so it opens small. Re-export it at 1800 px from its build script; state the Earth Engine image count first.
- **Radar image grids:** the font is Gill Sans, set in `composite.py`. `build_fig_b.py` and `build_fig_overview.py` need Earth Engine: state the image count first. The Alsen berm composite is also 1524 px wide, under the 1800 px minimum, so the Data Visualizations page does not show it.
- **Rocky-footprint charts:** some shades are near house values but not equal, and the cell-size chart uses gold. The Myanmar "Dump" color is gold too.
- **Cameroon orientation map:** made in QGIS, in the old font. Its N10 is gold; the charts draw the N10 in light red.
- **12 older figures with no build script.** Searched 2026-12-30: the event data for nine of them is on disk (ACLED: Mexico in `av_conflict_pipeline/sources/shared/Americas_conflict_2018_2025.csv`, North Shan in `script_builder/data/n_shan_conflict_2018_25.xlsx`). Recommendation:
  - Rebuild five charts: North Shan Figures 3, 4, and 5, and Mexico Figures 2 and 3. Mexico Figure 2 also needs the federal roads from OpenStreetMap (one download).
  - Then four maps: Honduras Figure 1 (QGIS project and layers in `archived_projects/hond_palm_oil/data`), Mexico Figure 1 (roads and avocado data to download), North Shan Figure 1 (opium zones not found), and North Shan Figure 2 (animation).
  - Leave three: Afghanistan Figure 2 (UNODC's own map), and North Shan Figures 6 and 7 (imagery and poppy classes not found).

### old-paper-numbers

> **Decision needed:** correct these, each with a dated note at the end of its page?

Found 2026-12-30, from the ACLED files named in [site-figures-short](tightening.md#site-figures-short), which reproduce the published charts.

- **[mich_guer](papers/mich_guer.md), Figure 2 caption and text:** "over 90%" of attacks by unidentified groups within 1 km of a federal road. The chart's own bars give about 78%.
- **[mich_guer](papers/mich_guer.md), Figure 3 caption and text:** "over 97%" of civilian-directed violence. The file gives 95% (5,023 of 5,261 violence-against-civilians events); 98% counts only the arrows drawn.
- **[nshan](papers/nshan.md), Figure 4:** the "lethal" tactics are labeled air and drone strikes, shelling, IEDs, and grenades, but the bars match air and drone strikes almost alone (about 293 in 2024; all four give 562, as in Figure 5).
- **[nshan](papers/nshan.md), summary:** events "nearly four times as lethal" after 2022. The file gives 2.5 times (0.39 deaths an event in 2018–2021, 0.99 in 2022–2025).
- **[nshan](papers/nshan.md), Section IV:** a pre-2022 baseline of "43%". The file gives 0.39 deaths an event.

### legacy-alt-text

12 figures on honduras, afg, mich_guer and nshan have no alt text, and no Data Visualizations image from before 2026-12-14 has any, except the coltan and forest loss charts. Proposal: draft alt text from each image and caption (as `fig-alt`), and approve all of it in one table. `inventory.py` of `update website` lists the writeup figures.
