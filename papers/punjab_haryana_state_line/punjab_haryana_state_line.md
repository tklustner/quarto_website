---
title: "Punjab's fire count fell 90%. Did the burning?"
author: Tim Klustner
date: 2026-12-30
countries: [India]
category: Compliance
bibliography: references.bib
csl: https://www.zotero.org/styles/nature
---

By 21 November 2023, a recording has gone viral in Bathinda district, in India's Punjab state. It reportedly instructs farmers to burn the stubble off their rice fields after 15:30.[@tribune2023gurdwara] Burning earlier, it says, will provoke action from the local magistrate.

Before 15:00, a burning field can be detected by the satellites used to enforce a regional burning ban on stubble,[@ngt2015] under India's Commission for Air Quality Management.[@ppcb2024; @pib2023] That autumn, Suomi NPP (the chief of several satellites behind the official fire count[@tribune2024night]) makes its last daytime pass by 14:42, 48 minutes before the hour in the recording. Other satellites, like GK2A (a South Korean weather satellite), detect fires every hour (@fig-hours).[@jethva2026data]

Smoke from Punjab reaches Delhi, 280 km from Bathinda.[@iforest2025] While Punjab and neighboring Haryana state have in common a border, a rice harvest, and the satellites overhead, each state enforces the burning ban under its own plan.[@ppcb2024; @pib2023]

From 2021 to 2026, Punjab's official fire count falls 90%. Does this mean that fewer fields now burn in Punjab?

![](/charts/assets/punjab_haryana_state_line_hours.png){#fig-hours fig-alt="Two maps of Punjab and Haryana side by side, 2019 and 2026, with a small globe at the left that shades India and marks the two states. Each dot is a fire detected by the GK2A satellite between 16 October and 30 November, colored by the hour it was first detected: gray by 14:00, before Suomi NPP's last daytime pass, then light to dark blue for 15:00, 16:00, and 17:00 or later. In 2019 most dots are gray or light blue. In 2026 Punjab is dark blue up to the state line, and Haryana has few dots, of every color."}

## 1. A 90% fall? {#sec-fall}

Prior studies show that fields in Punjab burn later in the day.[@jethva2026; @singh2025; @iforest2025] They do not test how far this alone would lower the official count, whether the hour differs across the state line, or whether a later hour also explains Haryana's fall.

In 2021, GK2A first detects 39% of Punjab's fires before 15:00, about when Suomi NPP ends its last daytime pass. In 2026, it is 1%. With the same number of detections in both years, a count that stops at 15:00 would fall 97%, more than the official count's 90%. So a later hour alone is enough for a fall this large.

Four explanations could make the official count fall this far:

1. Fewer fields burn.
2. VIIRS (the sensor on Suomi NPP) is wrong.
3. The rice was harvested at a different time, and fields burn at a different hour because of it.
4. Fields burn later for a reason other than the harvest, at an hour that the official count misses.

If fewer fields burned, the burned area would fall about as far as the official count. A burn scar remains visible for days on the field, no matter the hour it burned. iFOREST (a research group in New Delhi) maps a fall of 15% to 43% from 2021 to 2026, far less than the official count.[@iforest2025; @kochhar2026] (The 2026 maps give a low and a high estimate.)

But a whole-season map can misclassify plowed fields as burned, as a test on 20 random blocks shows (@fig-fires, note). iFOREST reports that its 2026 maps are 84% to 93% accurate in Punjab;[@kochhar2026] its report on the 2021 maps gives no accuracy check.[@iforest2025] So measuring burned area by itself cannot settle whether fewer fields burn.

And if VIIRS were wrong, other satellites would disagree with it at the same hour. They do not.

- GK2A, carrying a different sensor (AMI), makes 1% of its Punjab detections before 15:00 in 2026.
- NOAA-20 (another satellite that carries VIIRS) passes at about the same hour; its fire detections in the two states fall 93% from 2021 to 2026 (@fig-fires, top row).
- SEVIRI (a sensor on EUMETSAT's Meteosat satellites) detects more than 90% of large fires in Punjab after 15:00 in 2024 and 2025.[@iforest2025]

So the VIIRS on Suomi NPP is not wrong, but by day it misses every fire, in every season, that starts after 15:00.

Fire by fire, 78% of the fires that GK2A detects in Punjab in 2021 have a NOAA-20 detection within 3 km on the same day. In 2026, 14% do.

![The top row is NOAA-20, which runs through every season; Suomi NPP stopped observing on 2 November 2026.[@firms2026] GK2A's pixels are about 4 km wide and those of VIIRS 375 m, so the totals of the two rows cannot be compared. GK2A's published list stops at 2025; 2026 is analyst detection, by the same method, which detects every published fire on 12 test days of 2025. Every season starts on 16 October, because GK2A's detections in the first days of October 2022 and 2023 match no burn scars. In the test on 20 blocks (Sentinel-2, 2021 and 2025), 26% of the cropland more than 1 km from any detected fire is classified as burned.](figures/fig-fires.png){#fig-fires fig-alt="Two rows of eight small maps of Punjab and Haryana, one map a year from 2019 to 2026, 16 October to 30 November. Top row, fires detected by 14:54 by VIIRS: dense in 2019 to 2022, thinner in 2023, sparse from 2024 on. Bottom row, fires first detected after 14:54 by GK2A: present in every year, and dense across southern Punjab in 2021 and from 2024 on."}

## 2. Fields burn at a different hour across the state line {#sec-line}

If rice is harvested on other dates, or at another hour of the day, fields could burn at a different hour too. But because rice fields do not stop at the state line, a harvest explanation predicts that they burn at about the same hour on both sides.

The test compares detections within 20 km of the line on each side (@fig-line).[@geoboundaries2020] Over the same days of the season, between 2019 and 2023, the late share of fires (those first detected from 16:00 on, at least an hour after Suomi NPP's last daytime pass) is 15 to 47 points higher in Haryana than in Punjab.

Inside Punjab, where the state rules are the same, the late share differs by only 2 to 5 points between the first 20 km from the line and the next 20 km.

Fields burn at a different hour across the state line, where the state rules change and the crop does not.

![The text compares the same days of the season on both sides, so its gaps differ from the gaps between these lines.](figures/fig-line.png){#fig-line fig-alt="Two lines from 2019 to 2026: the share of fires first detected at 16:00 or later within 20 km of the state line. Haryana goes from 51% to 92% in 2023, stays near there until 2025, and is at 83% in 2026. Punjab climbs from 14% to 43% in 2023, then jumps to 94% in 2024 and reaches 99% in 2026."}

In 2024 this gap closes. Punjab's late share near the line goes from 43% to 94% in one season, pulling even with Haryana's 93%. From 2024, fields burn late on both sides of the state line, so comparing the two states no longer tests the harvest. Comparing dates does.

Because an earlier or later harvest changes the dates on which fields burn, the comparison is between the same dates in 2023 and 2024.

From 5 to 9 November, 44% of Punjab's detections are late in 2023, and 94% in 2024. If the detections of 2023 had come on the dates of 2024, the season's late share would be 48%. It is in fact 94%. So different harvest dates do not explain the jump.

If fields burn after Suomi NPP's last daytime pass, the late share should rise as the official count falls. Across all of Punjab, it does.[@jethva2026]

From 2021 to 2026, the late share goes from 30% to 98%, while the official count falls from 71,304 detections to 7,206.[@pib2023season; @pti2026]

The late share would also rise if fields stopped burning before 15:00 and none burned later instead. But then GK2A would not detect more large fires late in the day. It does.

Under one heat limit for all years, GK2A first detects 489 large fires from 16:00 on in Punjab in 2021, and 2,086 in 2026. Its large fires at all hours fall from 3,959 to 2,112, so this does not show that as many fields burn as before.

The size of the fall depends on when a satellite passes (@fig-aqua). In 2021, Aqua (another satellite behind the official count[@tribune2024night]) and NOAA-20 both pass over Punjab at about 13:45, and from 2019 to 2022 their detections rise and fall together.

Then Aqua's orbit drifts. By 2026 it passes at about 15:55, so the official count no longer stops at 15:00. NOAA-20 still passes at about 13:45. From 2021 to 2026, NOAA-20's detections in Punjab fall 93%, and Aqua's fall 60%.

Because 2021 is the peak season for both satellites, the comparison is also made from 2019: they fall 89% and 31%. Across northwest India, Aqua's detections also fall less than Suomi NPP's by 2025.[@jethva2026] Over the same state and the same seasons, the later pass gives the smaller fall.

![Light curves are NOAA-20, middle ones Aqua, and dark ones GK2A. The height of a curve shows when a satellite detects fires, not how many. Aqua's sensor (MODIS) has larger pixels than VIIRS, so it detects fewer fires at the same hour, and hotter fires would raise its detections. For GK2A, 2026 is analyst detection.](/charts/assets/punjab_haryana_state_line_aqua.png){#fig-aqua fig-alt="Eight rows, one a season from 2019 to 2026. At the left, three curves a row show the time of day at which NOAA-20, Aqua, and GK2A detect fires in Punjab. NOAA-20 stays between about 12:30 and 14:50. GK2A's curve goes from early afternoon to a peak near 16:30. Aqua's overlaps NOAA-20's until 2022, then goes later each season and peaks near 16:00 in 2026. At the right, a bar a row shows Aqua detections per 100 NOAA-20 detections: about 22 until 2022, then 25, 41, 78, and 131 in 2026."}

Haryana's official count falls even further than Punjab's: 95%, from 6,987 detections in 2021 to 362 in 2026.[@pib2023season; @pti2026] Near the line, its detections do come later. But across the whole state, its late detections fall as well.

Under the same heat limit, GK2A first detects 188 large fires from 16:00 on in 2021, and 15 in 2026. In Punjab, these late detections increase more than fourfold. In Haryana, they fall 92%. A later hour of detection therefore does not explain Haryana's fall.

Whether fewer fields burn, and how many fewer, is unresolved in both states.

## 3. Officials fine and pay by the official count {#sec-motives}

In Punjab, the pollution board texts its field staff official fire detections every day.[@ppcb2023] In 2024, a village officer must visit each reported site within 24 hours, with a fine due where a field burned.[@ppcb2024] In Haryana, the state offers awards to village councils. Since 2023, a council in the zone with the most fires can earn 100,000 rupees for a season with none.[@pib2023]

A field that burns after the last daytime pass is missing from the official count. This means no text goes out for it, and it is not counted when Haryana sorts its villages into zones by satellite detections.[@pib2023]

Punjab's fines come and go. In the financial year 2018–19, the state collects 16.8 million rupees.[@pib2019] For 2022, it collects 10,000. For 2023, it collects 18.9 million by October 2024.[@tribune2024] In the 2024 harvest, the late share across Punjab increases from 51% to 94%.

While this order of events fits later burning as a response to the fines, fines alone do not explain it. After the 16.8 million of 2018–19, only 15% of the detections in the next harvest come late.

Police cases rise too, from 1,144 in 2023[@tribune2024] to 5,718 by 27 November 2024.[@tribune2024cases] They do not start the jump: 3,479 come in November, and the late share is already 94% from 22 to 31 October.

One candidate for the jump is news of the pass time. The recording that names 15:30 is viral by 21 November 2023, before the 2024 jump.[@tribune2023gurdwara] A year later, the Supreme Court hears that an official reportedly advised farmers to burn after 16:00, and calls it very serious if true.[@pti2024]

Why Haryana burns later from an earlier date remains unexplained. It collects 6.2 million rupees in 2018–19, less than Punjab, yet half its detections near the line are already late by 2019.

Whatever the reason for the later hour, the official count can fall even if as many fields burn as before.

## 4. Four questions for a falling count {#sec-questions}

Punjab's official count is one case of a common problem. Four questions can test any metric that falls (@tbl-questions).

| Step | Ask of any falling count                                          | Explanation              | If it is right                                     | Result                                                                          |
| ---- | ----------------------------------------------------------------- | ------------------------ | -------------------------------------------------- | ------------------------------------------------------------------------------- |
| 1    | When does the sensor measure, and what happens outside that hour? | Fields burn later        | Detections come later as the official count falls  | In Punjab, enough for the whole fall; not in Haryana                            |
| 2    | Does another sensor agree?                                        | A faulty satellite       | Other satellites disagree at the same hour         | They agree: by 2026, few fires before 15:00                                     |
| 3    | Does a second measure fall as far?                                | Fewer fields burn        | The burned area falls as far as the official count | Unresolved: less than half as far in Punjab; maps can misclassify plowed fields |
| 4    | Does the change stop at a line that nature ignores?               | A different harvest time | Fields burn at about the same hour on both sides   | No, through 2023. Harvest dates do not explain 2024; hour of harvest untested   |

: Four questions for a falling count, in order. Run Step 1 before a count falls. {#tbl-questions}

The problem does not stop at the two states. iFOREST, for example, warns that estimates of Delhi's smoke built on the official count are inaccurate.[@iforest2025]

iFOREST already asks India's fire monitoring laboratory to publish burned area.[@iforest2025] Burned area can catch fields that burn at any hour. It needs state totals every season, and a published rate of plowed fields classified as burned. The official count combines satellites that pass at different hours, so it needs a total for each satellite, with its pass time.

What happens to Punjab's official count can happen to any fire count from a passing satellite, and to any metric from a sensor that measures only part of the time. Such a fire count can also change when its satellites change.

While a metric improves, the outcome it measures can stay the same. In these cases, the former in fact obscures the latter. Before you fine, pay, or claim progress on a falling count, ask what might make the count incomplete.

*To have a claim like this one checked: [Claim check](/services/claim_check.html) or <tim@timklustner.com>.*

## References

::: {#refs}
:::
