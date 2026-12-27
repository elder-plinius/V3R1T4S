# Criterion check of claim version 2: glacier surge at RGI2000-v7.0-G-09-00977
context: subagent

## Clause by clause

| Clause | My own numbers | Result |
|---|---|---|
| Saved bundle | Glacier ID, ITS_LIVE extracts, profiles and code are there. No DEM strip IDs, because no strips were used; ICESat-2 track, beam and day take their place, and the ArcticDEM mosaic tiles are named. code/how_made/refdem.py needs a file dh.py that is missing. | met |
| 1. Segment of 2 km, 3 times own median, 120 days, 10 pairs, 2 sensors | km 38 to 58.4: 37 of 37 segments pass with the speed along the flowline (36 of 37 with plain speed). Shortest run 180 days, at least 89 different date pairs, Landsat and Sentinel-2. All 37 also pass with the own median from every pair, with pairs up to 35 days, with bins of 15, 30 and 60 days, and with no empty bin. Pairs at 3 times own speed cover 199 to 223 days without a gap over 6 days. | met |
| 1. Null model | The bare "3 times" rule also passes in quiet years on nearly still ice (km 29 to 37, own median 0 to 3 m/yr). The claim's extra "+100 m/yr" removes that. At km 38 to 52 the own median is 20 to 84 m/yr and the signal is 200 to 2,400 m/yr. | no problem |
| 2. Front advance of 200 m or more, thickening behind it | My edge measure, same tracks and beams: 16 of 16 beams on 5 tracks moved out, along the beam +0.25 to +2.9 km, median +1.85 km. Ice in the last km behind the old edge is 15 to 95 m higher per beam (median 40 m). The claim's own measure varied: strips of 0.5, 2 and 3 km give +0.78, +0.90, +0.90 km; limits of 8 to 30 m give +0.70 to +1.60 km; the coast of 2020 or 2024 as reference gives +1.65 or +1.00 km. | met |
| 2. This glacier's coast? | All old edges lie inside this basin's outline or within 53 m of it. The island is not touched, and no neighbour outline overlaps. | met |
| 3. "The front advances" | See above; the images agree (four of five lines +1.1 to +2.8 km in August 2026). | met |
| 3. "The speed-up starts upstream" | In m/yr: yes (next section). As a multiple of its own speed: only on the western part of the front. | met, weakly; not shown by the claim's own test |
| 3. "Not a retreat-driven acceleration" | No ICESat-2 beam near the stream shows more than 0.2 km of retreat from 2019 to mid 2024. At line 3 the edge moved out by 0.4 km from January 2022 to March 2024. The stream's coast had not thinned (+0.6 to +4 m on lines 1 to 3 from 2019/20 to 2022). The older DEM mosaic shows ice further out only on the slow western coast (0.2 to 0.5 km, 1.1 km at the nose). | met |
| 4. Lovell et al., newest version, any class | Zenodo still shows v4 (8 December 2026). ID not listed, 0 of 3,121 points inside, nearest 7.2 km. | met |
| 4. Guillet et al. 2025, 246 glaciers | Not in the public list. The list is short overall (150 entries) but not for this region: 33 glaciers in the cluster "svalbard_russian_arctic", the paper counts 24. Three rows carry no ID. The one in this cluster (from April 2012, up to 5,300 m/yr) cannot be this basin, which moved below about 60 m/yr in 2014 to 2019. | met |
| 4. No regional surge inventory | I read the data sheet: no. 129, "non surge-type", score 0. The basin was assessed and rejected, not listed as surge-type. Whoever reads "in" as "has a row in the table" would say not met. About ten searches of my own found no other listing and no report of this speed-up. | met, by sense |
| "Candidate surge-type glacier" | Earned. It also passes the test of Guillet et al. (2 times baseline for 120 days plus rising ice near the front). Surge or ice stream that stays on: open. | met |

## Verdict in short
The full criterion is met by the data, but rule 3 only just, and not by the test the claim uses for it. That test cannot tell an inland start from a speed-up that begins everywhere at once. The headline sentence and several others in CLAIM.md must be changed before anything is published.

How I worked: own scripts on the files in data/ first, then code/check.py (runs in 51 s, output identical to expected_output.txt). For six sample points every valid speed in the extracts equals the public ITS_LIVE cube. I also read the lower basin (572 blocks) from that cube to make yearly speed maps.

## Rule 3 in detail

**The claim's start rule has no power.** It asks for 2 times the old speed AND 20 m/yr more. Inland ice was already faster (about 25 m/yr) than coastal ice (0 to 15 m/yr), so it crosses that bar first even if everything speeds up together. I simulated exactly that: the same growth factor everywhere at the same time, no inland start.
- The rule still says "inland first" on all five lines in 68 % of 1,000 runs, and on four or more in 97 %.
- Without noise this null model gives the same start years for the last two km as the claim on lines 2, 4 and 5, and 56 of 62 km bins agree within one year.
- So "began inland and reached the coast one to four years later" is what a simultaneous speed-up would also look like.

**What does support an inland start (own tests):**
- Maps of one-year pairs, no lines needed: the largest 2 % of the rises lie 2.7 to 3.7 km from the sea (2019 to 2021) and 2.8 to 5.6 km (2020 to 2021), almost none at the front (5 of 210 cells within 1 km of the sea in 2020 to 2021, none in the other periods).
- Streamline of the early flow (2021 to 2023) through the middle of the stream, centre years 2019 to 2023: 25, 37, 53, 72, 109 m/yr at 3 to 4 km, but 6, 4, 8, 17, 37 m/yr in the last km.
- West: in September 2024 line 4 ran at 500 to 600 m/yr between 2 and 8 km, and at 11 m/yr in its last km. This lag also holds relative to its own speed (growth of the last km 0.2 times the inland growth in 2023, 90 % range -0.1 to 0.6).
- Landsat alone and Sentinel-2 alone both show the early rise.

**What speaks against it:**
- Relative to its own speed, the ice 1 to 2 km from the coast in the middle of the stream sped up at the same time as the ice inland, or slightly more (2020 to 2022: 1.16 times the inland factor, 90 % range 1.02 to 1.33).
- With the limit of rule 1 (3 times and +100 m/yr) the coast of line 3 passes first (February 2024 against June 2024). Lines 1, 2, 4 and 5 stay inland first.
- Line 1: from 2019/20 to 2021 and 2022 the ice 1 to 3 km from the coast gained 8 to 12 m/yr more than the ice 4 to 8 km inland.
- Fast phase: from August 2024 the coast of line 3 was among the fastest places, and in 2025 the zone above 1,000 m/yr spread up-glacier (line 3: 0 to 5 km above the coast in March, up to 9 km in July, up to 12 km in September). The rise from about 500 to 1,000 m/yr fell into the polar night without image pairs.
- 36 combinations of definition and season: inland first in 22, 25, 25, 35 and 32 on lines 1 to 5; coast first in 3, 0, 1, 0 and 1; the rest equal or undecided.

"Upstream" means 3 to 6 km from the sea on a flowline of 60 km. That is the literal word, but only just.

## Other weaknesses
- The missed stricter form of rule 3 was a real warning, not a formality: lines 1 and 2 show no clear inland lead. A reader who stops at the headline ("on all five lines") does not learn of it. The other misses are told openly. The replaced search box does no harm, since every strip and limit I tried gives the same answer.
- Control numbers recalculated: 27.6, 2.0, 12.2 and 6.1 are right. Only 4 of 10,182 other glaciers reach 3 times; the best other one in the Russian Arctic reaches 2.0.
- If rule 3 were judged not met, no partial win would hold: p1 needs a blind screening of a region, p2 a glacier already known as surge-type, p3 an entry in Lovell et al.

## Wording in CLAIM.md that must be corrected
Essential:
1. Headline and rule 3, "on all five lines ... the speed-up began inland, in 2021 or 2022 and 4 to 14 km above the coast, and reached the coast one to four years later": replace by the sentence below, and say that the start rule cannot exclude a simultaneous speed-up.
2. "In m/yr the inland ice led on every line": false for line 1 (and for line 2 at 2 to 3 km).
3. "One-year pairs show the same order": not on line 1.
4. "The last 2 km before the coast stayed within about 3 m": false for line 3, which rose by 7 and 9 m from 2022 to early 2024. It holds only with lines 3 and 4 merged.
5. "Began ... in 2021 or 2022": the claim's own row has 59 m/yr in 2020 against 23 to 28 before, and one-year pairs rise from 2019 on. Write "first seen by 2020, doubled by 2021 or 2022".
6. "Km 37.6 to 59.3": the flowline left the ice at km 58.2 to 58.9 in the images of 2020 to 2025, and ICESat-2 reads sea level beyond km 58.5 before mid 2024 and beyond km 59 still in January 2026. Sea ice off the front also moved at about 1,500 m/yr in spring 2026. Write "to km 58.4".
7. Add that the five lines follow the flow of summer 2026. The early stream met the sea between lines 1 and 4; the late start at the coast of line 5 shows the stream widening to the west.

Also needed:

8. "The coast had moved little": lines 4 and 5 went back by 360 and 680 m. On line 3 the "coast of 2021" lies on stranded ice about 0.5 km too far out, so its "120 m of advance" is about 0.4 km of retreat.
9. "60 to 76 m higher": medians of two distance bands from 4 passes; single beams give 15 to 95 m. Neighbouring beams are not independent; there are 4 tracks.
10. Front medians of 2025 and 2026 rest on four lines (no value on line 2 in 2025, on line 3 in 2026). Single lines scatter by up to 0.5 km (2020: -480 to +480 m).
11. "Every pass before mid 2024 read sea level (2.6 m)": pass medians are 2.2 to 5.8 m.
12. The data sheet with "non surge-type, score 0" belongs to Wytiahlowsky's Durham thesis (classes 4, 7, 9), not to the paper (3, 8, 9). Cite both.
13. Say that ICESat-2 passes from July 2024 to December 2025 were not loaded, and why. They cover the start of the fast phase.
14. "Within 1.0 km of 09-00973": my maps of spring and summer 2026 give 0.4 km.
15. Say that no DEM strips were used, and add dh.py or drop refdem.py.

Not checked by me: Figure 4 of Guillet et al., the lists of Kaeaeb, Leclercq and Dowdeswell, the release date of ITS_LIVE v2.2, the text of Mannerfelt's thesis (its public page says "mainly" Svalbard).

confirmed_scope: RGI2000-v7.0-G-09-00977 (Academy of Sciences Ice Cap, Severnaya Zemlya), absent from Lovell et al. v4 and the public Guillet et al. 2025 list and rated "non surge-type" by Wytiahlowsky et al. 2023, is a candidate surge-type glacier: between km 38 and 58 of its RGI 7.0 flowline every 2 km segment ran at 3 times its own median speed or more for at least 160 days in 2025 or 2026, the first and largest rise in m/yr (2019 to 2021) lay 3 to 6 km from the sea with no ICESat-2 beam showing over 0.2 km of retreat from 2019 to mid 2024, and ICESat-2 repeat tracks show the front 0.1 to 2.1 km further out in January to June 2026 than before July 2024, with thicker ice behind it.

pass: true
