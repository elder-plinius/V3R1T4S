# REPRODUCE: claim version 2, basin RGI2000-v7.0-G-09-00977 (Basin West, Academy of Sciences Ice Cap)
context: subagent

## What I did
1. Read CLAIM.md and REPRODUCE.md and looked at the arrays. Then I wrote and ran my own checkers for rules 1 to 4, taking the bank's text as the definition ("... at least 3 times the glacier's own median velocity for that segment for at least 120 days, supported by at least 10 image pairs from at least 2 sensors"; "an advance of the front of at least 200 m with thickening behind it"; "the speed-up starts upstream and the front advances"; "not listed ... in any class ... not among Guillet et al. 2025's 246 glaciers ... not in any regional surge inventory").
2. Only after that I opened code/check.py and expected_output.txt. check.py ran twice (51 and 54 s): both outputs are identical, and identical to expected_output.txt (apart from Windows line ends).
3. Compared the data with the public sources, without login. All sites answered except one university portal page (403), which I left alone.

## Genuineness
- **ITS_LIVE cube (field `url`): every saved value, not a sample.** All 17,797 flowline pairs and all 13,794 pairs of the five lines are cell-for-cell identical with the public cube. Pairs left out have fewer than 16 valid cells on the flowline (5 %), or at most 52 of 605 cells on the five lines. No selection that matters.
- **ICESat-2:** 30 passes from OpenAltimetry (19 chosen at this coast, 11 at random), 223,033 points: all identical, no point missing or extra.
- **Sentinel-2:** scenes of 6 September 2021, 22 September 2024 and 12 August 2026 (near infrared and green, 14 x 10 km at the coast) equal the public files; differences are rounding only.
- **Lists:** the newest Zenodo version is still v4 (record 24978507, 8 December 2026). data/lovell2026_rgi7.csv has the published checksum, all 3,121 points equal the published shapefile, and neither the spreadsheet nor the hazards list names this basin. The Guillet list is byte-identical. Row 129 of the Wytiahlowsky data sheet reads G093532E80531N, "non surge-type", 0. RGI60-09.00969 = G093532E80531N, 1032.8 km2, surge field 0: confirmed in public RGI 6 and RGI 7 tables.

## The one-sentence claim, number by number
| Clause | Claimed | Mine | Holds |
|---|---|---|---|
| Rule 1 stretch | km 37.6 to 59.3 (42 of 74 segments) | the same 42 with vector length; with the component along the line and a bare limit of 3 times, the same 42 plus a few noisy ones upstream | yes |
| Longest run of every segment | 166 days or more | 166 with the author's definition; 188 with my running 30-day window; vector length 172 (blocks) or 137 (running window) | yes, always above 120 |
| Time window | March 2025 to September 2026 | all 42 runs between 19 March 2025 and 28 September 2026 | yes |
| Sensors, date pairs | at least 206 different pairs | 206 (author's definition), 212 (mine); Landsat, Sentinel-2 and Sentinel-1 in all 42 runs; Sentinel-2 alone passes on 42 segments, Landsat alone on 41 or 42 | yes |
| Speed-up began inland on all five lines | 4 to 14 km above the coast, 2021 or 2022 | see rule 3; order holds, year depends on the limit (2020 to 2023) | yes, by the author's start rule |
| Reached the coast | one to four years later, 2023 to 2025 | the same with the author's rule; with other onset limits mostly 1 to 4 years | yes |
| Coast further out, same tracks and beams | median 0.85 km, 0.1 to 2.1 km, 15 beams of 4 tracks | true ice edge (5 m above the sea), shortest distance from the 2021 edge: 0.80 km, 0.11 to 1.99 km, 15 beams of 4 tracks. Along the track: 1.4 km, 0.12 to 2.4 km | yes |
| Ice within 1 km behind the old edge | 60 to 76 m higher | medians over beams +57 m (0.5 to 1 km) and +73 m (0 to 0.5 km); single beams +36 to +98 m | yes |
| Not in Lovell v4, not in Guillet, "non surge-type" in Wytiahlowsky | - | confirmed (limits below) | yes |

## Rule 1, other numbers
- Yearly medians km 44 to 48, mine: 30, 20, 23, 23 (2016 to 2019), 59, 49, 62, 90, 178, 757, 2,184 m/yr; claimed 23 to 28, 59, 52, 64, 88, 173, 739, 2,182. Fine.
- Polar night: last image at km 39 to 50 is of 1 October 2024, the next of 10 March 2025. Exact.

## Rule 2
- **It is glacier ice.** Outside the old edge I find 63 to 87 m (0 to 0.5 km) in January to June 2026. All 34 earlier passes read 2.2 to 3.8 m there. On the clear image of 3 May 2026 the laser edges of 4 May (track 767, four beams) lie exactly on the rim of a crevassed lobe, with flat sea ice beyond. The ice moved on between passes of the same track (track 325, January to April 2026: up to 0.5 km).
- **The box does not make the result.** With strips of 1, 1.5, 2 and 3 km, or no strip at all, every beam moved outward (without a strip 18 beams of 5 tracks, +0.12 to +2.4 km along the track, 16 of them more than 0.2 km). A strip of 0.5 km leaves only four beams (-0.05 to +0.3 km), too few to judge. The same measure on the still western nose gives -0.1 to -0.9 km (one beam +0.2 km among icebergs), so it does not invent advances.
- Flowline: km 38 to 46 -17 to -42 m, km 52 to 56 +37 to +56 m, km 56 to 60 +2 to +26 m; ice-free ground -0.02 m (8,464 points). Same picture as claimed (-28 to -42, +43 to +48, +13 to +15 m).

## Rule 3 (the part that failed in version 1)
- **Are the lines streamlines?** Yes. Against the velocities of June to October 2026 (identical with the public cube) the median angle is 0.6 to 1.3 degrees on lines 2 to 5 and 4.8 degrees on line 1, which runs in the slow margin. My own 2026 streamlines stay within 250 m of lines 3 to 5 for the first 12 km; lines 1 and 2 differ by up to 1.3 km near the coast. With the fields of 2024 and 2025 the paths meet the coast 1 to 3 km further east, so the main stream turned west as it sped up; the order below was tested on those paths too.
- **Order on the five lines.** Eight choices of pairs (all, up to 40 days, up to 100 days, spring, late summer, one-year pairs, Sentinel-2 only, Landsat only), component and vector length, ten limits. Onset limits (+15, +20, +30 m/yr, 2 and 3 times): 400 cases, inland first 371, same year 29, coast first 0. High limits (+50 to +200 m/yr, 5 and 10 times): 380 cases, inland first 257, same year 122, coast first 1.
- **Order on 22 own streamlines** from the fields of 2024, 2025 and 2026: 110 cases, inland first 88, same year 22, coast first 0.
- **Own axis through the whole stream** up to its eastern end, from all public pairs, with the author's start rule: first at 7 to 12 km above the coast (2021), at the coast in 2023, above km 15 only in 2024. The line heads cut off nothing. Yearly maps show the same.
- **No sudden retreat before it.** From the 2006 outline to 2021 the coast moved by 0.0, +0.1, -0.4, -0.4 and -0.7 km on lines 1 to 5 (claimed: between +0.12 and -0.68 km). From August 2018 to September 2024 the coast stood still or moved out by up to 0.2 km on lines 1 to 3 and went back slowly on lines 4 and 5 (0.2 and 0.4 km).
- **The bulge is real, but "coast unchanged" is not.** Same beams within 500 m of the line, spring 2022 to spring 2024: line 3 rose +6 to +8 m at 0 to 1 km, +10 to +15 m at 1 to 2 km and +6 to +13 m at 2 to 3 km; line 4 -1 m at 0 to 1 km, about +10 m (track 767) or -0.5 m (track 1109) at 1 to 2 km, +11 to +14 m at 2 to 3 km, +7 to +14 m at 4 to 5 km. Only on lines 4 and 5 did the coast itself stay level. On lines 2 and 3 the bulge reached the coast from the start. In early 2026 the last 2 km stood 54 to 97 m higher than in spring 2022 (claimed 86 to 89 m).
- **Could the coast have led?** No. Until September 2024 it was slower than the ice behind it, or at most equal to it (late summer 2024 on line 3). Ice piling up at a coast is also the opposite of a retreat-driven speed-up. But the big jump, from about 200 to 1,200 m/yr, happened unseen in the polar night 2024/25; the order is shown for the slow phase before it.

## Rule 4
Nearest Lovell point 7.2 km from the outline, none inside: confirmed. Of the ice faster than 300 m/yr in 2026, 174 km2 lie in this basin and none in 09-00972 or 09-00973. Guillet's public list has 146 of the 246 glaciers; I looked at the paper's Figure 4 myself: two marks on October Revolution Island, none on Komsomolets Island.

## Does the history spoil the result?
No. The three missed rules are stricter than the bank's text or were poor tests of it. The replaced box is the only serious point, and the advance stands with any strip from 1 km upwards and with none. The start order stands on lines I chose myself.

## Not confirmed
- The full list of Guillet's 246 glaciers is not public; the clause rests on the public part and on Figure 4.
- Kaeaeb 2023, Leclercq 2021, Dowdeswell and Williams 1997, the 2026 thesis and the "more than 40 searches": not opened or repeated (three searches of my own found no report of this speed-up).
- The control test: recomputed from data/control_speeds.csv only (27.6; 2.0; 12.2; 6.1: correct).
- The first form of the coast test: its box is not given, so it could not be rebuilt.

## Wording errors
**Essential (makes the claim false):** none.

**Minor (change no clause and no number of the one-sentence claim, but should be corrected):**
1. Results, rule 3: "the last 2 km before the coast stayed within about 3 m" is wrong for line 3 and for track 767 (+4 to +15 m). The table in check.py mixes different tracks before and after, which hides it. Say: the bulge lay 1 to 6 km inland and reached the coast on lines 2 and 3; only on lines 4 and 5 did the coast stay level. This is not evidence of "inland first" on line 3; the speeds are.
2. Results, images of 12 August 2026: "1,120 to 2,840 m" is wrong at its lower end. On line 1 muddy water (near infrared 0.16 to 0.18, water limit 0.12) was counted as ice. The true front on line 1 moved from km 9.48 to 9.87, about +0.4 km. Line 3 has no value that year (line 2 none in 2025), so these are medians of four lines, not five. With line 3 (about +2.6 km) the median is about +1.7 km. For 7 August 2025 I get about +0.7 km from five lines (claimed +0.46 km from four); for 2020 and September 2024 I agree (within 0.1 km of zero).
3. Results, rule 2: "48 m (0.5 to 1 km)" is the median of the 4 passes that survive the spread rule; three passes that read mostly sea were dropped. With all seven the median is 3 m. Say: 0.5 to 1 km out the ice had arrived only on part of the coast.
4. The one-sentence claim uses measures it does not name. Add: speed = component along the flowline; start = first spring with twice the 2016 to 2019 spring median and 20 m/yr above it; advance = shortest distance from the 2021 ice edge of the outermost ice of 15 m or more. On four beams (164/2, 164/3, 325/4, 325/5) that 15 m line stood 0.6 to 0.9 km behind the real edge, so their gain contains thickening; the 2.1 km of beam 164/3 is really 1.4 km. Track 606, beam 3, has a data gap in April 2026 that makes its value too small.
5. "In 2021 or 2022": with other fair limits the first year is 2020 to 2023; one-year pairs grow steadily from 2020. Better: "about 2021, by the start rule given".
6. Rule 1, "first passed between June 2023 and February 2026": the code also asks for 100 m/yr above the median and looks only from 2022 on. Say so.
7. State that the main jump happened in the polar night of 2024/25 without images.
8. "Above km 38 nothing changed by more than 0.8 m": I get up to 0.9 m, and 2 m at km 36 to 38.
9. Fast ice (over 300 m/yr) comes within 0.4 km of 09-00973 and 1.4 km of 09-00972 in my 2026 medians, not 1.0 and 2.3 km.
10. code/how_made/build2.py leaves out a 2018 image without a word in CLAIM.md. Harmless (that coast stood 0 to 0.3 km further out), but say it.

pass: true
