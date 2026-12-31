---
title: "Sentinel-1 change detection limits for small structures"
author: Tim Klustner
date: 2026-11-30
countries: [Colombia]
category: Monitoring
bibliography: references.bib
csl: https://www.zotero.org/styles/nature
---

## Summary

From 25 September 2026, Sentinel-1 synthetic aperture radar (SAR) on track 142 observes a 1.2 m corner reflector of aluminum tape over drywall on a hill above Taganga, Colombia (@fig-site). While in place, the reflector returns to the two tracks it faces between 10 and 40 times as much backscatter as the ground around it. When the reflector is removed, the next three passes of these tracks give just 1.1 to 2.4 times as much.

While SAR damage maps can help target humanitarian aid, reconstruction and field surveys, reliable change detection of structures smaller than a 10 m Sentinel-1 pixel remains elusive.[@dietrich2024; @ballinger2024] Dietrich et al. keep only severe labels "to maximize the chances that these damages produce discernible changes in the SAR imagery", and report labels missed on their Chernihiv map, "likely because the affected building volume was too small to be visible at Sentinel-1 resolution".[@dietrich2024] Ballinger likewise names Sentinel-1 pixel resolution as a constraint for detecting damage to small structures.[@ballinger2024]

We measure how much a small structure must shift its pixel before Sentinel-1 detects it. At 50 random points within 4 km of the reflector, we inject changes of known size and test if they are detected by Sentinel-1. A pixel's limit, the change size detected half the time, is 1.7 dB. In general, a loss is detected this often only where a structure's contrast with its surroundings is at least its pixel's limit.

Readers can drive four kinds of outcomes using these results:

- **Planning field work.** Before any damage, use free Sentinel-1 radar to find places where contrast is under the pixel's limit. Most losses there would go undetected, so send field teams or costly imagery there first. These places hold 63% of injected losses and 86% of missed losses.
- **Reporting results.** In these places, report "no change detected" as unknown, not as intact. Only 14% of injected losses are detected there.
- **Building maps.** Average two radar tracks instead of requiring both to agree. At equal false alarms, averaging detects 38% of one-track 2 dB changes, not 15%.
- **Testing maps.** Score these places separately, since our test misses most losses there. Where contrast is more than 1 dB over the limit, 88% of losses are detected.

![The site (circled) just east of Taganga on Colombia's Caribbean coast, 19 September 2026 (Sentinel-2 true color, 10 m).](figures/site-optical.png){#fig-site fig-alt="Circular satellite crop of Taganga bay, Colombia, with the town on its east shore and the circled site on the hill to the east. A scale bar marks 1 km and a globe inset marks northern Colombia."}

## The hill: noise, and changes that clear it

A SAR sensor sends microwave pulses at the ground and records the echo, called backscatter. The resulting image is composed of 10 m pixels. Each pixel blends the backscatter from about 20 × 22 m of ground (the radar resolution), so neighboring pixels share backscatter. We give a pixel's value in decibels (dB). +3 dB is about twice the backscatter power, +10 dB ten times. SAR change detection compares these values between passes (satellite flyovers) over the same site. Sentinel-1 passes over the hill on three tracks (orbit paths), numbered 142, 77 and 69 ([Appendix A1](#a1)). Sentinel-1 records two versions of the backscatter, called VV (sent and received vertically) and VH (sent vertically, received horizontally). Unless noted, we use VV.

### Rain

On 2 February 2026, heavy rain falls on Santa Marta, about 3.2 km from Taganga. Radio Nacional quotes official reports of 130.7 mm for the city in the 24 h from 07:00 that morning.[@radionacional2026] In Open-Meteo's archive, the ECMWF IFS model estimates 240.8 mm in a land grid cell about 4.2 km from the site. The ERA5 reanalysis estimates 23.8 mm in the grid cell that holds the site (@fig-rain; [Appendix A2](#a2)). With no gauge on the hill then, we take the largest value to test the strongest case for rain.

![Daily rain around the site, January 2024 to November 2026, from two sources through Open-Meteo: the ECMWF IFS model (dark blue, one grid cell 4.2 km from the site) and the ERA5 reanalysis (light blue, the grid cell that holds the site). The axis stops at 60 mm. IFS passes it only on 2 February 2026 (241 mm). ERA5 passes it on 3 days, the largest 145 mm on 27 November 2024. Officials report 130.7 mm of city rain from 07:00 on 2 February to 07:00 on 3 February.[@radionacional2026] The gray bands mark 25 September to 23 November in 2024 and 2025; the gold band is the same days in 2026, the study window. Both series end on 22 November.](figures/rain-daily.png){#fig-rain fig-alt="Line chart of daily rain in mm over 2024 to 2026 from two sources. ERA5, in light blue, has more tall spikes than the IFS model, in dark blue, and 3 of its days run off the top of the axis at 60 mm. One IFS day, in February 2026, also runs off the top. Two gray bands mark the same days in 2024 and 2025, and a gold band at the right edge marks the study window."}

On the first pass after the storm, the ground 20–50 m around the reflector (the ring) shifts by +1.73 dB on track 77 and +0.64 dB on track 69 from the pass before (@fig-dem; @fig-ring-shift). Dry pairs, with under 1 mm of modeled rain in the 72 h before each pass, shift as much in 2 of 22 on 77 and 9 of 27 on 69.

At 71 random points within 4.1 km of the reflector, the effect of rain is small on average. On tracks 142 and 77, a pair is wet when 20 mm or more of modeled rain falls in the 72 h before the later pass. A point's VV shifts by 0.15–0.26 dB more, on average, in wet pairs than in dry pairs.

The hill's soil does in fact retain some moisture. Three samples following 3 mm of gauged rain give an average volumetric water content (water's share of soil volume) of 0.134 m³/m³, versus 0.011 m³/m³ two days before.

![Shifts (each pass minus its track's median) in the ring (the ground 20–50 m around the reflector), 402 passes, January 2024 to 19 November 2026: VV, VH and the cross-pol ratio (VH minus VV). The bands and median line summarize the passes in a 75-day window. Dots are passes outside the light band. Track 77 (darkest) is nearest head-on. Gold marks the study window (25 September to 23 November 2026), gray the same days in earlier years. The blue triangle marks the 2 February 2026 storm.](figures/ring-shift.png){#fig-ring-shift fig-alt="Three stacked panels over 2024 to 2026, for VV, VH and the cross-pol ratio. In each, a gray band with a darker middle and a thin median line stays within about minus 2 and plus 2 dB, and maroon dots in three shades lie outside it. The largest dot in each panel is labeled with its value. A small blue triangle at the top of each panel marks the 2 February 2026 storm."}

### Ground area

Beyond 30 m, more ground dilutes a change at one structure (@fig-cell-size; [Appendix A3](#a3)). We compare the brightest pixel (the brightest touching an 8 m reflector circle) with squares from 30 m to 4 ha, averaged in power. Each shift is set against a pass-to-pass band. This band shows typical variation and covers 95% of shifts between consecutive passes before the reflector's placement. Removing the reflector shifts the brightest pixel by −10.6 dB, far outside its 3.9 dB band.

![The site on an elevation hillshade (SRTM, 20 m contours), at true scale except the reflector symbol. Around the reflector are the radar resolution (the ground one pixel blends), a 30 m elevation pixel and the ring (the ground 20–50 m around the reflector). Triangles on the ring mark the bearing to the satellite. Local incidence (the angle between the radar beam and the line normal to the ground; 0° is head-on) is 17° on track 77 (nearest head-on), 57° on 142 and 70° on 69.](/charts/assets/small_rocky_footprints_dem_site.png){#fig-dem fig-alt="Hillshade map of the hill with contour lines, 500 m wide. A green ring surrounds a gray square (the 30 m elevation pixel), a purple outline (the radar resolution) and, at the center, a gold reflector triangle with a small caret on its uphill side. Small triangles on the ring, one on the west side labeled 77 and one on the east side labeled 142 and 69, mark the bearings to the satellite. A double-headed arrow at the upper left runs between the words uphill and Taganga."}

Over 1 ha, the shift is only −0.4 dB, inside a 1.3 dB band. Zooming out gives a steadier picture, but a single small change tends to get lost in it.

The reflector is an exception, shifting its pixel by more than 10 dB. No dated change at a structure passes 2.5 dB. The reflector's shift remains outside the band up to 4 ha on track 142 and 1 ha on track 69. The February storm follows the opposite pattern. On track 77, its shift is outside the band only at 4 ha (+2.1 dB against 1.1 dB).

For the reflector, a 30 m square does about as well as the brightest pixel. The brightest pixel's band is still wide, about 4 dB. We therefore compare up to six months of passes on each side of a change.

![The reflector's removal (left, track 142) and the storm of 2 February 2026 (right, track 77) over five ground areas, Sentinel-1 VV. Each dot is the shift between two passes in one area: the brightest pixel, a square centered on the reflector (averaged in power) or the ring (the ground 20–50 m around it). Each gray box is the pass-to-pass band (95% of shifts between consecutive passes, January 2024 to 22 September 2026, before the reflector's placement).](figures/cell-size.png){#fig-cell-size fig-alt="Two panels of dots over five ground areas, each dot drawn on a gray box. On the left the size of the shift falls with area, from 10.6 dB at the brightest pixel to 0.2 dB at 4 ha, and only the first two dots are filled. On the right the shift increases with area, from 0.2 dB to 2.1 dB, while the boxes get shorter from 30 m on, and only the 4 ha dot is filled."}

## The limit: changes of known size

To measure a single pixel's detection limit, we inject (add by computer) changes of known size and try to detect them. We use 50 points drawn at random in two areas with houses, a forested slope near the reflector and a scrub hillside 3.6–3.8 km away. At each point we follow the brightest pixel touching an 8 m circle on it ([Appendix A1](#a1)).

On tracks 142 and 77, we inject a change into each point's VV series from a random date on, up or down, at 20 dates per series. The shift is the mean of up to six months after this date minus up to six months before, after removing each calendar month's mean and shared noise among 38 steady points (those whose backscatter varies least) on each pass.

A pixel's noise is how much the same before-and-after difference varies when we pick other dates. At buildings and oil tanks where nothing visibly changes, the difference varies 1.4 times as much as this measure predicts. We therefore multiply each pixel's noise by 1.4. We chose this number without using the 50 random points, so their false alarms (detections where nothing changed) are a fair test of it.

We also draw 18 structures at random in these areas and at the nearby port of Santa Marta, and date their changes on Google Earth. The 11 labeled buildings are those in the two areas with one dated change (8) or none visible (3). Their median noise, 0.58 dB, is close to the points' 0.62 dB.

Google's Open Buildings model estimates a footprint for 9 of the 11 buildings, ranging from 24 to 273 m².[@sirko2021] All 9 are smaller in area than the radar resolution (20 × 22 m), and 5 are smaller than one 10 m Sentinel-1 pixel.

The limit (the injected change detected half the time) across all points is 1.7 dB. In the noisiest third of pixels, it is 2.5 dB. At 3 dB, the detection rate is 89%. With no change, 2.8% of dates raise a false alarm (@fig-injection).

Detection follows the size of a change relative to the pixel's limit. At 0.5–1, 1–1.5 and 1.5–2 times this limit, 21%, 63% and 91% of changes are detected. Removing the shared noise among the steady points on each pass, including area-wide rain, changes the limit little, from 1.75 to 1.71 dB.

![Share of random dates on which a change of known size is detected, from 0 to 5 dB. A 0 dB change gives the false-alarm rate. The limit (the change detected half the time) is marked. The thin lines show the quietest and noisiest thirds of pixels. By area, a 2 dB change is detected on 76% of dates on the forested slope near the reflector and on 48% on the scrub hillside, with false alarms of 2.8% and 2.9%. The nearer pixels are quieter, with a median noise of 0.56 dB against 0.74 dB.](/charts/assets/small_rocky_footprints_injection_rate.png){#fig-injection fig-alt="Line chart of the share of dates detected against the injected change in dB. The line rises from 3% at 0 dB to 99% at 5 dB and crosses 50% near 1.7 dB. From 0.5 dB up, a line for the quietest third of pixels runs above it and a line for the noisiest third below it; at 2 dB they reach 87% and 32%."}

## Two checks: labeled changes and the reflector

Of 9 dated, testable changes at the 18 structures, one is detected. The other 8 shift their pixel by less than 1.7 dB. A new house is constructed. A roof breaks into pieces. Neither is detected. A building that visibly changes can leave no detectable shift in its pixel.

The single detection is a constructed addition to an existing house, +2.4 dB on track 77 in a quiet pixel. The broken roof shifts its pixel up by at most 1.6 dB and is not detected ([Appendix A4](#a4)). We also run the same before-and-after comparison 24 times at buildings and oil tanks where nothing visibly changes. The test detects a change twice, both at the port. We had used these comparisons to adjust the test, so they are not a fair measure of its false-alarm rate. The random points do give a fair measure, at 2.8%.

On the aimed tracks 142 and 69, the reflector's contrast with the ring (its brightest pixel minus the ring) is 10–16 dB while in place, and at most 4 dB before (@fig-reflector). On track 77, from behind the reflector, this contrast stays between 1.9 and 5.4 dB throughout. On the three passes of the aimed tracks after the removal, contrast with the ring is 0.6–3.8 dB. Of tracks 142 and 77, only 142 detects the removal. Here the stronger single track does better than requiring both. Neither check measures the limit, as no authentic change here has a known size near 1.7 dB.

![Contrast with the ring (the brightest pixel minus the ground 20–50 m around the reflector) on each pass, 15 August to 25 November 2026, Sentinel-1 VV. Tracks 142 and 69 are aimed at the reflector. Track 77 (dotted) is the control (not aimed). It is nearest head-on, so its contrast is not like for like with theirs. Gray lines mark logged changes at the reflector.](/charts/assets/small_rocky_footprints_reflector_contrast.png){#fig-reflector fig-alt="Line chart of contrast with the ring in dB from August to November 2026 for three radar tracks, with gray lines for five logged changes; the control track is dotted. The two aimed tracks jump from under 4 dB to between 10 and 16 dB in late September and stay there until mid November, then drop to between 0.6 and 3.8 dB; the control track stays between 1.9 and 5.4 dB."}

## Which building losses can be detected

A dB limit (the change detected half the time) alone does not determine whether a given building's loss can be detected. In this study, the deciding factor is how much brighter the building is than its surroundings, measured against its pixel's noise.

A 1.7 dB fall at a structure removes a third of its pixel's backscatter. A completely demolished building can remove from a pixel only what brightness it added while intact. We take a building's surroundings level as the median of the brightest pixel in each of eight more 8 m circles, 32 m away. A building's contrast with its surroundings is its pixel minus this level. If a demolition leaves the building ground similar to its surroundings, the pixel falls no lower than the surroundings level. We call a fall to this level a total loss.

This argument covers total loss only, since partial damage can also raise backscatter.[@dietrich2024; @ballinger2024] We observe no building demolition. We do observe one structure's removal: the reflector. On the first track 142 pass after removal, the pixel is 0.6 dB brighter than the ring but 1.9 dB darker than the median of its surroundings. Before the reflector's placement, nine passes in ten ranged from 2.0 dB darker than this median to 2.7 dB brighter. We cannot say why from one pass.

From random dates we inject a total loss into the three buildings with no visible change. Depending on the building, this loss is detected on 0–70% of dates. We also try a second, darker measure of the surroundings using the lower quartile of the same eight pixels, between the second and third darkest. With this adjustment, the range is 30–100% of dates. An injected 2 dB change in the three together is detected on 84%. Even a total loss can go undetected.

![Contrast with surroundings and limit for the labeled buildings, Sentinel-1 VV, one row per building. Dots give the standing building's contrast, with the surroundings taken as their median (dark) or by the second measure (light). The upright mark is the limit (the change in this pixel detected half the time). Where a dot is filled, a loss of backscatter can be detected half the time. Where it is open, losing all that the building adds is detected less than half the time. Each row takes the track where the light-dot contrast most exceeds, or comes closest to, the limit. Every row is on track 77 except the one marked track 69. A changed building's noise comes from passes on both sides of its change. On tracks 142 and 77 alone, 2 and 6 buildings reach their limit. Noise from standing passes only leaves these totals the same and changes some of the buildings.](figures/loss-contrast.png){#fig-loss fig-alt="Dot chart on a dB axis with eleven rows, one per building. Each row has a dark and a light dot joined by a line, and an upright mark. Two dark dots and seven light dots are filled, to the right of their mark. In the top row both dots are more than 4 dB, far right of the mark. In the bottom row the mark is near 7 dB, far right of both dots."}

For a 1.7 dB fall detected half the time, a building 10 dB brighter than its surroundings must lose 36% of its backscatter. At 3 dB brighter, 65%. With each building's own noise and the median surroundings, 2 of 11 buildings can reach their limit by losing backscatter on at least one of the three tracks. With the second measure, 7 can. On their best track, they need to lose 27–86% of their backscatter. For the other 4–9, losing everything they add is detected less than half the time on each track.

This study does not find one decibel value that holds for every building. Instead, whether a loss is detected depends on the pixel's noise and on how much brighter the building is than its surroundings. If the ground left after a loss matches the surroundings, the loss is detected half the time only where the building's contrast with them is at least its pixel's limit (@fig-loss). This rule can be tested on labeled damage maps because neither the contrast nor the limit needs a damage label. Missed detections should concentrate where contrast is under the limit.

[Our earlier test](/work/sar_blindness/sar_blindness.html) averages seven sites over 150 m circles, where the limit is footprint size. At one pixel, it is contrast against noise.

## 'No change detected'

Requiring two tracks to agree misses most changes that appear on only one. With 2 dB injected into one track, the stronger track detects it 49% of the time; this rate is 15% when requiring detection on both tracks, with the same rate of false alarms. Averaging the two tracks detects the 2 dB injection 38% of the time. When both tracks carry the 2 dB change, all three ways of combining the tracks detect it on 72–83% of dates. The average is highest. Taking the stronger track is a form of Ballinger's rule ([Appendix A5](#a5)).[@ballinger2024]

"No change detected" does not mean a building is intact. At the 50 random points, we take contrast (how much brighter than its surroundings) and limit (change detected half the time) from early passes and use the second measure. Under the limit, a later injected total loss is detected 14% of the time. More than 1 dB over it, the rate is 88%. Over all injected dates, the rate is 37% ([Appendix A6](#a6)). Pixels whose contrast is under their limit hold 63% of the injected dates and 86% of the missed losses. Before any damage, users can use free Sentinel-1 radar to find where a loss would likely go undetected, and send field teams or costly imagery there first.

*To have a claim like this one checked: [Claim check](/services/claim_check.html) or <tim@timklustner.com>.*

## References

::: {#refs}
:::

<!-- appendix: built by build_appendix.py; do not edit by hand -->

## Appendix

### A1. Data and methods {#a1}

| Set                                                           | Count | Make-up                                                                                                                                                                              |
| ------------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Points for injected changes                                   | 50    | 25 on a forested slope 94–413 m from the reflector; 25 on a scrub hillside 3.6–3.8 km away. At least 16 have no building within 30 m, and at least 2 include a building that changed |
| Points the soil moisture mask of Raml et al. drops[@raml2026] | 70    | of 71, including all 50 used for injected changes. Their correlation cut, run on our 10 m series                                                                                     |
| Points for the rain effect                                    | 71    | 37 on built-up ground, 34 on other cover (ESA WorldCover 2021)                                                                                                                       |
| Structures drawn at random and labeled                        | 18    | 12 in the two areas with houses, 6 at the port of Santa Marta                                                                                                                        |
| With a dated change                                           | 10    | 7 with no visible change; 1 that keeps changing                                                                                                                                      |
| Dated and testable                                            | 9     | enough passes on both sides of the date gap                                                                                                                                          |
| Labeled buildings (loss)                                      | 11    | 8 with a dated change, 3 with none visible                                                                                                                                           |

: A1a. Data sets. Soil is sampled only at the reflector plot, so how closely the ground at the points matches it is untested. {tbl-colwidths="[26,8,66]"}

| Quantity at the reflector plot         | Value                              |
| -------------------------------------- | ---------------------------------- |
| Elevation (SRTM)                       | 98 m                               |
| Slope, downhill compass bearing (SRTM) | 25°, 284°                          |
| Depth to rock                          | mean 2.7 cm, 1.6–3.5 cm (9 probes) |
| Stone share by mass, over a 3 mm sieve | 34–45%                             |
| Dry bulk density                       | 0.97–1.18 g/cm³                    |

: A1b. Site and soil. {tbl-colwidths="[50,50]"}

| Track | Orbit direction | Pass time (UTC) | Incidence | Local incidence at the plot |
| ----- | --------------- | --------------- | --------- | --------------------------- |
| 142   | descending      | about 10:48     | 32°       | 57°                         |
| 77    | ascending       | about 23:07     | 36°       | 17°                         |
| 69    | descending      | about 10:40     | 46°       | 70°                         |

: A1c. Radar tracks. Incidence is measured from the vertical on flat ground; local incidence from the line normal to the slope. {tbl-colwidths="[12,22,22,16,28]"}

| Part of the test  | Setting                                                                                                                                                                   |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Data              | Sentinel-1 IW GRD, VV, sigma-nought in dB, terrain-corrected with the SRTM 30 m elevation model; no radiometric terrain flattening                                        |
| Value of a point  | brightest pixel in a circle of radius 8 m, which can differ between passes. A power average of the same pixels gives a limit of 1.6 dB, against 1.7 dB                    |
| Shared noise      | subtract the noise that 38 steady points share on each pass, none within 30 m of the target. Limit with it removed and kept: 1.71 and 1.75 dB; false alarms 2.8% and 3.1% |
| Season            | subtract the series' mean for each calendar month                                                                                                                         |
| Shift             | mean of up to 182 days after the change minus up to 182 days before                                                                                                       |
| Noise             | standard deviation of the same difference elsewhere in the series (at least 10 positions), times 1.41                                                                     |
| Noise multiplier  | set on 48 comparisons without change                                                                                                                                      |
| Change tested for | 0.5–2 dB, up or down                                                                                                                                                      |
| Detection         | data at least twice as likely under a change as under none; with several tracks, each carries a change with probability 0.5                                               |
| Injected changes  | 0.5–5 dB at 20 random dates per series, tracks 142 and 77                                                                                                                 |

: A1d. Detection rule. {tbl-colwidths="[22,78]"}

**Data and code.** Sentinel-1 GRD images come from the Copernicus program through the [Google Earth Engine collection COPERNICUS/S1_GRD](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD). Rain comes from the [Open-Meteo](https://open-meteo.com/) archive and land cover from [ESA WorldCover 2021](https://esa-worldcover.org/). Building footprints come from [Google Open Buildings v3](https://sites.research.google/gr/open-buildings/). Building changes are judged by eye from Google Earth images. The code, labels and soil samples are not yet public.

### A2. Rain {#a2}

| Source                                    | Rain on 2 February 2026 (mm) | Place                                                   | Largest other day since 2024 |
| ----------------------------------------- | ---------------------------- | ------------------------------------------------------- | ---------------------------- |
| Official city reports[@radionacional2026] | 130.7                        | Santa Marta, 07:00 on 2 February to 07:00 on 3 February | –                            |
| ECMWF IFS                                 | 240.8                        | one grid cell 4.2 km from the site                      | 44.4 mm, 1 November 2024     |
| ERA5                                      | 23.8                         | the grid cell that holds the site                       | 144.9 mm, 27 November 2024   |

: A2a. Sources for the storm. ECMWF IFS and ERA5 come through Open-Meteo. {tbl-colwidths="[24,18,36,22]"}

| Track | Storm pair (2026) | Ring shift (dB) | Dry pairs shifting as much | Following pair (dB) |
| ----- | ----------------- | --------------- | -------------------------- | ------------------- |
| 77    | 28 Jan to 3 Feb   | +1.73           | 2 of 22                    | −2.07               |
| 69    | 28 Jan to 3 Feb   | +0.64           | 9 of 27                    | +0.58               |

: A2b. VV shift of the ground ring, 20–50 m around the reflector, across the storm. A dry pair has under 1 mm of modeled rain in the 72 h before each pass. Track 142 is left out, since its pass on 2 February comes before the modeled downpour. The following pair ends on the next pass, 9 February. {tbl-colwidths="[10,22,20,28,20]"}

| Track | Ground   | Points | Pairs: dry, wet | Wet minus dry (dB) | 95% interval (dB) |
| ----- | -------- | ------ | --------------- | ------------------ | ----------------- |
| 142   | built-up | 37     | 62, 31          | 0.26               | 0.15–0.41         |
| 142   | other    | 34     | 62, 31          | 0.15               | 0.05–0.27         |
| 77    | built-up | 37     | 79, 43          | 0.23               | 0.13–0.33         |
| 77    | other    | 34     | 79, 43          | 0.17               | 0.07–0.27         |

: A2c. How much more the VV value of a random point shifts between two passes after rain. The value is the mean size of the shift in wet pairs minus that in dry pairs. A wet pair has 20 mm or more of modeled rain in the 72 h before the later pass. The interval resamples pairs in blocks of five. {tbl-colwidths="[10,14,12,22,21,21]"}

| Date (2026) | Probe position | Uphill | Downhill | Site mean |
| ----------- | -------------- | ------ | -------- | --------- |
| 12 October  | 0.072          | 0.143  | 0.111    | 0.109     |
| 29 October  | 0.057          | 0.111  | 0.241    | 0.136     |
| 31 October  | 0.049          | 0.043  | 0.128    | 0.073     |
| 2 November  | 0.019          | 0.012  | 0.001    | 0.011     |
| 4 November  | 0.135          | 0.134  | 0.134    | 0.134     |
| 6 November  | 0.091          | 0.076  | 0.060    | 0.075     |
| 8 November  | 0.033          | 0.039  | 0.036    | 0.036     |
| 10 November | 0.024          | 0.010  | 0.016    | 0.017     |
| 12 November | 0.000          | 0.012  | 0.007    | 0.006     |
| 13 November | 0.002          | 0.011  | 0.007    | 0.007     |
| 16 November | 0.008          | 0.003  | 0.008    | 0.006     |

: A2d. Volumetric water content of the soil at three positions in the reflector plot (m³/m³), from gravimetric bags and the bulk density of each position.

### A3. Ground area {#a3}

| Ground area     | Removal, 142    | Placement, 142  | Placement, 69   | Storm, 77      | Storm, 69  |
| --------------- | --------------- | --------------- | --------------- | -------------- | ---------- |
| Brightest pixel | **−10.6 / 3.9** | **+12.9 / 3.9** | **+11.5 / 3.7** | +0.2 / 4.2     | +1.4 / 3.8 |
| 30 m            | **−6.2 / 2.6**  | **+9.1 / 2.6**  | **+10.0 / 2.9** | +1.3 / 4.2     | +0.8 / 2.9 |
| 1 ha            | −0.4 / 1.3      | **+2.2 / 1.3**  | **+1.9 / 1.4**  | +1.4 / 1.8     | +1.0 / 1.4 |
| 4 ha            | −0.2 / 0.8      | **+1.0 / 0.8**  | +0.6 / 0.9      | **+2.1 / 1.1** | +0.8 / 0.9 |
| Ring, 20–50 m   | +0.4 / 1.4      | +0.1 / 1.4      | +0.4 / 1.4      | +1.6 / 2.0     | +0.4 / 1.4 |

: A3. Shift and pass-to-pass band (dB) by ground area, VV, for each event and track. Each entry gives the shift, then the band. The band is the size that 95% of shifts between consecutive passes stayed under before the reflector's placement, the event's own pair left out. A bold entry is outside its band. The ring here is averaged in power, and in table A2b in dB, so the two give different storm shifts. {tbl-colwidths="[20,16,16,16,16,16]"}

### A4. Labeled structures {#a4}

| Structure | Change on Google Earth                  | Date gap (days) | Track 142   | Track 77    | Track 69    | Detected     |
| --------- | --------------------------------------- | --------------- | ----------- | ----------- | ----------- | ------------ |
| Slope 2   | new house                               | 380             | +0.8 (0.39) | +0.9 (0.51) | −0.2 (0.62) | no           |
| Slope 4   | house grows from one roof panel to four | 455             | –           | +0.5 (0.63) | –           | no           |
| Slope 7   | addition to a house                     | 455             | –           | +2.4 (0.55) | –           | yes          |
| Slope 10  | no visible change                       | –               | –           | –           | –           | –            |
| Slope 11  | foundation and woodwork appear          | 462             | +0.1 (0.70) | +0.7 (0.58) | +0.4 (0.47) | no           |
| Slope 19  | brick foundation becomes a roofed house | 462             | +1.2 (1.26) | −0.2 (0.61) | +0.1 (0.99) | no           |
| Scrub 1   | roof replaced or re-centered            | 668             | −0.8 (0.34) | −0.4 (0.51) | –           | no           |
| Scrub 4   | corrugated roof built                   | 455             | –           | +0.5 (1.82) | –           | no           |
| Scrub 5   | no visible change                       | –               | –           | –           | –           | –            |
| Scrub 6   | roof panel breaks into pieces (damage)  | 11              | +1.6 (0.99) | +0.9 (0.88) | –           | no           |
| Scrub 8   | no visible change                       | –               | –           | –           | –           | –            |
| Scrub 9   | roof keeps changing, no single date     | –               | –           | –           | –           | –            |
| Port 1    | oil tank appears                        | 309             | –           | –           | –           | not testable |
| Port 2    | no visible change (oil tank)            | –               | –           | –           | –           | –            |
| Port 3    | no visible change (oil tank)            | –               | –           | –           | –           | –            |
| Port 4    | canopies added over a loading rack      | 178             | –           | −0.1 (0.86) | –           | no           |
| Port 5    | no visible change (oil tank)            | –               | –           | –           | –           | –            |
| Port 6    | no visible change (oil tank)            | –               | –           | –           | –           | –            |

: A4a. The labeled structures and their observed changes, VV. Track columns give the shift in dB, with the pixel's noise in brackets, where this track can test the change. Slope: the forested slope. Scrub: the scrub hillside. Detection combines the tracks. The 18 structures were drawn at random. A change is dated only to the gap between two Google Earth images, so up to six months on each side of this gap are compared. Scrub 6, damaged between 5 and 16 December 2018, is in the noisiest third on both tracks. Its VV rises, so it cannot test how far a fall can go. {tbl-colwidths="[11,34,11,12,12,12,10]"}

| Area   | Kind of comparison    | Structures | Comparisons | Median shift (dB) | Largest shift (dB) | Detections | Most times as likely under a change |
| ------ | --------------------- | ---------- | ----------- | ----------------- | ------------------ | ---------- | ----------------------------------- |
| Houses | across a dated change | 8          | 13          | 0.84              | 2.43               | 1          | 25.3                                |
| Houses | no visible change     | 3          | 15          | 0.39              | 0.99               | 0          | 1.1                                 |
| Port   | across a dated change | 1          | 1           | 0.12              | 0.12               | 0          | 0.6                                 |
| Port   | no visible change     | 3          | 9           | 0.94              | 2.24               | 2          | 4.1                                 |

: A4b. Comparisons across a dated change beside comparisons at structures with no visible change, tracks 142 and 77, each track and comparison counted alone. Shift sizes are without sign. The noise multiplier was set on comparisons without change, so their detections cannot test false alarms. {tbl-colwidths="[11,18,12,11,12,12,11,13]"}

| Building | Track | Noise (dB) | Limit (dB) | Contrast, median (dB) | Contrast, lower quartile (dB) | Backscatter to lose, median | Backscatter to lose, lower quartile |
| -------- | ----- | ---------- | ---------- | --------------------- | ----------------------------- | --------------------------- | ----------------------------------- |
| Slope 2  | 77    | 0.51       | 1.26       | 0.9                   | 2.2                           | –                           | 62%                                 |
| Slope 4  | 77    | 0.63       | 1.55       | −0.4                  | 1.5                           | –                           | –                                   |
| Slope 7  | 77    | 0.55       | 1.35       | 2.1                   | 2.7                           | 70%                         | 57%                                 |
| Slope 10 | 77    | 0.45       | 1.13       | 0.0                   | 1.4                           | –                           | 86%                                 |
| Slope 11 | 69    | 0.47       | 1.17       | −0.4                  | 2.1                           | –                           | 61%                                 |
| Slope 19 | 77    | 0.61       | 1.50       | −0.1                  | 0.9                           | –                           | –                                   |
| Scrub 1  | 77    | 0.51       | 1.26       | −0.5                  | 3.4                           | –                           | 47%                                 |
| Scrub 4  | 77    | 1.82       | 7.21       | 0.7                   | 2.8                           | –                           | –                                   |
| Scrub 5  | 77    | 0.48       | 1.20       | 4.2                   | 10.3                          | 39%                         | 27%                                 |
| Scrub 6  | 77    | 0.88       | 2.30       | −2.7                  | 1.6                           | –                           | –                                   |
| Scrub 8  | 77    | 0.79       | 2.01       | 1.2                   | 2.8                           | –                           | 78%                                 |

: A4c. Contrast and limit of the 11 labeled buildings, VV, on the track drawn in @fig-loss. This is the track where lower-quartile contrast most exceeds, or comes closest to, the limit. Median and lower quartile name the measure of the surroundings. Backscatter to lose is the share of the building's backscatter whose loss lowers its pixel by the limit. A dash means that losing everything it adds is detected less than half the time. {tbl-colwidths="[13,9,10,10,15,15,14,14]"}

### A5. Two tracks {#a5}

| Rule                               | 2 dB on: track 142 only | 2 dB on: track 77 only | 2 dB on: one track, pooled | 2 dB on: both tracks |
| ---------------------------------- | ----------------------- | ---------------------- | -------------------------- | -------------------- |
| Stronger track                     | 47%                     | 51%                    | 49%                        | 72%                  |
| Average of the two                 | 37%                     | 40%                    | 38%                        | 83%                  |
| Require both                       | 15%                     | 15%                    | 15%                        | 79%                  |
| Combined evidence, as in table A1d | 48%                     | 52%                    | 50%                        | 81%                  |
| The changed track alone            | 61%                     | 64%                    | 62%                        | –                    |

: A5. Share of dates on which a 2 dB change is detected, by the rule that combines tracks 142 and 77, at 50 points. Each rule has its own threshold, set to raise false alarms on 2.8% of dates without change. The last row needs to know which track carries the change. With one threshold on both tracks and independent noise, requiring both detects a change on one track on at most about 17% of dates at any size. Measured on one track, pooled, it detects 16% at 3 dB and 16% at 5 dB. {tbl-colwidths="[32,17,17,17,17]"}

### A6. Tests on later passes {#a6}

| Surroundings   | Judged out of reach early: under half later | All cases: under half later | Judged in reach early: at least half later | All cases: at least half later |
| -------------- | ------------------------------------------- | --------------------------- | ------------------------------------------ | ------------------------------ |
| Median         | 10 of 11                                    | 13 of 16                    | 2 of 5                                     | 3 of 16                        |
| Lower quartile | 4 of 5                                      | 10 of 16                    | 5 of 11                                    | 6 of 16                        |

: A6a. Tests on later passes. Each building is judged on the first half of its standing passes; the largest fall its surroundings allow is then injected into the second half. A case is one building on one track (8 buildings have records long enough). Compare the first column with the second, and the third with the fourth. The second and fourth are the scores from judging every case the same way. Under half means that the fall is detected on under half of dates. Noise is not corrected for record length. {tbl-colwidths="[16,22,18,24,20]"}

| Surroundings   | Noise from all passes | Noise from standing passes only | Records too short to judge |
| -------------- | --------------------- | ------------------------------- | -------------------------- |
| Median         | 2 of 11               | 2 of 11                         | 1                          |
| Lower quartile | 6 of 11               | 6 of 11                         | 2                          |

: A6b. Buildings that can reach their limit on tracks 142 and 77, with the noise taken two ways. The standing-pass noise is corrected for record length. Equal totals do not mean the same buildings. {tbl-colwidths="[22,24,28,26]"}

| Surroundings   | Contrast against the limit | Injected dates detected | Cases detected on at least half of dates |
| -------------- | -------------------------- | ----------------------- | ---------------------------------------- |
| Median         | Under                      | 6% (712 of 11614)       | 1 of 94                                  |
| Median         | 0–1 dB over                | 35% (128 of 368)        | 0 of 3                                   |
| Median         | More than 1 dB over        | 100% (368 of 368)       | 3 of 3                                   |
| Median         | All cases                  | 10% (1208 of 12350)     | 4 of 100                                 |
| Lower quartile | Under                      | 14% (1100 of 7803)      | 2 of 63                                  |
| Lower quartile | 0–1 dB over                | 63% (1473 of 2334)      | 13 of 19                                 |
| Lower quartile | More than 1 dB over        | 88% (1939 of 2213)      | 16 of 18                                 |
| Lower quartile | All cases                  | 37% (4512 of 12350)     | 31 of 100                                |

: A6c. Tests on later passes at the 50 random points. Contrast and limit come from the first half of each series; a total loss is then injected into dates in the second half. A case is one point on one track (142 and 77). The 1 dB margin was chosen from the buildings' tests on later passes, before it was tried on these points. {tbl-colwidths="[19,24,29,28]"}

<!-- /appendix -->
