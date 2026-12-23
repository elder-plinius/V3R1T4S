# The record we beat: A(22,4,7)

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

Section "Bounds on A(n,4,w)", row n = 22, column w = 7 (the table lists w <= n/2; the mirror cell A(22,4,15) is not listed separately). The cell as it appears in the page source (line 635 of the fetched page):

```
<td>8338<sup>p</sup></td>
```

Lower bound **8338** (label p). The d=4 table gives lower bounds only; the upper bound used here is the Johnson bound 10032. The table's cells are lower bounds and cannot give an upper bound; it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2): A(19,4,4) <= 228, A(20,4,5) <= 912, A(21,4,6) <= 3192, A(22,4,7) <= 10032.

Labels, as described on the page:

- p: using partitions, see [BSSS] and here. Most of these bounds are from the Brouwer-Etzion paper.
- J: not a label of the page; the Johnson bound 10032, computed without any table cells: it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2): A(19,4,4) <= 228, A(20,4,5) <= 912, A(21,4,6) <= 3192, A(22,4,7) <= 10032 (the d=4 table lists lower bounds only).
