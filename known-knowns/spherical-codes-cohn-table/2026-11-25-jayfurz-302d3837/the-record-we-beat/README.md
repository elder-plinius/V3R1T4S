# The record we compared against

For this partial win the "record" is the state of one table row: row (3,33) of the table of spherical codes
maintained by Henry Cohn must list no polynomial and carry no star. Pages fetched for this record, one plain
curl request each (the commands are in how-we-built-it/claim_documents/how_fetched.txt):

| page | URL | UTC fetch time | HTTP | bytes | sha256 |
|---|---|---|---|---|---|
| plain-text table (all polynomials) | https://spherical-codes.org/plain | 2026-11-25T11:24:21Z | 200 | 370526 | 95ea63224ad6583b6d67c46ee66a7239313649ee5ba48ecbd87445aed0e0c5fc |
| index page (status source) | https://spherical-codes.org/ | 2026-11-25T11:24:21Z | 200 | 2896712 | e4066fed73fcc488894e7a3fc19cdbb42e2dfc5afc70d38fbf31dfe3550fbaf4 |
| posted coordinates of the row | https://spherical-codes.org/coordinates/3/33 | 2026-11-25T11:24:22Z | 200 | 1952 | 74c948ddff83e7c63311407b0cdf47d95d89ee25cc238679ae05ab8fc2b4ce28 |
| information page of the row | https://spherical-codes.org/code/3/33 | 2026-11-25T11:24:24Z | 200 | 881 | 30e3e0ca1cc83b382a0a59510c063670d6e52102555d21aac3baedb3fe387ae2 |

Extracted:
- plain-text table, the line of the row: `3,33,0.806397613648` (three fields: no polynomial).
- index page, the text of the row: "3 33 0.806397613648 D. A. Kottwitz, The densest packing of equal circles on a sphere , Acta Cryst. Sect. A 47 (1991), 158–165, doi: 10.1107/S0108767390011370 ." (no star after the number of points, no polynomial).
- the words "needs more optimization" occur 0 times on the index page fetched.

Read again by the NOVELTY skeptic (panel/novelty.md), one request each:

| UTC fetch time | URL | HTTP | bytes | sha256 |
|---|---|---|---|---|
| 2026-11-25T12:09:36Z | https://spherical-codes.org/plain | 200 | 370504 | cddd2d98be34617fc84c869498ef7acd5bb107d6ba825bfd375ab09bd96f3f3f |
| 2026-11-25T12:09:37Z | https://spherical-codes.org/ | 200 | 2896285 | 4369b5c0fbce824609bd6855836ad084d465e4d8d8b1616152ac18d0f276d941 |

What the skeptic read for the row is quoted in panel/novelty.md.

The pages themselves are not included; their sha256 values identify them.
