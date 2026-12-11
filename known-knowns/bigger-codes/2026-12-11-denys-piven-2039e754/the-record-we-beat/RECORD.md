# The record we beat: A(58,4,5)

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

The cell is in the list for longer codes headed "Bounds on A(n,4,5)" (a table whose rows alternate between lengths n and values), under n = 58; the main table of the d = 4 section stops at smaller n for this weight. The mirror cell A(58,4,53) is not listed. The cell as it appears in the page source (line 895 of the fetched page):

```
<td><a href="cwc/d4/a58.4.5.80981H">80981</a><sup>Piv</sup></td>
```

Lower bound **80981** (label Piv). This list gives lower bounds only; the upper bound used here is the Johnson bound 83311: it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2), without any table cell: A(55,4,2) = 27, A(56,4,3) <= 504, A(57,4,4) <= 7182, A(58,4,5) <= 83311.

Labels, as described on the page:

- Piv: Denys Piven, email 2026-12-10 with 28 codes.

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d4/a58.4.5.80981H
