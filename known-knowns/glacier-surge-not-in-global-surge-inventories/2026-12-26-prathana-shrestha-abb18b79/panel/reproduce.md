# REPRODUCE skeptic: verdict

context: subagent

Claim checked: a new surge of glacier RGI2000-v7.0-G-13-53637 (Ulugh Muztagh), start August 2024, meeting rules (1) and (2), at a known surge-type glacier, absent from the public event list of Guillet et al. 2025 (partial win p2).

**Result: the claim reproduces.** Both rules are met by a wide margin with my own code, the saved data equal the public sources, and the author's script is deterministic. One detail of the claim sentence (front reached "in November 2025") is imprecise and should be reworded. The other problems below are in side statements.

## How I worked

1. I wrote and ran my own checkers before opening claim/code/check.py or claim/expected_output.txt. Definitions used, quoted from claim/CLAIM.md:
   - Rule (1): "along the glacier's RGI 7.0 flowline, ITS_LIVE image-pair velocities over a segment of at least 2 km are at least 3 times the glacier's own median velocity for that segment for at least 120 days, supported by at least 10 image pairs from at least 2 sensors"
   - Rule (2): "thinning of at least 5 m in the upper part and thickening of at least 5 m in the lower part of the glacier, or an advance of the front of at least 200 m with thickening behind it", from "a second, independent data set"
2. My strict choices for rule (1): the own median is taken over ALL pairs, surge included, and is the larger of the median of the speed magnitude and of the along-flow part (harder to beat). The surge speed is only the along-flow part, so noise does not add up. Every 30-day step must contain pairs and pass.
3. Then I compared the saved data with the public sources, ran the author's script twice, and attacked its choices.

## My numbers next to the claimed ones

| Property | Claim / author's script | My own check | Agrees |
|---|---|---|---|
| Rule 1, segment about km 6.3-8.3 | own median 45 m/yr, fast 390 days, 273 pairs | own median 44.7 m/yr, 780 days without a failing or empty 30-day step (28 Aug 2024 to 17 Oct 2026), 1012 of 1017 pairs above 3x | yes |
| Sensors | Sentinel-2, Landsat, few Sentinel-1 | Sentinel-2 635, Landsat 367, Sentinel-1 10 pairs; seven satellites | yes |
| Segments that pass | 13 of its windows | 166 windows of 2.04, 2.40 and 3.00 km | yes |
| Start | 22 Aug 2024 (edge of a 30-day step) | break point 25 Aug 2024 (62 to 295 m/yr); 23 July to 1 Sept when the step edges are shifted (one shift gives 8 June, on few pairs) | yes |
| Same winter window (15 Sept to 14 March), km 6.5-8.6 | not given | 2020/21: 8, 2021/22: 15, 2022/23: 40, 2023/24: 71, 2024/25: 293 m/yr | supports |
| Rule 2, thinning | km 4-5: -59.4 m | km 3-6.5 near the flowline: -31.1 m (zone medians); direct crossings under 30 m, raw heights without any reference surface: -48 m (n=97) | yes |
| Rule 2, thickening | km 9-10: +57.3 m, km 10-11: +53.6 m | km 9-12: +54.8 m; direct crossing, raw heights: +106 m (n=19, km 9.5-10) | yes |
| Ice-free ground | 0.00 m, spread 0.37 m | +0.02 m (5,564 crossings under 30 m, typical scatter 0.75 m) | yes |
| Front advance, 28 Sept 2025 to 6 Oct 2026 | median 620 m (520 to 1340) | 440 to 780 m row by row, median 660 m | yes |
| Rows for this glacier in the public Guillet list | 0 of 197 | 0 of 197, whole file searched; the six rows with only an old RGI6 number are in Greenland | yes |
| Known as surge-type | Lovell et al. v4, class 3 | class 3, "elevation change", Guillet et al. 2022 and Guo et al. 2023 (full table of the public record) | yes |

The three tongue passes of 2026 agree with each other, beam by beam (+43, +45 and +51 m above the reference; the three passes of 2021: -9 to -11 m).

## Are the saved data genuine?

- claim/data/velocity_pairs.npz: compared COMPLETELY with the public ITS_LIVE cube, not by sample. All 36,578 pairs, dates, satellites and 1,141,910 values each of vx and vy are identical.
- claim/data/is2: nine passes fetched again from the public address, including those that decide the result (3 Jan 2024, 30 Dec 2025, 8 Oct 2021, 1 Feb and 31 Oct 2021, 25 March, 29 June and 23 Sept 2026). All identical. The other files were not fetched again.
- claim/data/front_images.npz: identical to the public Sentinel-2 originals; no cloud class in the window.
- claim/data/reference_surface_glo30.npz: equals the public GLO-30 tile (largest difference 0.12 m).
- claim/data/guillet2025_public_events.csv and claim/data/lovell2026_rgi7.csv: byte-identical to the live files. Version 4 is still the newest version of the inventory.
- Right glacier: the end of the saved flowline (87.48823 E, 36.43059 N), the area (42.4 km2) and the median height (5861 m) match the public inventory table. The measured flow follows the flowline within 10 degrees (median, km 4.9-9.3).
- ITS_LIVE itself checked with my own feature tracking in Sentinel-2 images: Nov-Dec 2024 at km 6.0/7.0/8.0: 310/342/196 m/yr (ITS_LIVE 337/360/203). 16 Nov to 6 Dec 2023: 74/82/58 (ITS_LIVE 82/82/46). Tongue, Dec 2025 to Jan 2026, km 8-11.5: 980 to 1500 (ITS_LIVE 1090 to 1500). My tracking for winter 2022/23 was too noisy (moving shadows) to be used.

## Script

claim/code/check.py run twice: both outputs are byte-identical to each other and to claim/expected_output.txt; 15 seconds; it changes no file.

## Attacks that failed

- Snow taken for ice: in the snow-free public images of 18 July and 4 August 2026 the front stands about 180 m beyond the old mapped front; on 28 Sept 2025 it stood about 285 m behind it (same 11 central lines). That is about 465 m of advance without any fresh snow.
- Hidden earlier event: the script shows only the longest fast period since 2022. I listed all periods since 1986. With the author's limit (3x and at least +100 m/yr) every period of 120 days or more starts on 22 Aug 2024 or later.
- Passes saved under two dates: the script removes them correctly; so did I.
- Points on other branches: the outline includes a southern branch that did not change (-1 to -2 m). It dilutes the author's zone values and does not create the signal.

## Problems found

1. **"Reached its front in November 2025" is imprecise.** Twelve public images (median of 15 lines, 0 = old mapped front) show the front standing still at -304 m until 1 Oct 2025, then moving: -266 m on 18 Oct, -160 m on 31 Oct, -116 m on 7 Nov. The saved pairs already show 2,890 m/yr at km 11.2 on 10-18 Oct. November is right only for the first usable pair at the last ice point (11-19 Nov) and for the ice crossing the old mapped front line (between 25 Nov and 5 Dec). Suggested wording: "the front began to move in October 2025 and passed its old mapped position around the end of November 2025". No rule depends on this date, so I do not count it as a failure.
2. **A build-up before 2024 should be stated.** Winter speeds rose every year (8, 15, 40, 71 m/yr) before the jump. With the literal own median (all pairs) the start is in 2024 in all five segments I tested between km 5.1 and 10.0. With an artificially quiet baseline (only 2013-2020, or all months weighted equally) the along-flow speed would pass weakly, at about 50 to 90 m/yr, from 2023 and in one segment from August 2022. The clear jump is late August 2024.
3. **The weak-points text is too kind.** It says "up to about 150 m/yr" in summer and quiet below km 7.7. With the script's own definition, the 30 days from 28 Aug 2023 give 226 to 243 m/yr at km 3.9-7.9 (17-18 pairs) and 134 m/yr at km 7.7-9.8 (19 pairs). It lasted about five weeks, and part of it is probably image misregistration (40 to 140 m/yr across the flow), so it cannot meet 120 days.
4. **A useful pass is not mentioned.** Track 241 crossed the tongue on 2 Oct 2024 (279 points, -14.7 m), after the start but before the fast ice arrived. It strengthens the claim: the tongue was still low then.
5. The literal rule (1) alone is weak on the almost still tongue (own median 1 to 19 m/yr): noise passes it in 1998, 2006, 2014 and 2016-17. In two top segments (km 0.1-2.1 and 2.5-4.5) the summer speed-up of 2022 also passes it, for exactly 120 days and only with one choice of step edges. The author's extra +100 m/yr limit removes all of these. The evidence should rest on km 4.9-9.3.
6. The script prints a datum offset of "about -36 m"; ice-free ground gives -39.6 m. No effect, because only changes are used.
7. Two of the author's 13 front lines (1240 and 1340 m) end in snow on a side slope. The median is not affected.
8. The strongest thinning zone rests mainly on one later pass (30 Dec 2025, a true repeat of track 241 within 30 m); the passes of March and September 2026 support it with few points. Higher up (km 1-2.2) the thinning is -6 to -7 m.

## What I could not confirm

- The control run on 398 random glaciers: neither data nor code is in the folder.
- "Not in a regional event list" cannot be proven from files. Four searches of my own (English and Chinese) found no such list with this event; an event list for High Mountain Asia published in 2024 covers 2000-2020 according to its summary.
- The paper counts 261 surges, the public list has 197. The paper's data statement names exactly this public list as its catalogue, and the roughly 90% of the paper's text that I read does not mention this glacier. Three rows of the list have no glacier number; their dates (1990-1993, 2012, Nov 2019 to July 2022) do not fit this event.

pass: true
