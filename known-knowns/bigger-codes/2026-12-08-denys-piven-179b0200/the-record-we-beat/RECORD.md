# The record we beat: A(28,4,6)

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

Section "Bounds on A(n,4,w)", row n = 28, column w = 6 (the table lists w <= n/2; the mirror cell A(28,4,22) is not listed separately). The cell as it appears in the page source (line 700 of the fetched page):

```
<td><a href="cwc/d4/a28.4.6.15985H">15985</a><sup>Mea</sup></td>
```

Lower bound **15985** (label Mea). The d=4 table gives lower bounds only; the upper bound used here is the Johnson bound 16380. The table's cells are lower bounds and cannot give an upper bound; it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2): A(26,4,4) <= 650, A(27,4,5) <= 3510, A(28,4,6) <= 16380.

Labels, as described on the page:

- Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01).
- J: not a label of the page; the Johnson bound 16380, computed without any table cells: it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2): A(26,4,4) <= 650, A(27,4,5) <= 3510, A(28,4,6) <= 16380 (the d=4 table lists lower bounds only).

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d4/a28.4.6.15985H
