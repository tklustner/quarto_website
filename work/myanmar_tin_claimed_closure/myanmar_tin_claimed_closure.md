---
title: "Dating a mine halt and restart: Man Maw, Myanmar"
author: Tim Klustner
date: 2026-12-14
countries: [Myanmar]
category: Supply chain
bibliography: references.bib
csl: https://www.zotero.org/styles/nature
---

## 1. The question {#sec-question}

On 15 April 2023, the Wa State Central Economic Planning Commission announces that "all mining and excavation of mineral resources are suspended" statewide beginning 1 August.[@ita2023]

This suspension includes the Man Maw tin mine, hitherto responsible for about 80% of Myanmar's tin production.[@ita2021, p. 3; @horsey2026]

Crisis Group notes the market response to the suspension predates the mining halt itself. Two days after the announcement, on 17 April 2023, "benchmark tin prices on the London Metal Exchange immediately jumped by more than 10 per cent".[@horsey2026]

Crisis Group adds that "mining has since restarted," at Man Maw, "but output remains well below pre-suspension levels". It dates the halt (August 2023) and the first new permitting (July 2025), but not the restart.[@horsey2026]

Crisis Group calls "the lack of reliable information" a central concern in the tin market.[@horsey2026] Sparse information is ambiguous, meaning it cannot distinguish "no change is happening" from "no change is observable". The trade and satellite channels below help an analyst know when a silent channel can count as evidence.

The price jump for tin anticipates the halt by 3.5 months. From 1 August 2023, InSAR coherence at the mine's pit has its sustained exit in month 3, border trade in month 8, customs in month 9 and night light in month 16.

A mining restart at Man Maw registers between March and November 2025. InSAR coherence shows the pit idle until 2 March, while customs records increase to a level 2.5 times higher by November.

![](figures/fig-mine.png){#fig-mine fig-alt="A circular true-color Sentinel-2 image of the Man Maw mine area from 22 May 2023, 6.6 km across, ten weeks before the halt, with a 1 km scale bar at its lower left and a small globe at its lower right with Myanmar shaded. Pale bare ground in tracts and terraces runs across the center and the south, and forest covers the slopes around it. The sky is clear."}

## 2. Records and channels {#sec-channels}

Man Maw consists of shafts and portals underground, a surface excavation ("the pit", 10.3 ha) along with waste dumps, storage yards, and roofed structures (@fig-mine).

No open satellite reaches the shafts. Every channel, then, observes only a signature of the mine (the change a halt makes in that channel), not the mining activity itself.

![](/charts/assets/myanmar_tin_claimed_closure_key_sites.png){#fig-site fig-alt="A circular true-color Sentinel-2 image of the Man Maw mine area from 22 May 2023, 6.6 km across, with 15 key sites outlined in gray and each named by a chip in the color of its category. The pit, E1, lies near the center. Dumps S1 and S2 lie about 1 km west of it and S3 about 1 km east. New bare ground (C5, C6, C8, C10) and bare ground with no change seen (R1, R2, R3, R5) lie around it. The sites cleared after the halt (W50, W51, W131) lie 2 to 3 km to the west. A key stands to the right of the circle, and a 1 km scale bar stands at its lower left."}

This has two implications. First, a channel's halt signature can be produced by other causes (@tbl-channels). Second, an authentic signature appears in different channels at different times. For instance, a monthly customs channel might register its signature in the first month after the halt, while a signature of vegetation regrowth on idle ground may take months to show on the optical channel.

To reflect this complexity, a channel's signature has two dates. The first month out is the signature's first single month outside the channel's baseline range (the lowest to highest value before April 2023). The sustained exit is the first month that the channel's three-month average (a less volatile indicator of trend) departs its own, narrower range.

| Channel                     | Signature                                                                                                                                     | Other causes of the same signature                                                                                             |
| :-------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------- |
| China customs, one month    | Drop the month's tin ore weight below its baseline range                                                                                      | Ore from stock, processed from September 2023; ore from other Myanmar mines                                                    |
| China customs, three months | Drop the three-month mean below its range by month 3                                                                                          | Same as above                                                                                                                  |
| China border trade          | Drop the border weight of tin ore below its range                                                                                             | A closed crossing                                                                                                              |
| Night light                 | Dim the mine's light below its range                                                                                                          | A fall of the same size in a year with no halt; cloud months give no value                                                     |
| Optical satellite           | Stop new bare ground at the pit and let idle ground regrow                                                                                    | Clearing for roads, yards or farms; weeds that die back in March, so flat ground is idle or worked; cloud from June to October |
| InSAR coherence             | Raise the coherence of radar image pairs (InSAR) at the pit above the control parts' range (the season's effect), as idle ground changes less | The season, which moves the pit and needs a control; any surface change, whoever made it; only November to March tested        |

: The signature of a halt at Man Maw in each channel, and what else can produce it. {#tbl-channels}

## 3. Results {#sec-results}

Across channels, mining-related metrics decrease from their pre-halt levels, yet this decrease registers at different dates.

A sustained exit by month 3 (November 2023) is considered evidence of a mining halt.

This longer time horizon is necessary because a single low trade month is insufficient evidence for a halt. Release of stock, other mines or a shut crossing can each produce this result.

The sustained exit presents a higher bar for the channels to clear than other frameworks. For example, Landsat change detection confirms a change after three consecutive clear images, about 48 days on a 16-day revisit schedule [@zhu2014]. There are no conventional criteria for a sustained exit in trade and night light series.

InSAR coherence has its sustained exit first, at month 3 (November 2023). Border trade follows at month 8 (April 2024) and customs at month 9 (May 2024). Radar, which observes only the mine's surface features, registers the halt before customs, which weighs the ore.

Stock is the published reason for the trade lag. The International Tin Association (ITA) reports that processing of stockpiled ore has been "allowed since September 2023" and that stocks were "mostly exhausted" in January 2024, three months before the one-month customs ratio first falls below its range again.[@ita2024]

![](figures/fig7.png){#fig-channels fig-alt="Four panels, one per channel, each a row of dots against a shaded range, with a dashed line at the halt on 1 August 2023. Dots inside the range are gray; dots outside it, above or below, are blue. China customs, January 2020 to October 2026: ratio to the same month a year earlier on a log scale, range 0.30–6.30; one dot below it in September 2023, then inside it to March 2024, and 12 of 39 months below it. China border trade: range 0.08–10.41; below in September 2023, 10 of 37 months outside it, five below and five above, the five above in 2025–26. Night light at the mine: three months outside, April 2024 above, April 2025 below, April 2026 above. InSAR coherence at the pit, on its own axis from August 2023: the pit's shift against the control parts' range in the dry seasons 2023–24, 2024–25 and 2025–26 and two pairs in 2026; outside the range, almost all above, in 30 of 37 pairs, the first in November 2023."}

Another distinctive feature of the channels is whether a first month out lasts long enough to become a sustained exit.

Customs and border trade have their first month out (below) at month 1 (September 2023), then return inside in October 2023. The one-month ratios do not leave their ranges again until April 2024 (customs) and May 2024 (border trade).

The one-month customs ratio is below its range in 12 of 39 months. Border trade tracks the same tonnage metric, yet its one-month ratio is out in 10 of 37 months, with half of those above its range.

InSAR coherence is outside its control range in 30 of 37 pairs from month 3 onward (November 2023). The one-month ratio of night light is outside its range in 3 of 26 months (all Aprils), the first at month 8 (April 2024; @fig-channels). The sustained exit of night light comes at month 16 (December 2024; @fig-results), falling below its range.

The September 2023 customs drop is deep (0.11 of the year before), but explainable by an anomalous single month or release of mineral stocks. The signal that mineral stock cannot supply arrives at month 9 (May 2024), when the three-month mean leaves its range of 0.56–2.08.

![](figures/fig-results.png){#fig-results fig-alt="A table with a dot plot, one row per channel, on a month axis from August 2023, the span from the halt to month 3 shaded. Columns: channel, baseline range, first month out, months out, counted in the direction of the halt. A ring marks the first month out and a solid dot the sustained exit. China customs: range 0.30–6.30 times the same month a year earlier; first month out, below, in September 2023, and the sustained exit in May 2024; out in 12 of 39 months. China border trade: range 0.08–10.41; first month out, below, in September 2023, sustained exit in April 2024; out in 5 of 37 months. Night light: range 0.43–3.03; first month out, below, in April 2025, sustained exit in December 2024; out in 1 of 26 months. InSAR coherence at the pit: the control parts' shift, −0.45 to 0.52, limits varying by pair; first above the control range in November 2023; above in 15 of 16 months with a pair."}

| Channel                     | Against the signature§                                                                                                                                                                                                                      |
| :-------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| China customs\*†            | Below at month 1, then inside for 6 months. The sustained exit comes 6 months after month 3.                                                                                                                                                |
| China border trade\*        | Below at month 1, then in 4 isolated months, and above its range in 5 months of 2025–26. The sustained exit comes 5 months after month 3.                                                                                                   |
| Night light                 | Below in 1 month, 19 months after month 1. The sustained exit comes 13 months after month 3.                                                                                                                                                |
| InSAR coherence at the pit‡ | Rises in the first dry season, as the signature requires; the first pair misses by 0.01. Above the control range in 10 of 12 pairs in 2023–24, 11 of 12 in 2024–25 and 7 of 11 in 2025–26.                                                  |
| Optical satellite           | New bare ground stops at the pit, as the signature requires; idle ground stays bare, against the signature's regrowth. 2.1 ha went bare after 24 September 2023, 1.8–2.1 km west of the pit and none at the pit; no regrowth by March 2024. |

: How each channel compares to the signature of a halt on 1 August 2023. \* Customs and border trade weigh ore, not metal. † No source gives the tonnage of ore in stock. ‡ InSAR covers one part of the mine, one pair every 12 days. § 2025–26 observations followed the 2023–24 results. {#tbl-results}

## 4. Rivals {#sec-rivals}

In play to explain Man Maw's present work activity are three rival explanations (@fig-rivals).

In rival A, work stops at the pit and across the site. In B, the pit works as before. In C, the pit stops and work continues elsewhere on the site (see the clearings 1.8–2.1 km west of the pit; @fig-site, @fig-sites).

Each channel gives one score from −2 to +2 to each rival, including 0 (evidence that does not affect a rival's weighing) (@fig-rivals).

![](/charts/assets/myanmar_tin_claimed_closure_rivals.png){#fig-rivals fig-alt="A grid of dots, one row per channel and one column per rival. A is stopped, B is pit worked as before and C is pit stopped, work elsewhere on site. China customs, Thailand customs, night light and optical regrowth show no change for any rival. China border trade raises A (+1) and lowers B (−1). InSAR coherence at the pit raises A and C and lowers B. Optical new bare ground lowers A and B and raises C. The sharp image of 2026 lowers A and raises C. Totals, with channels that fail alike counted once: A 0, B −3, C +3."}

Crisis Group concludes Man Maw is in a "slow restart", and customs weight agrees.[@horsey2026] China imported 39,600 t of tin ore from Myanmar in the first half of 2026 against 35,100 t in all of 2025.

The channels considered here are consistent with continued work around the pit, but not the pit itself. InSAR coherence shows idle ground there in 7 of 11 pairs of 2025–26. The new clearings lie to its west (@fig-sites).

![](/charts/assets/myanmar_tin_claimed_closure_sites.png){#fig-sites fig-alt="Thirty circular chips of true-color Sentinel-2 images, one column per site and one row per scene: 23 November 2022 before the halt, then 28 November 2023, 12 December 2024, 27 November 2025 and 2 December 2026. The six sites sit under five category headers: pit E1 (10.3 ha), dump S3 (5.9 ha), new bare ground C5 (1.6 ha), bare ground with no change seen R3 (3.8 ha), and two sites cleared after the halt, W51 (2.1 ha) and W131 (0.9 ha). Each chip is a circle 760 m across with the site outlined in gray. The pit is bare in every scene. W51 and W131 are green in November 2022 and bare on 28 November 2023."}

## 5. Limits {#sec-limits}

Two limits bear repeating. First, no open channel reaches the underground work in the shafts.

Second, customs weight includes ore from stock and from other mines (@tbl-channels). An analyst without a stock record must interpret timing. Stock reserves can be sold exactly once, so a fall that persists after any plausible stock should have run out cannot come from stock.

Given these limits, the channels do not suggest the mine is producing at regular capacity (rival B), but cannot establish whether underground mining work persists (@fig-rivals).

The surface around Man Maw indeed changes (@fig-pair). New bare ground stops at the pit and idle ground shows no regrowth by March 2024, while 2.1 ha was cleared 1.8–2.1 km west of the pit after September 2023. By 2026 the western clearings hold roofed halls, a conveyor and a tailings basin. These changes fit work elsewhere on the site (rival C) as well as a stop (rival A).

![](/charts/assets/myanmar_tin_claimed_closure_pair.png){#fig-pair fig-alt="Two circular true-color Sentinel-2 images of the Man Maw mine area, 6.6 km across, side by side: 22 May 2023, ten weeks before the halt, on the left and 2 December 2026, 40 months after it, on the right. A 1 km scale bar stands at the lower left. Pale bare ground shows in both images, and the vegetation is darker in the 2026 image."}

An analyst might close this question using archive very-high-resolution (VHR) scenes over the plant from August 2023 to March 2024 and April to October 2025, focusing on its roofs and the clearings west of the pit (@fig-sites).

## 6. When the restart registers {#sec-restart}

The channels are consistent with a partial restart of mining at Man Maw between March and November 2025. The three-month China customs mean is inside its range in October 2025 and above it from January 2026. Meanwhile, clearing within 1 km of the pit grows each year, to 9.92 ha in 2026.

Crisis Group reports the restart without a timeframe. Together, radar and customs give one: the restart registers after 2 March 2025 and by November 2025.

*To have a claim like this one checked: [Claim check](/services/claim_check.html) or <tim@timklustner.com>.*
