# The record we beat: N(3,11,3)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| fetched (UTC) | 2026-12-01T03:17:43Z |
| HTTP status | 200 |
| Date header | Tue, 01 Dec 2026 03:17:44 GMT |
| Last-Modified header | Thu, 26 Nov 2026 21:32:30 GMT |
| ETag header | "cb11-66134ae426095" |
| Content-Length header | 51985 |
| sha256 of the fetched page | 652d59273303e54edef4915dd5dbb076b42bfc3f66a3bc9057d49d2bbd4c03d4 |

## Extracted cell

Section on minimum distance d = 3, the table with rows m (binary places) and columns n (ternary places) for n = 8 to 14; row m = 3, column n = 11. The cell as it appears in the page source:

```
<td>40095-52488</td><!--Codigo-->
```

Lower bound **40095**, upper bound **52488**.

## The note on the page for this bound

```
The bounds N(8,6,3) ≥ 6912, N(7,7,3) ≥ 10368, N(6,8,3) ≥ 15552, N(5,9,3) ≥ 23328, N(4,10,3) ≥ 34992, N(3,11,3) ≥ 40095 were <a href="http://www.free1x2.com/foros/viewtopic.php?t=27028&start=556">announced</a> by <tt>Código</tt>. All follow from the last two. No explicit construction was given.
```

## The HTML comment in the page source that follows this note (not shown on the rendered page), the part for N(3,11,3)

```
11T03D_D3_40095

Matriz de triples:
11000
10100
01100
21100
12100
11200 

(that is: 55 cosets of a 3^6 code given by the above)
```

40095 = 55 * 729. The package's code uses 56 cosets of the 729-word code given by this matrix (how-we-built-it/COMMANDS.md).
