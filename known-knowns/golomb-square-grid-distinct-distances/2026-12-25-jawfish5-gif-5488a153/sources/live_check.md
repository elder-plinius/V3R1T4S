# Live baseline check, Dec 25, 2026

Submission id: 2026-12-25-jawfish5-gif-5488a153
Cell: A193838(20) <= 32 against live A193838(20) <= 33

All pages were fetched live with curl on Dec 25, 2026. Times are given in UTC and in Mountain Time (MT, UTC-7). Third-party pages are not copied into this package; only URLs, fetch times, HTTP status and sha256 of the fetched bytes are recorded.

| Source | URL | Fetched (UTC) | Fetched (MT) | HTTP | sha256 of fetched page |
|---|---|---|---|---|---|
| OEIS A193838 | https://oeis.org/A193838 | 2026-12-25 18:28:56 | 2026-12-25 11:28:56 | 200 | 438cc9630dabf685b66de15fe37c49e7fcaf4a18d4da14167c1acdbad755d98a |
| OEIS A271490 | https://oeis.org/A271490 | 2026-12-25 18:28:57 | 2026-12-25 11:28:57 | 200 | 1ac7152530a8dce83fce93414fb6f9c9a37dae312f0ea2fd0e6d4d67d13f8a62 |
| OEIS A193838 history | https://oeis.org/history?seq=A193838 | 2026-12-25 18:28:57 | 2026-12-25 11:28:57 | 200 | d737b9e040c666121fb7b58c14d06cba69ed8e9c5a447a862e576f0c9198f022 |
| OEIS A271490 history | https://oeis.org/history?seq=A271490 | 2026-12-25 18:28:57 | 2026-12-25 11:28:57 | 200 | a2bc33a00d0f9993912b3a64a811494d2dd148d68a680cb9a9ee5b1b1e8314b3 |
| AZsPCs Point Packing final report | http://azspcs.com/Contest/PointPacking/FinalReport | 2026-12-25 18:28:58 | 2026-12-25 11:28:58 | 200 | b832e76e633e4fd5f903c0bea1367beb064f26b7671abed5e982f86830784a4f |
| Erdos Problem #1208 | https://www.erdosproblems.com/1208 | 2026-12-25 18:28:59 | 2026-12-25 11:28:59 | 200 | d751f61cedfdf7c158ea28b796eb94552d0ec9e72e530c19eecc6f5c79fd85a3 |

## What the live pages say

- OEIS A193838, comments: "Upper bounds for a(14) to a(26): 18, 21, 24, 26, 28, 29, 33, 36, 37, 40, 43, 46, 49. These have been obtained from the results of the Al Zimmermann competition. - Dmitry Kamenetsky, Apr 23 2021". For a(20) this gives <= 33.
- OEIS A193838, comments: "Upper bounds for a(15) to a(18): 20, 22, 24, 27. - Fausto A. C. Cariboni, Jul 16 2022". This does not cover n = 20.
- OEIS A193838 data: 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 15, 16, 18 (n = 1..14).
- OEIS A193838 history: latest revision #87 by Sean A. Irvine at Sat May 30 16:40:35 EDT 2026 (14:40:35 MT), a link change (http to https / doi). No bound change.
- OEIS A271490: inverse function to A193838; data 1, 2, 3, 4, 5, 6, 7, 7, 8, 9, 10, 10, 11, 11, 12, 13, 13 (n = 1..17). No separate upper bound for n = 20.
- OEIS A271490 history: latest revision #59 by Michael De Vlieger at Mon Jul 13 15:53:19 EDT 2026 (13:53:19 MT), a status change. No bound change.
- AZsPCs Point Packing final report (contest ended 10 Oct 2009): the best solutions listed for 12..26 points were checked by bounding box with exact integers; each has pairwise distinct distances. For 20 points the bounding box is 30 x 33, grid side 33. Full list of grid sides: 12: 16, 13: 17, 14: 18, 15: 21, 16: 24, 17: 26, 18: 28, 19: 29, 20: 33, 21: 36, 22: 37, 23: 40, 24: 43, 25: 46, 26: 49.
- Erdos Problem #1208 (last edited 20 December 2026): describes the Erdos-Guy lattice-grid distinct-distance problem and links OEIS A193838 and A271490; it lists no finite-n table values and no bound for n = 20.
- Comparison with the copies fetched earlier on Dec 25, 2026 (about 11:06 MT): the OEIS pages differ only in the site-wide "Last modified" footer and a Cloudflare script token; the AZsPCs page is byte-identical.

## V3R1T4S pull requests

Checked 2026-12-25 about 18:30 UTC (11:30 MT) through the public GitHub API for elder-plinius/V3R1T4S: all 1,539 pull requests (#1..#1601) were listed and their titles, bodies and head branches searched for "golomb-square", "golomb square", "A193838", "A271490", "distinct distance" and "point packing"; GitHub issue/PR search for "golomb", "A193838", "A271490", "golomb-square" and "distinct distances" was also run. The repository tree on main contains only the target page known-unknowns/record-tables/golomb-square-grid-distinct-distances.md for this target, and no known-knowns folder for it.

Result: 0 competing pull requests on golomb-square-grid-distinct-distances. (The only "golomb" hit is PR #1239, a Golomb ruler target, which is unrelated; PR #524 mentions "point packing" only as a phrase inside a hypersphere packing claim.)

## Conclusion

Live best known upper bound for A193838(20): 33. The witness gives 20 points in a 32 x 32 grid with all squared distances distinct, so A193838(20) <= 32 < 33.
