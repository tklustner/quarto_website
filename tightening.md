# tightening.md – open gaps

**Waiting on you** (2026-11-30):

- [paper-dates-june-2025](tightening.md#paper-dates-june-2025): are the June 2025 dates correct?
- [camcar-road-input](tightening.md#camcar-road-input): measure the road input, or leave the claim?
- [site-figures-short](tightening.md#site-figures-short): leave the older figures that have no build script as they are?

Internal doc, not a site page (excluded in `_quarto.yml`). Open gaps only; a closed entry moves to [[change_log.md]].

## If picking next

Written 2026-12-30, after the Cases reel. After a change to About, Cases or Data Visualizations, run `globe_steps.mjs` (command in its header); look at the pictures in one view with `tile.py`; ship with `ship_site.py` (both in `claude_skills/tools/`).

1. The yes-or-no item: [paper-dates-june-2025](tightening.md#paper-dates-june-2025).
2. [legacy-alt-text](tightening.md#legacy-alt-text): draft alt text for the older figures, approved in one table.
3. [site-figures-short](tightening.md#site-figures-short): rebuild the two Honduras charts first (60 minutes, no Earth Engine).

## Open

### paper-dates-june-2025

> **Decision needed:** are the June 2025 dates correct?

[mich_guer](papers/mich_guer.md#L4) is dated 2025-06-30 and [nshan](papers/nshan.md#L4) 2025-06-01, and the Cases page shows "June 2025" for both. The repository starts on 2026-06-01, so git cannot confirm the year. Recommendation: confirm, or give the months.

### camcar-road-input

> **Decision needed:** measure it, or leave the claim?

The paper says that the N10 [squeezes land at more than double the corridor-wide rate](papers/cam_car_border/cam_car_border.md#L55) (25.9% vs. 11%). The score script uses [closeness to the N10 as one of its three inputs](../cam_car_border/scripts/corridor_grazing_suitability.py#L77-L84). The part of the gap that comes from that input is not measured. Proposal: rerun on the local files without the road input. Recommendation: measure before the figure is quoted elsewhere; the Services proof line does not use it.

### site-figures-short

> **Decision needed:** leave the older figures that have no build script as they are?

The tin, Cameroon, and SAR footprint charts are in house style since 2026-12-30. Still in the old style:

- **Two Honduras charts:** the data is in `archived_projects/hond_palm_oil`, so they can be rebuilt with no Earth Engine call.
- **Afghanistan precipitation chart** (its card on the Cases page): `archived_projects/afg_opium_ban/scripts/plot_precip_enforcement.py` draws it from a local file. The site's image differs from the project's copy, so compare them first. Desk card s31 holds this and the Honduras charts.
- **Storage-tank composite** (`war_risk_check_r1_tank_composite.png`): 508 px wide, so it opens small. Re-export it at 1800 px from its build script; state the Earth Engine image count first.
- **Radar image grids:** the font is Gill Sans, set in `composite.py`. `build_fig_b.py` and `build_fig_overview.py` need Earth Engine: state the image count first. The Alsen berm composite is also 1524 px wide, under the 1800 px minimum, so the Data Visualizations page does not show it.
- **Rocky-footprint charts:** some shades are near house values but not equal, and the cell-size chart uses gold. The Myanmar "Dump" color is gold too.
- **Cameroon orientation map:** made in QGIS, in the old font. Its N10 is gold; the charts draw the N10 in light red.
- **12 older figures with no build script found.** Recommendation: leave them, unless the owner still has the data or the QGIS projects.

### legacy-alt-text

15 figures on honduras, afg, mich_guer and nshan have no alt text, and no Data Visualizations image from before 2026-12-14 has any, except the coltan and forest loss charts. Proposal: draft alt text from each image and caption (as `fig-alt`), and approve all of it in one table. `inventory.py` of `update website` lists the writeup figures.
