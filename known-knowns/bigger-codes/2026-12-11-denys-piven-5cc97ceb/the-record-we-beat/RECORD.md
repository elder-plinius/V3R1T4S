# The record we beat: A(51,4,5)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-11T21:11:47Z |
| HTTP status | 200 |
| Date header | Fri, 11 Dec 2026 21:11:47 GMT |
| Last-Modified header | Fri, 11 Dec 2026 12:42:13 GMT |
| ETag header | "20654-6625b0571a7a5" |
| Content-Length header | 132692 |
| sha256 of the fetched page | 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb |

## Extracted cell

The cell is in the list for longer codes headed "Bounds on A(n,4,5)" (a table whose rows alternate between lengths n and values), under n = 51; the main table of the d = 4 section stops at smaller n for this weight. The mirror cell A(51,4,46) is not listed. The cell as it appears in the page source (line 885 of the fetched page):

```
<td><a href="cwc/d4/a51.4.5.47460H">47460</a><sup>Can</sup></td>
```

Lower bound **47460** (label Can). This list gives lower bounds only; the upper bound used here is the Johnson bound 49980: it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2), without any table cell: A(48,4,2) = 24, A(49,4,3) <= 392, A(50,4,4) <= 4900, A(51,4,5) <= 49980.

Labels, as described on the page:

- Can: Arhan Canli, email 2026-11-03/04, 11+28 new bounds.
- Di: Kerem Dilker, email 2026-11-26 with 31 new bounds.

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d4/a51.4.5.47460H
