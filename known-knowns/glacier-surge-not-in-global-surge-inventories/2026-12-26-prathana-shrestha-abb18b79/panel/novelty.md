# NOVELTY verdict: surge of glacier RGI2000-v7.0-G-13-53637 (partial win p2)

context: subagent

All times are UTC on 26 December 2026. Requests were plain ones with the user agent "V3R1T4S research agent"; web search and web fetch tools used their own. File names are relative to `claim/`.

## 1. Status page, fetched once

- https://zenodo.org/records/15600657/latest, 18:00:00, HTTP 200. It leads to https://zenodo.org/records/24978507 (version v4, published 8 December 2026).
- Value: the glacier is listed as surge-type, class 3 (the highest), one entry, evidence "elevation change", sources Guillet et al. 2022 and Guo et al. 2023. The inventory gives no surge dates, so it contains no event.

## 2. Answer in short

No source I could open publishes this surge as an event with its glacier and its start. A company web page, public since 3 April 2026, does show that a surge was under way here in 2025. It is the earliest public sign of this surge that I found, and the claim must say so. The page does not say which glacier surged, since when, or that ice mass moved, and no simple edit of it gives these. On that scope the claim passes.

## 3. Lists of surge events

| Source (all HTTP 200) | Covers | This glacier |
|---|---|---|
| Guillet et al. 2025, public list, https://raw.githubusercontent.com/gregguillet/surge_events_catalogue/HEAD/surge_events.csv, 18:01:54 (same as `data/guillet2025_public_events.csv`; the repository has no newer commit, release or issue) | 197 events, newest start September 2024 | no row. Neighbour 13-53598 has one (August 2008 to September 2009) |
| Guillet et al. 2025, paper, https://www.cambridge.org/core/product/F8F43F9A6A151A92FDD11C451213591F/core-reader, 18:07:54, and its Figure 4, 18:33:40 | 261 events on 246 glaciers, 2000 to 2024 | no mark on the map, see below |
| Ke et al. 2024, event table, https://doi.org/10.6084/m9.figshare.26816068.v1, 18:50:26 | 337 events in High Mountain Asia, 2000 to 2020 | listed as surge-type, no event. Neighbours 13-53598 (2006 to 2010) and 13-53577 (2016 to 2019) have events |
| Cao et al. 2024, https://zenodo.org/records/14140535, 18:16:19 | surge-type glaciers of High Mountain Asia with active periods | "possible" surge-type (as RGI60-13.49059), no active period |
| Guo et al. 2023, https://zenodo.org/records/7961207, 18:56 | 1970s to 2020 | "verified" surge-type, no dates |
| World Glacier Monitoring Service, event table of 10 February 2026, https://wgms.ch/downloads/DOI-WGMS-FoG-2026-02-10.zip, 18:25:57 | reported events worldwide, newest surge entry 2017 | none. The only entry for this mountain is Yulinchuan Glacier, 2009 |
| https://zenodo.org/records/19660900 and https://zenodo.org/records/25629319, 18:16:19 | 17 glaciers with repeated surges; possible detachments in Tibet | not listed |

Not opened, because they end before 2024: Guillet et al. 2022, Yao et al. 2023, Kääb et al. 2023.

**The gap in Guillet et al. 2025.** The public list covers about 150 of the paper's 246 glaciers, and only 75 of its 167 in High Mountain Asia. (One row there has no glacier number; it runs from November 2019 to July 2022, so it is not this event.) The list alone therefore proves little. The paper's Figure 4 marks its glaciers on a map. I placed 40 glaciers of the public list on it (median error 1.9 pixels, about 0.1 degree). There is no mark at Ulugh Muztagh; the nearest is about 270 km away. The map is not complete: three glaciers of the list have no mark either, the neighbour 13-53598 among them. Still, this glacier is in neither of the two public records of that study.

**A regional thesis that would not open.** A. Hill, "An Investigation into Understudied Surge-Type Glaciers in the Kunlun Shan" (master's thesis, Cambridge, June 2025, public since 26 November 2026, https://doi.org/10.17863/CAM.137570) studies 19 glaciers of the range. Its abstract dates a surge as late as April 2024, so it could in principle hold this event. The repository answered HTTP 500 to ten requests for the thesis or its text version between 18:03 and 19:24, and HTTP 503 once. Another thesis there failed the same way, so its file store was down, not closed to me. OpenAlex holds the full text and answers word searches on it (HTTP 200, 18:17 to 18:45):
- not in the text: this glacier's number (13.49059, asked twice), its neighbour's (13.49060), "Ulugh", "Muztagh", "Yulinchuan", "August 2024", "September 2024";
- in the text: at least one of 55 other glacier numbers of the range, so such numbers can be found; also the word "Muztag", without its context.

The thesis identifies its glaciers by these numbers, so this glacier is not among the 19 as far as its text can show. The free quota of the index ran out several times in between (HTTP 429); after the last refusal at 18:45 I stopped.

## 4. Papers, preprints, abstracts, data, code, news

- 39 web searches in English and Chinese (one in Russian): by mountain (Ulugh Muztagh, Muztag, 木孜塔格), range (东昆仑), 跃动 and 涌动, coordinates, RGI 6, RGI 7 and GLIMS numbers, Chinese glacier names, "start August 2024", news and social media.
- Queries to OpenAlex (also the 23 works citing Guillet et al. 2025), Crossref, arXiv, DataCite, Zenodo, GitHub and Wikipedia, mostly for work since mid 2024.
- Papers on this mountain from 2025 and 2026 cover the energy balance to 2023, area and front changes from 1960 to 2023, albedo from 2015 to 2020, glacial lakes, and ice-dammed lakes to 2024. None reports a surge here after 2023. Two papers on ScienceDirect answered HTTP 403. I did not go around that and know them only from an abstract and a search excerpt.
- I found no conference abstract, data set, code or news report on this event.

## 5. The company page

**What it is.** https://constellarstudio.github.io/cn/cases/glacier_velocity/ and its English version, 18:02:27, HTTP 200. The site's public history has one commit for this page, on 3 April 2026 at 02:42, online the same minute and unchanged since. The public publication list, ORCID record and Crossref entries of the person who added it hold no paper on glacier speeds or surges. I found no paper, preprint or data behind the page.

**What its map shows.** I read it with its own axes and colour bar along the flowline in `data/rgi7_shapes.geojson`. Mean speeds in 2025 on this glacier: about 250 m/yr at km 5.5, about 870 to 970 from km 6 to 10 (the scale ends at 1,000), about 640 at km 11 and about 140 near the front. The next fastest glacier, 13-53631, reaches about 140 at most. (The small outline 13-53760 only catches the edge of the same fast ice.)

**What its text says.** Speeds in the area go up to over 2,000 m/yr. Some glaciers surge, speeding up within months to hundreds or thousands of m/yr. It calls this "the first confirmed observation of glacier surging in this region". In the claim's own data this glacier has medians of about 1,400 to 1,800 m/yr from km 5 to 12 in October to December 2025. The page is almost certainly describing this very surge.

**Reasons to say the event was already known**
1. The place can be read off the map, and the year is printed on it.
2. The page calls what it saw surging, and only this glacier fits the speeds.
3. It was public almost nine months before the claim.

**Reasons to say it was not**
1. It never says which glacier surged. The only glacier with a curve is another one (36.407 N, 87.277 E), which stays below 15 m/yr.
2. It gives no start. A yearly mean cannot show one, and its study period is 2020 to 2025.
3. It has no heights and no front position. By the bank's own rules a surge needs that second, independent evidence.
4. It is not a list of events. Its "first" is also wrong: surges here in 2006 to 2010 and 2016 to 2019 were already published (section 3).

**Decision.** The page made it known that ice was surging on this mountain in 2025. It did not make this event known in the sense of p2. My instruction asks whether simple edits of a published object give the claimed one. Turning the map position into an inventory number is such an edit. The start in August 2024, the mass transfer (over 50 m of thickening on the tongue) and the 620 m advance are not: they need new measurements. (These numbers are the claim's; I did not check them.) The claim names the page and goes beyond it, so this is not a tie.

## 6. This repository

https://github.com/elder-plinius/V3R1T4S, 18:05 to 18:07 and 18:44, HTTP 200: `TROPHY_CASE.md`, all file names in the tree including `known-knowns/`, and a search of all open and closed issues and pull requests for "surge", "Kunlun", "Muztagh", "ITS_LIVE", the target id and the glacier number. There is nothing on this target. The four hits for "glacier" concern a mass balance model for Norway and a tool.

## 7. Scope of this pass

- New: a dated record of this surge with evidence of mass transfer, absent from every event list I could check.
- Not new: the first sighting. That belongs to the company page of 3 April 2026. The claim must credit it with that date and must not say "first" or "discovered".
- To add to the claim: the lists of section 3, and that the public list covers only about 150 of the paper's 246 glaciers.

pass: true
