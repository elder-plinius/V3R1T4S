# The record we beat: A(27,8,13)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-22T13:45:03Z |
| HTTP status | 200 |
| Date header | Tue, 22 Dec 2026 13:45:04 GMT |
| Last-Modified header | Mon, 21 Dec 2026 20:43:07 GMT |
| ETag header | "20ab5-6632ae7bd20d4" |
| Content-Length header | 133813 |
| sha256 of the fetched page | c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf |

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 27, column w = 13 (the table lists w <= n/2; the mirror cell A(27,8,14) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/i27.13">4094</a><sup>Nu</sup>-11897<sup>KKT</sup></td>
```

Lower bound **4094** (label Nu; the page's entry for that label reads "Nu: Kari J. Nurmela, Markku K. Kaikkonen & Patric R. J. Östergård, New constant weight codes from linear permutation groups, IEEE Trans. Info. Theory 43 (1997) 1623-1630, show ..." and lists, among others, "A(26,8,13) ≥ 3588, A(27,8,13) ≥ 4094"), upper bound **11897** (label KKT: Byung Gyun Kang, Hyun Kwang Kim and Phan Thanh Toan, Improved linear programming bounds on sizes of constant-weight codes, arXiv:1108.5104). The 4128-word code of this package exceeds the lower bound by 34 words.

## Codes named in this package (none is copied into it)

| code | URL | fetched (UTC) | HTTP status | Last-Modified | Content-Length | sha256 | words shared with the object |
|---|---|---|---|---|---|---|---|
| 4094 words, Nurmela, Kaikkonen and Östergård (label Nu): three permutations and six orbit representatives | https://aeb.win.tue.nl/codes/cwc/d8/i27.13 | 2026-12-22T13:45:05Z | 200 | Sun, 21 Mar 2010 11:49:01 GMT | 450 | e7874f59a1c28f9f74ba68d7301c13a3dace2f3b5cdb8ea75902930265c1560e | 3459 |

The hosted file lists three permutations of the points 0 to 26 in cycle notation (generating a group that fixes the points 24, 25 and 26), then six rows of 27 characters 0/1 between two `..` lines. Reading character j of a row as point 26 - j, the orbits of the six rows under the group are 4094 words of weight 13 with minimum distance 8; read the other way round (character j as point j) the orbits hold 36432 words and do not form such a code. Written back in the rows' character order, one word per line with a newline after each, sorted by the integer whose bit j is character j, the 4094 words make a file with sha256 de35bb5c2388978aecbab8e442f301fcc0b819b8df2eb37cc174e48b7db7706d (this can be checked from the hosted file alone). By the contributor's record, the search's start file `../inputs/starts/table-cw-27-8-13-4094.txt` (sha256 3fa012d2c1ae0e6c1dd5d1b34a465ab5cfe41124da8241a99dd8cd3e2f35e202, in how-we-built-it/logs/lineage.tsv; not in this package) holds exactly these 4094 words in another order; the contributor compared the two word sets. The included start code how-we-built-it/start-4126words.txt (4126 words, our own) shares 3951 words with the object and 3571 with the table's code.

## Other claims and public codes for the same cell

On the main branch (commit f74d96a764569e8c1b6c59984784c593bca07cc4) this repository has no entry for A(27,8,13) or A(27,8,14): TROPHY_CASE.md has no row for either, and a search of the repository's pull requests and issues for "A(27,8,13)", "A(27,8,14)", "27,8,13" and "27,8,14" returned nothing; none of the pull requests whose title contains "constant-weight" names either cell (read 2026-12-22T13:45:06Z).

Echols (arXiv:2608.13906) and Lysenstøen (arXiv:2607.19550) list no value for A(27,8,13) or A(27,8,14). No code for this cell was found in https://github.com/DenysPiven/constant-weight-codes (codes/d8), https://github.com/thibaud360/constant-weight-codes, https://github.com/RafaTyro/Constant-weight-code-records, https://github.com/verifyhash/coding-theory-records or https://github.com/masoud-al/constant-weight-codes (file lists read through the GitHub API), and a Zenodo search for "A(27,8,13)" returned no record.

## Values derived from neighbouring cells

From the table's hosted codes for the neighbouring cells (each read once, expanded as above when given by orbits): the words of the A(28,8,13) code https://aeb.win.tue.nl/codes/cwc/d8/i28.13 (6848 words) with a 0 at one coordinate, that coordinate removed, give an A(27,8,13) code of at most 3824 words (the largest over the 28 coordinates); the words of the A(28,8,14) code https://aeb.win.tue.nl/codes/cwc/d8/a28.8.14.6398H (6398 words) with a 1 at one coordinate give at most 3204 words of weight 13 (and with a 0, at most 3204 words of weight 14, the mirror cell). Appending a coordinate to the A(26,8,13) code (3588 words, label sb) or the A(26,8,12) code (3108 words, label Šim) gives 3588 or 3108 words. All are below the table's 4094.
