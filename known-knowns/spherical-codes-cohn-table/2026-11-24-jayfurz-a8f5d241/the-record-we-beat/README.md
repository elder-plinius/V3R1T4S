# The record we compared against

For this partial win the "record" is the state of one table row: row (3,36) of the table of spherical codes
maintained by Henry Cohn must list no polynomial and carry no star. Pages fetched for this record, one plain
curl request each (the commands are in how-we-built-it/claim_documents/how_fetched.txt):

| page | URL | UTC fetch time | HTTP | bytes | sha256 |
|---|---|---|---|---|---|
| plain-text table (all polynomials) | https://spherical-codes.org/plain | 2026-11-24T11:22:12Z | 200 | 371025 | 46328e6605129b086ddc2baf72d91cf111e7e9a56a420ec313d0b026d1a77514 |
| index page (status source) | https://spherical-codes.org/ | 2026-11-24T11:22:13Z | 200 | 2911663 | 1db1a08625547273127221837de13f722cbbc81584d82a3436b548d0ed399b96 |
| posted coordinates of the row | https://spherical-codes.org/coordinates/3/36 | 2026-11-24T11:22:14Z | 200 | 2145 | 694b244efeebb3302357e8a96f020c5a64db74ff5bec6fc328c377eb864641e2 |
| information page of the row | https://spherical-codes.org/code/3/36 | 2026-11-24T11:22:14Z | 200 | 881 | 845560d3852e184428f1216fa6a577d729f3c5be230b519a00615271dfdfccef |

Extracted:
- plain-text table, the line of the row: `3,36,0.817248185290` (three fields: no polynomial).
- index page, the text of the row: "3 36 0.817248185290 D. A. Kottwitz, The densest packing of equal circles on a sphere , Acta Cryst. Sect. A 47 (1991), 158–165, doi: 10.1107/S0108767390011370 ." (no star after the number of points, no polynomial).
- the words "needs more optimization" occur 0 times on the index page fetched.

Read again by the NOVELTY skeptic (panel/novelty.md), one request each:

| UTC fetch time | URL | HTTP | bytes | sha256 |
|---|---|---|---|---|
| 2026-11-24T16:03:23Z | https://spherical-codes.org/plain | 200 | 370745 | f74f4a9544aeec4ad5234796fa3faaa9f65f05216de19720cebf205ec680d762 |
| 2026-11-24T16:03:24Z | https://spherical-codes.org/ | 200 | 2902133 | 4281225e3677058dcba14f6df5839957bc21db5f5dc48b510a4dae8f46ea2c20 |

The skeptic reports the row unchanged in that read: `3,36,0.817248185290`, no polynomial, no star.

The pages themselves are not included; their sha256 values identify them.
