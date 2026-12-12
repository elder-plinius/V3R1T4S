# The record we beat: A(41,4,5)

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

The cell is in the list for longer codes headed "Bounds on A(n,4,5)" (a table whose rows alternate between lengths n and values), under n = 41; the main table of the d = 4 section stops at smaller n for this weight. The mirror cell A(41,4,36) is not listed. The cell as it appears in the page source (line 875 of the fetched page):

```
<td>19258<sup>p</sup></td>
```

Lower bound **19258** (label p). This list gives lower bounds only; the upper bound used here is the Johnson bound 20254: it follows from the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)) from A(m,4,2) = floor(m/2), without any table cell: A(38,4,2) = 19, A(39,4,3) <= 247, A(40,4,4) <= 2470, A(41,4,5) <= 20254.

Labels, as described on the page:

- p: using partitions.
- Ad: Peter Adel, email 2026-11-09 with 13 new codes.
- Piv: Denys Piven, email 2026-12-10 with 28 codes.

The table's record code for this cell: none is hosted (the bound has label p, a construction using partitions, no author named).

The code this package starts from is not a table code: it is the claimant's own A(40,4,5) code of 17513 words (V3R1T4S pull request #1433; the table's A(40,4,5) code is the 17504-word code with label Piv), which grew from the table's A(39,4,5) code (15618 words, label Ad): https://raw.githubusercontent.com/DenysPiven/constant-weight-codes/main/codes/d4/a40.4.5.17513.txt
