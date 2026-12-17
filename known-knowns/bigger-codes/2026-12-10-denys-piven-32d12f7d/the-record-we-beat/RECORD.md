# The record we beat: A(55,4,5)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-10T08:44:40Z |
| HTTP status | 200 |
| Date header | Thu, 10 Dec 2026 08:44:43 GMT |
| Last-Modified header | Tue, 08 Dec 2026 21:24:43 GMT |
| ETag header | "203e2-66225f8902585" |
| Content-Length header | 132066 |
| sha256 of the fetched page | de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 |

## Extracted cell

The cell is in the list for longer codes headed "Bounds on A(n,4,5)" (a table whose rows alternate between lengths n and values), under n = 55; the main table of the d = 4 section stops at smaller n for this weight. The mirror cell A(55,4,50) is not listed. The cell as it appears in the page source (line 880 of the fetched page):

```
<td><a href="cwc/d4/a55.4.5.66596H">66596</a><sup>Sma</sup></td>
```

Lower bound **66596** (label Sma). This list is marked "Lower bounds only" on the page; the upper bound used here is the Johnson bound 68013: it is one step of the recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)): A(55,4,5) <= floor(55/5 * A(54,4,4)) = 68013 with A(54,4,4) = 6183, an exact value given in the page's section "Values of A(n,4,3) and A(n,4,4)" (the recursion from A(m,4,2) = floor(m/2) alone gives the weaker 68156).

Labels, as described on the page:

- Sma: Basma Smart (Iraq), with Claude (Anthropic), email 2026-11-24 with 21 new codes.

The table's record code for this cell: https://aeb.win.tue.nl/codes/cwc/d4/a55.4.5.66596H
