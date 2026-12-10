# The record we beat: A(75,14,8)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-09T04:43:30Z |
| HTTP status | 200 |
| Date header | Wed, 09 Dec 2026 04:43:31 GMT |
| Last-Modified header | Tue, 08 Dec 2026 21:24:43 GMT |
| ETag header | "203e2-66225f8902585" |
| Content-Length header | 132066 |
| sha256 of the fetched page | de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 |

## Extracted cell

Section "Bounds on A(n,14,w)", subsection "Values of A(n,14,8)", the table for n = 61 to 76 (the table lists n up to 76 for w = 8; the mirror cell A(75,14,67) is not listed). The cell for n = 75 as it appears in the page source:

```
<td>-93</td>
```

No lower bound of its own; upper bound **93**; no trailing `.`, so the cell is not marked exact. The cells for n = 73 to 76 are `<td>-91</td><td>-92</td><td>-93</td><td>-95</td>` (no lower bounds), and the cell for n = 72 is

```
<td>89-90</td>
```

with the note

```
We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by
deleting the points of one line from AG(2,9), and removing a point
from the eight lines parallel to it.
```

Appending three zero coordinates to the 89-word A(72,14,8) code keeps the weight and the distances, so the table gives A(75,14,8) >= 89 (A(n,d,w) does not decrease as n grows): this package compares against **89**. The page hosts no file for the 89-word code; how-we-built-it/w8starts.py builds it, with the three zero coordinates, from the same plane (how-we-built-it/COMMANDS.md).
