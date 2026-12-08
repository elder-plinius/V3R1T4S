# The record we beat: A(28,8,11)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-08T02:56:59Z |
| HTTP status | 200 |
| Date header | Tue, 08 Dec 2026 02:57:00 GMT |
| Last-Modified header | Mon, 07 Dec 2026 21:39:50 GMT |
| ETag header | "202d1-6621210caa598" |
| Content-Length header | 131793 |
| sha256 of the fetched page | 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596 |

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 28, column w = 11 (the table lists w <= n/2; the mirror cell A(28,8,17) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/a28.8.11.3832H">3832</a><sup>Cha</sup>-11896<sup>KT</sup></td>
```

Lower bound **3832** (label Cha: Jiang Chang; under that label the page lists "Several upper and lower bounds, including A(64,10,6) = 128, email 2026-11-10."), upper bound **11896** (label KT: Hyun Kwang Kim and Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467). The page hosts the 3832-word code as cwc/d8/a28.8.11.3832H.

## The start code

The page's note on this region of the d = 8 table:

```
Some of the above ugly codes were obtained by polishing a nice group code. For example, A(28,8,8) ≥ <a href="cwc/d8/i28.8">1029</a><sup>g</sup> yielded the entries for (n,w)=(28,8), and 27 ≤ n ≤ 32, w = 7. and A(28,8,9) ≥ <a href="cwc/d8/i28.9">1303</a><sup>g</sup> yielded the entries for (n,w)=(28,9), (27,9), and A(28,8,11) ≥ <a href="cwc/d8/i28.11">2688</a><sup>g</sup> yielded the entries for (n,w)=(28,11), (27,11).
```

Label g is defined on the page as "code with specified group of automorphisms"; the page names no person for this code. The file (orbit format: two generators and one representative word) was fetched once:

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d8/i28.11 |
| fetched (UTC) | 2026-12-08T02:57:16Z |
| HTTP status | 200 |
| Date header | Tue, 08 Dec 2026 02:57:16 GMT |
| Last-Modified header | Mon, 19 Apr 2010 00:40:13 GMT |
| Content-Length header | 199 |
| sha256 | 0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9 |

how-we-built-it/orbit_rows.py expands it to 2688 words (sha256 of the expanded, sorted rows: a7c7c28c919f3a56b5f850e6e51844c76bc96eca65d73b506b1ffc39b8a89540). Neither file is copied into this package; how-we-built-it/rebuild.sh downloads the start file and checks both hashes.

## The table's 3832-word code

Fetched once, for comparison only (not used by the rebuild):

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d8/a28.8.11.3832H |
| fetched (UTC) | 2026-12-08T02:57:15Z |
| HTTP status | 200 |
| Date header | Tue, 08 Dec 2026 02:57:15 GMT |
| Last-Modified header | Tue, 10 Nov 2026 12:58:39 GMT |
| Content-Length header | 30665 |
| sha256 | fd0a1aa4d38c3c609df058d68968f9f61dd52a6df8a14aee3052424660fdf741 |

Written with each word reversed (the binary expansion of each hexadecimal line, padded on the left to 28 digits, read from the last digit to the first), it contains all 2688 rows of i28.11 as expanded by how-we-built-it/orbit_rows.py and 1144 other words, and it shares 2735 words with the object of this package (those 2688 and 47 others). No weight-11 word can be added to it (every weight-11 word is at distance below 8 from one of its words).
