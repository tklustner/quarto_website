# tightening.md – open gaps

**Waiting on you** (2026-11-30):

- [sudan-toll-source](tightening.md#sudan-toll-source): correct the attribution of the Sudan toll sentence?
- [sudan-gap-scope](tightening.md#sudan-gap-scope): check more points for the coverage gap, or narrow the sentence?
- [paper-dates-june-2025](tightening.md#paper-dates-june-2025): are the June 2025 dates correct?
- [r1-composite-width](tightening.md#r1-composite-width): swap the first two satellite images now?
- [camcar-road-input](tightening.md#camcar-road-input): measure the road input, or leave the claim?

Internal doc, not a site page (excluded in `_quarto.yml`). Open gaps only; a closed entry moves to [[change_log.md]].

## If picking next

Written 2026-11-30.

1. [sudan-toll-source](tightening.md#sudan-toll-source): a live attribution error. Open both source pages, then change one sentence (20 minutes).
2. [sudan-gap-scope](tightening.md#sudan-gap-scope), same paragraph.
3. The yes-or-no items: [paper-dates-june-2025](tightening.md#paper-dates-june-2025), [r1-composite-width](tightening.md#r1-composite-width).
4. At the next publication: [update-website-first-run](tightening.md#update-website-first-run).

## Open

### sudan-toll-source

> **Decision needed:** correct the attribution of the toll sentence?

The [toll sentence](work/sar_blindness/sar_blindness.md#L157) says "ACLED recorded at least 28,700 people killed and 12 million forcibly displaced". ACLED records conflict events and fatalities, not displacement. ACLED passed 28,700 fatalities by the end of November 2024 ([ACLED](https://acleddata.com/africa/horn-of-africa/sudan/)), so the count is a minimum for the longer gap. One search found no source for "12 million"; a UN OCHA analysis of December 2024 gives more than 14 million displaced ([ReliefWeb](https://reliefweb.int/report/sudan/sudan-crisis-situational-analysis-23-december-2024)). Both come from search summaries on 2026-11-30; the pages were not opened. Proposal: give the fatality count to ACLED and the displacement count to its publisher, each with its date and a citation. Recommendation: yes, after "verify source" on both pages.

### sudan-gap-scope

> **Decision needed:** check more points, or narrow the sentence?

The [gap sentence](work/sar_blindness/sar_blindness.md#L155) covers "much of Sudan" from December 2021, but the Copernicus catalogue was read at one point only (15.50° N, 32.56° E, 2021–2025). The next paragraph says that the imagery captures "exactly zero instances" of the violence, and the page now names one pass (26 August 2022). Proposal: read 3 more points in the catalogue (no Earth Engine quota, one request at a time); if a point shows more passes, narrow both sentences. Recommendation: check.

### paper-dates-june-2025

> **Decision needed:** are the June 2025 dates correct?

[mich_guer](papers/mich_guer.md#L4) is dated 2025-06-30 and [nshan](papers/nshan.md#L4) 2025-06-01, and the Cases list shows "June 2025" for both. The repository starts on 2026-06-01, so git cannot confirm the year. Recommendation: confirm, or give the months.

### r1-composite-width

> **Decision needed:** swap the first two satellite images now?

The Data Visualizations page opens on the [storage-tank composite](charts/assets/war_risk_check_r1_tank_composite.png), 508 px wide and stretched to the 900 px column, so it looks soft. The 1207 px radar scan below it has the same source date, so the order rule permits a swap. Proposal: swap now; re-export the composite at 1800 px later from its build script, with the Earth Engine cost stated first. Recommendation: both.

### camcar-road-input

> **Decision needed:** measure it, or leave the claim?

The paper says that the N10 [squeezes land at more than double the corridor-wide rate](papers/cam_car_border/cam_car_border.md#L53) (25.9% vs. 11%). The score script uses [closeness to the N10 as one of its three inputs](../cam_car_border/scripts/corridor_grazing_suitability.py#L77-L84). The part of the gap that comes from that input is not measured. Proposal: rerun on the local files without the road input. Recommendation: measure before the figure is quoted elsewhere; the Services proof line does not use it.

### site-figures-short

The Alsen berm composite is 1524 px wide, under the 1800 px minimum, so the Data Visualizations page does not show it. The two tin figures and the footprint chart are older than the current typeface and the lighter gray text. Proposal: "rebuild fig" for each.

### legacy-alt-text

15 figures on honduras, afg, mich_guer and nshan have no alt text, and no Data Visualizations image has any. Proposal: draft alt text from each image and caption (as `fig-alt`), and approve all of it in one table. `inventory.py` of `update website` lists the writeup figures.

### update-website-first-run

`update website` has not run end to end. Its inventory script was tested on a scratch clone with planted faults. Proposal: run it at the next publication, and add each surface that it misses to the skill.
