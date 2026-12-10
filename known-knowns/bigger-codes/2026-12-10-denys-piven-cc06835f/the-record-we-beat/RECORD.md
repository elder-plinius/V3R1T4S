# The record we beat: A(45,8,8)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-10T21:29:22Z |
| HTTP status | 200 |
| Date header | Thu, 10 Dec 2026 21:29:22 GMT |
| Last-Modified header | Thu, 10 Dec 2026 20:15:31 GMT |
| ETag header | "204f0-6624d3cc1f161" |
| Content-Length header | 132336 |
| sha256 of the fetched page | 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed |

## Extracted cell

The cell is in the list for longer codes headed "Lower bounds for A(n,8,8) and kissing numbers" (a table whose rows alternate between lengths n and values), under n = 45; the main table of the d = 8 section stops at smaller n for this weight. The mirror cell A(45,8,37) is not listed. The cell as it appears in the page source (line 2033 of the fetched page):

```
<td><a href="cwc/d8/a45.8.8.8258H">8258</a><sup>Hu</sup></td>
```

Lower bound **8258** (label Hu). This list gives lower bounds only; the upper bound used here is the Johnson bound 21285: it follows from the recursion A(n,8,w) <= floor(n/w * A(n-1,8,w-1)) from A(m,8,4) = floor(m/4), without any table cell: A(41,8,4) = 10, A(42,8,5) <= 84, A(43,8,6) <= 602, A(44,8,7) <= 3784, A(45,8,8) <= 21285.

Labels, as described on the page:

- Hu: Guan-Ying Huang, emails 2026-10-20, 2026-11-22, 30 with 32+8+33 new codes.

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d8/a45.8.8.8258H

The hosted code this package starts from is the table's record code of the neighbouring cell A(46,8,8), 10002 words (label Hu): https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H
