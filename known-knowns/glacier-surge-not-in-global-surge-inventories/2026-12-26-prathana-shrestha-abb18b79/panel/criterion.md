# Criterion skeptic: verdict on partial win p2, glacier RGI2000-v7.0-G-13-53637
context: subagent
role: criterion

What I did: own calculations from the files in data/ with my own code. code/check.py runs and gives the expected output, but nothing below rests on it. For the novelty clauses only, I also read public web pages. "Own median" below means the median of all image pairs of the segment, all years, any interval. "Pass" of a segment means: 30-day medians at or above 3 x own median for at least 120 days.

## Clause 1: "a new surge event (onset in 2024 or later)" - met, with one caveat the claim must disclose
Speed at km 5.3-7.9 of the flowline: pairs inside 20 July-22 August 2024 give 81 m/yr (7 pairs, highest 101); pairs inside 17 August-1 October 2024 give 279 m/yr (24 pairs, lowest 147). After 1 September 2024, 99 % of the optical pairs are above 250 m/yr. That is a step, not a slow drift.

Share of single pairs at or above 3 x own median:

| segment | 1 Sep-29 Dec 2024 | same dates 2023 | 2022 | 2021 |
|---|---|---|---|---|
| km 4.9-6.9 | 97 % | 3 % | 2 % | 1 % |
| km 5.8-7.9 | 99 % | 3 % | 4 % | 1 % |
| km 6.8-8.8 | 98 % | 16 % | 10 % | 9 % |

- Summer speed-ups are real, every late summer. In 2021, 2022 and 2023 the peak fell back by October-November. In 2024 it did not.
- **Caveat, not disclosed in CLAIM.md:** the winter speed at km 4.9-7.9 was already rising: 19 m/yr (2021/22), 44 (2022/23), 80 (2023/24), 329 (2024/25), 908 (2025/26). October 2023-April 2024 was only 1.3-1.6 times the own median, but 4.0-4.6 times the level before 2022. If "own median" were read as the quiet level before 2022, km 5-8 would pass from late August 2023 and this clause would fail.
- Why I still accept it: the rule says "own median velocity for that segment", not "quiet level". With all pairs, every 2 km segment that starts between km 3.1 and km 8.5 passes from 22 August 2024 (three overlapping ones from June or July 2024). Ten times the quiet level (about 200 m/yr here) is also first reached in late August-September 2024.
- The heights agree independently. On one exactly repeated ICESat-2 line across the trunk near km 5, five passes from April 2021 to January 2023 are within 1 m of the pass of 3 January 2024. Then: -6 m on 31 December 2024 and -59 m on 30 December 2025. The mass transfer started after 3 January 2024.
- "Reached its front in November 2025" is fair: fast flow at km 11.2 in the pair of 10-18 October, km 11.6 in 26 October-3 November, km 11.8 in 11-19 November 2025 (old front near km 11.7).

## Clause 2: rule (1) - met
- Example km 5.3-7.4, 1 September-29 December 2024 (120 days): 133 pairs wholly inside, median 335 m/yr = 5.4 x own median (62). 39 of 40 Landsat pairs and 92 of 93 Sentinel-2 pairs are above the limit, from 12 Landsat and 22 Sentinel-2 dates. The run lasts 390 days between km 4.9 and km 9.3.
- The median used matches the wording. The claim's limit to pairs of 10-400 days changes nothing (62.4 against 62.0). Speed magnitude instead of along-flow speed gives the same start at km 4.9-8.8.
- Not said in CLAIM.md: the code demands at least 100 m/yr above the own median. Without that floor the bare rule also passes before 2024 in nine overlapping segments: four between km 0.1 and km 4.5 in July-October 2022 (seasonal, back to about 10 m/yr in winter) and five between km 8.1 and km 10.6 in 2016 (own median 5-10 m/yr, noise). None of the segments starting at km 2.6-8.0 does. So the bare rule is weak in the uppermost and lowest parts; the proof lies between km 4.9 and km 9.3, where the speed is far above any floor.

## Clause 3: rule (2) - met by the ICESat-2 heights alone
- **Upper part, true repeat:** track 241, 3 January 2024 against 30 December 2025, points 5 m apart: -59 m across the whole 900 m wide trunk at km 4.6-5.3 (90 points, 10-90 %: -67 to -52; raw -59, no DEM needed). Ice-free ground, points within 30 m: 0.0 m, spread 0.7 m (17,218 points).
- Is that "upper"? Km 5 of 12 is in the upper half by length, but slightly below the median height of the glacier (5860 m). The clause also holds higher up: km 1-2, about 5950-6020 m, same track, -7.0 m (109 points, 10-90 %: -9.4 to -3.5).
- **Lower part:** km 9.5-11: the early passes lie 9 to 20 m below the GLO-30 surface, the three passes of 2026 lie 42 to 51 m above it. No overlap. Points within 100 m of each other: +62 m from 2 October 2024 to 25 March 2026 (96 points, raw +62); +95 m from 8 October 2021 to 25 March 2026 (65 points, raw +99).
- "Repeat tracks" is literal for the thinning. On the tongue it means later cycles of the same numbered tracks on other ground lines, compared near their crossings. That is weaker, but raw and corrected values agree there, so the fixed surface does not make the result.
- CLAIM.md says no pass crossed the tongue in 2022 to 2024. That is wrong: there is one on 2 October 2024 (279 points), just after the chosen limit. The tongue was then still low, so it supports the claim. It should be named.
- Changed time windows: no effect. "Before" up to 2022, 2024, 22 August 2024 or August 2025, "after" from October 2025, 15 December 2025, March or June 2026: wherever passes exist, -55 to -57 m at km 4.7-5.5 and +55 to +59 m at km 9.5-11.
- Null: 157 cells of 1 km on 27 other glaciers of the scene: none 5 m thicker, 3 at least 5 m thinner.
- Front: four ice tests on 13 lines give a median advance of 620-640 m, smallest 500 m. Snow is not the cause: the river bed in front is snow-free on 6 October 2026, and the last points of the line (km 11.8-11.9, bare ground on 28 September 2025) move at 100-750 m/yr from November 2025. But these are Sentinel-2 images, not one of the listed second data sets. The front supports the result; it should not be counted as the second data set.

## Clause 4: "already known as surge-type" - met
Row "RGI2000-v7.0-G-13-53637,3,1" in the Lovell et al. v4 table. The evidence type and sources given in CLAIM.md are not in the file, so I could not check them.

## Clause 5: absent as an event from Guillet et al. 2025 - met for the public catalogue, not provable beyond it
- 197 rows, none for this glacier. Three rows carry no glacier id; their dates (1990-1993, from 2012, 2019-2022) exclude this event. The same massif has one other event (13-53598, 2008-2009).
- The list does not simply end too early: its newest starts are August and September 2024, both in High Mountain Asia. The paper counts 261 events, 64 more than the file. The paper names this repository as its catalogue, and the repository says its numbers may differ from the paper. So the claim may say "not in the public catalogue", never just "not in Guillet et al. 2025".

## Clause 6: absent from the regional event lists found by search - met as far as readable
- Lists my own searches found: High Mountain Asia 2000-2018 (Guillet et al. 2022), 2000-2020 (doi 10.3389/feart.2024.1499882), 1986-2021 (Remote Sensing 15, 4595), and West Kunlun 2016-2024 (Remote Sensing 17, 1290; another area). None can hold an event that began here in August 2024. CLAIM.md names no list it checked; it should.
- One gap: a Cambridge MPhil thesis of June 2025 on 19 surge-type glaciers of the Kunlun Shan (Hill, doi 10.17863/CAM.137570). The latest surge named in its abstract ends in April 2024. I could not read the full text (server error on the text version; I did not download the PDF). The repository's word search finds neither "Ulugh", "Muztagh", "Muztag" nor this glacier's coordinates in it. Its glacier table should be looked at before anything is published.
- The company web page is not an event list: no glacier name, no date, no event, no heights. But its 2025 map shows this glacier as the fastest of the massif, and its text says that glaciers there surge. So "first seen" or "first detected" must not be claimed.

## Controls
The 398 random glaciers cannot be checked from the folder, use three points instead of 2 km segments, and test only speed. Weak support. The nulls above (same glacier in three earlier years, ice-free ground, 27 other glaciers) are enough for an effect of this size.

## Strongest objection
The date "August 2024" depends on a median that is pulled up by the many pairs since 2021 (66 % of the record). Measured against the quiet years, the middle of the glacier was already about 4 times faster from September 2023. The literal wording, the step in the pairs and the unchanged trunk height on 3 January 2024 answer this, but the claim must disclose it.

confirmed_scope: Glacier RGI2000-v7.0-G-13-53637 (Ulugh Muztagh, eastern Kunlun), surge-type class 3 in the Lovell et al. v4 table, had a surge in which the ITS_LIVE speed between about km 5 and km 9 of its RGI 7.0 flowline jumped in the second half of August 2024 to more than 3 times the segment's own median over all image pairs and stayed there for more than a year, after a slower rise of the winter speed at km 5-8 from about 20 to about 80 m/yr between 2021/22 and 2023/24, with ICESat-2 showing the trunk near km 5 about 59 m lower on 30 December 2025 than on 3 January 2024 and the tongue at km 9.5-11 about 55-60 m higher in March-September 2026 than in 2021 and October 2024, and this event has no row in the public event catalogue of Guillet et al. 2025 (197 rows) and was not found in the regional surge lists that a search turned up, as far as these could be read.

pass: true
