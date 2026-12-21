# The record we beat: N(3,11,7)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/23codes.html |
| fetched (UTC) | 2026-12-08T18:16:25Z |
| HTTP status | 200 |
| Date header | Tue, 08 Dec 2026 18:16:26 GMT |
| Last-Modified header | Tue, 08 Dec 2026 13:14:42 GMT |
| ETag header | "cb61-6621f2015b144" |
| Content-Length header | 52065 |
| sha256 of the fetched page | 846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7 |

## Extracted cell

Section "d = 7", the table with rows m (binary places) and columns n (ternary places), header row "m\n" (the section has one table, for all its columns); row m = 3, column n = 11. The cell as it appears in the page source:

```
<td>108-288</td>
```

Lower bound **108**, upper bound **288**.

## Notes on the page that name this cell or the bound it follows from

```
The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162.
```

```
The bound N(0,13,7) ≥ 162 follows by <a href="http://www.free1x2.com/foros/viewtopic.php?t=27028&start=692">explicit construction</a> (18 cosets of <1011100011122,0100011122111>) due to <tt>spaik</tt>, 2011-06-11.
```

## Earlier public value not in the table

| item | value |
|---|---|
| source | GitHub repository AlexOnGidhup/improved-code-bounds (https://github.com/AlexOnGidhup/improved-code-bounds), MIT licence |
| file | codes/packing/N_3_11_7__116.txt at commit 687d880785a8b7afec9ada093bcad49578f84ba7 (committed 2026-11-25T09:56:50Z); the same bytes at the repository head 249da34969 (2026-11-25T10:13:51Z) |
| URL | https://github.com/AlexOnGidhup/improved-code-bounds/blob/687d880785a8b7afec9ada093bcad49578f84ba7/codes/packing/N_3_11_7__116.txt |
| fetched (UTC) | 2026-12-11T00:06:52Z (GitHub contents API, raw) |
| sha256 | eeb12d9dfe3da4b770012e23ae38f550185ec4eeb9eed398a4f81c9b84797969 |
| our check | 116 distinct words, length 14, 0/1 in the first 3 places and 0/1/2 in the last 11, minimum Hamming distance 7 over all pairs |
| value | N(3,11,7) >= 116 |

The repository's README lists it as "N(3,11,7) | 108 (Brouwer's table, derived) | **116**". 126 exceeds 116 by 10 words. The novelty search in panel/novelty.md found no value at or above 126 for this cell.
