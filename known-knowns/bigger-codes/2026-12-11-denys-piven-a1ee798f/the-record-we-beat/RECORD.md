# The record we beat: A(31,8,8)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-11T08:50:00Z |
| HTTP status | 200 |
| Date header | Fri, 11 Dec 2026 08:50:00 GMT |
| Last-Modified header | Fri, 11 Dec 2026 00:39:47 GMT |
| ETag header | "20575-66250edd796ac" |
| Content-Length header | 132469 |
| sha256 of the fetched page | a75d6da83edb3414cc4324ebcb54abb49e5365339a0d6f48234ca7c5e08c948d |

## Extracted cell

The cell is in the list for longer codes headed "Lower bounds for A(n,8,8) and kissing numbers" (a table whose rows alternate between lengths n and values), under n = 31; the main table of the d = 8 section stops at smaller n for this weight. The mirror cell A(31,8,23) is not listed. The cell as it appears in the page source (line 2016 of the fetched page):

```
<td><a href="cwc/d8/a31.8.8.1366H">1366</a><sup>Car</sup></td>
```

Lower bound **1366** (label Car). This list gives lower bounds only; the upper bound used here is the Johnson bound 2638: it follows from the recursion A(n,8,w) <= floor(n/w * A(n-1,8,w-1)) from A(m,8,4) = floor(m/4), without any table cell: A(27,8,4) = 6, A(28,8,5) <= 33, A(29,8,6) <= 159, A(30,8,7) <= 681, A(31,8,8) <= 2638.

Labels, as described on the page:

- Car: Philip Carder, email 2026-12-01, 15 new bounds.
- Lin: Qihong Lin, email Oct. 2026, with 7 improved lower bounds for A(n,8,8), 32≤n≤39.

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d8/a31.8.8.1366H
