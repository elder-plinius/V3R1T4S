# The record we beat: A(63,4,5)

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

The cell is in the list for longer codes headed "Bounds on A(n,4,5)" (a table whose rows alternate between lengths n and values), under n = 63; the main table of the d = 4 section stops at smaller n for this weight. The mirror cell A(63,4,58) is not listed. The cell as it appears in the page source (line 896 of the fetched page):

```
<td><a href="cwc/d4/a63.4.5.115337H">115337</a><sup>Piv</sup></td>
```

Lower bound **115337** (label Piv). This list gives lower bounds only; the upper bound used here is the Johnson bound 119133: it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2), without any table cell: A(60,4,2) = 30, A(61,4,3) <= 610, A(62,4,4) <= 9455, A(63,4,5) <= 119133.

Labels, as described on the page:

- Piv: Denys Piven, email 2026-12-10 with 28 codes.

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d4/a63.4.5.115337H
