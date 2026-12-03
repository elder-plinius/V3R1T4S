# The record we compared against

For this partial win the "record" is the state of one table row: row (3,98) of the table of spherical codes
maintained by Henry Cohn must list no polynomial and carry no star. Pages fetched for this record, one plain
curl request each (the commands are in how-we-built-it/claim_documents/how_fetched.txt):

| page | URL | UTC fetch time | HTTP | bytes | sha256 |
|---|---|---|---|---|---|
| plain-text table (all polynomials) | https://spherical-codes.org/plain | 2026-11-26T11:25:10Z | 200 | 368603 | ba7137dea4299e64ab25b28da78829f0085706dfb10e468458f8e39540fbd056 |
| index page (status source) | https://spherical-codes.org/ | 2026-11-26T11:25:10Z | 200 | 2858243 | a4caf746844ab3df254c7d655043a424abb69c75e29771aee0e239b34ba0b494 |
| posted coordinates of the row | https://spherical-codes.org/coordinates/3/98 | 2026-11-26T11:25:12Z | 200 | 5834 | aaeab238a3fe31dd75df367c119757f32c3ccdf205ab1cb1f9219b6fe9d3c92c |
| information page of the row | https://spherical-codes.org/code/3/98 | 2026-11-26T11:25:13Z | 200 | 801 | 859191c4d4f72d06343222e16fc280b87f50eede0d8cd066bc175098de68f00b |

Extracted:
- plain-text table, the line of the row: `3,98,0.931239991046` (three fields: no polynomial).
- index page, the text of the row: "3 98 0.931239991046 N. J. A. Sloane, with the collaboration of R. H. Hardin, W. D. Smith, and others, Tables of spherical codes , 1994–1996." (no star after the number of points, no polynomial).
- the words "needs more optimization" occur 0 times on the index page fetched.

Read again by the NOVELTY skeptic (panel/novelty.md), one request each:

| UTC fetch time | URL | HTTP | bytes | sha256 |
|---|---|---|---|---|
| 2026-11-26T13:46:48Z | https://spherical-codes.org/plain | 200 | 368603 | 247067a85f75ee7adc010683dd76751d7bb4f9e1a5f3c41e093c285d63f2686f |
| 2026-11-26T13:46:48Z | https://spherical-codes.org/ | 200 | 2858100 | 12b5769e35a39375ca2262462dfaaa533cf16d0656609e318cee38bae9f8253b |

What the skeptic read for the row is quoted in panel/novelty.md.

The pages themselves are not included; their sha256 values identify them.
