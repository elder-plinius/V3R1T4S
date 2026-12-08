# The record we beat: A(25,4,6)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-08T06:52:24Z |
| HTTP status | 200 |
| Date header | Tue, 08 Dec 2026 06:52:24 GMT |
| Last-Modified header | Mon, 07 Dec 2026 21:39:50 GMT |
| ETag header | "202d1-6621210caa598" |
| Content-Length header | 131793 |
| sha256 of the fetched page | 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596 |

## Extracted cell

Section "Bounds on A(n,4,w)", row n = 25, column w = 6 (the table lists w <= n/2; the mirror cell A(25,4,19) is not listed separately). The cell as it appears in the page source (line 665 of the fetched page):

```
<td><a href="cwc/d4/a25.4.6.7800H">7800</a><sup>Ad</sup></td>
```

Lower bound **7800** (label Ad). The d=4 table gives lower bounds only; the upper bound used here is the Johnson bound 8379. The table's cells are lower bounds and cannot give an upper bound; it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2): A(23,4,4) <= 419, A(24,4,5) <= 2011, A(25,4,6) <= 8379.

Labels, as described on the page:

- Ad: Peter Adel, email 2026-11-09 with 13 new codes.
- J: not a label of the page; the Johnson bound 8379, computed without any table cells: it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2): A(23,4,4) <= 419, A(24,4,5) <= 2011, A(25,4,6) <= 8379 (the d=4 table lists lower bounds only).

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H
