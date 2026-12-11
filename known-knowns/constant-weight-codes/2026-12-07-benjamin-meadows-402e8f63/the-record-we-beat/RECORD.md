# The record we beat: A(76,14,8)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-07T20:43:34Z |
| HTTP status | 200 |
| Date header | Mon, 07 Dec 2026 20:43:35 GMT |
| Last-Modified header | Mon, 07 Dec 2026 13:02:33 GMT |
| ETag header | "20289-6620ad6d773bf" |
| Content-Length header | 131721 |
| sha256 of the fetched page | 60020fb9c3d685ffd3a7e27b85a04725c9c4d23b1bdd0feac9a6c494a6bb1d14 |

## Extracted cell

Section "Bounds on A(n,14,w)", subsection "Values of A(n,14,8)", the table for n = 61 to 76 (the table lists n up to 76 for w = 8; the mirror cell A(76,14,68) is not listed). The cell for n = 76 as it appears in the page source:

```
<td>-95</td>
```

No lower bound of its own; upper bound **95**. The cells for n = 73 to 76 are `<td>-91</td> <td>-92</td> <td>-93</td> <td>-95</td>` (no lower bounds), and the cell for n = 72 is

```
<td>89-90</td>
```

with the note

```
We have 89 ≤ A(72,14,8) ≤ 90, where the lower bound follows by deleting the points of one line from AG(2,9), and removing a point from the eight lines parallel to it.
```

Appending four zero coordinates to the 89-word A(72,14,8) code keeps the weight and the distances, so the table gives A(76,14,8) >= 89: this package compares against **89**. The page hosts no file for the 89-word code; how-we-built-it/ag29_start.py builds an 89-word code for n = 76 from the same plane (how-we-built-it/COMMANDS.md).
