# Table snapshot: main win, cell A193838(21)

Live pages fetched with curl on Dec 25, 2026 (details in sources/live_check.md). The pages themselves are not included (third-party content); only URLs, fetch times, HTTP status and sha256 of the fetched bytes are recorded.

| Source | URL | fetched (UTC) | fetched (MT) | HTTP status | sha256 of the response body |
|---|---|---|---|---|---|
| OEIS A193838 | https://oeis.org/A193838 | 2026-12-25T18:28:56Z | 2026-12-25 11:28:56 MT | 200 | 438cc9630dabf685b66de15fe37c49e7fcaf4a18d4da14167c1acdbad755d98a |
| OEIS A271490 | https://oeis.org/A271490 | 2026-12-25T18:28:57Z | 2026-12-25 11:28:57 MT | 200 | 1ac7152530a8dce83fce93414fb6f9c9a37dae312f0ea2fd0e6d4d67d13f8a62 |
| OEIS A193838 history | https://oeis.org/history?seq=A193838 | 2026-12-25T18:28:57Z | 2026-12-25 11:28:57 MT | 200 | d737b9e040c666121fb7b58c14d06cba69ed8e9c5a447a862e576f0c9198f022 |
| OEIS A271490 history | https://oeis.org/history?seq=A271490 | 2026-12-25T18:28:57Z | 2026-12-25 11:28:57 MT | 200 | a2bc33a00d0f9993912b3a64a811494d2dd148d68a680cb9a9ee5b1b1e8314b3 |
| AZsPCs Point Packing final report | http://azspcs.com/Contest/PointPacking/FinalReport | 2026-12-25T18:28:58Z | 2026-12-25 11:28:58 MT | 200 | b832e76e633e4fd5f903c0bea1367beb064f26b7671abed5e982f86830784a4f |
| Erdos Problem #1208 | https://www.erdosproblems.com/1208 | 2026-12-25T18:28:59Z | 2026-12-25 11:28:59 MT | 200 | d751f61cedfdf7c158ea28b796eb94552d0ec9e72e530c19eecc6f5c79fd85a3 |

## Extracted cell

- OEIS A193838, comments: "Upper bounds for a(14) to a(26): 18, 21, 24, 26, 28, 29, 33, 36, 37, 40, 43, 46, 49. These have been obtained from the results of the Al Zimmermann competition. - Dmitry Kamenetsky, Apr 23 2021". For a(21) this gives <= 36.
- The later OEIS comment of Fausto A. C. Cariboni (Jul 16 2022) covers only a(15) to a(18).
- OEIS A193838 history: latest revision #87 (Sat May 30 16:40:35 EDT 2026), a link change; no bound change.
- OEIS A271490 (inverse sequence) lists data for n = 1..17 only and gives no separate bound for this cell.
- AZsPCs Point Packing final report (contest ended 10 Oct 2009): the listed 21-point solution has bounding box 35 x 36, grid side 36.
- V3R1T4S pull requests on elder-plinius/V3R1T4S for golomb-square-grid-distinct-distances, checked 2026-12-25T18:30Z (11:30 MT): 0.
- Live best known upper bound for A193838(21): 36. This package: 35, strictly smaller.
