# The record we beat: A(26,8,12)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-18T17:33:23Z |
| HTTP status | 200 |
| Date header | Fri, 18 Dec 2026 17:33:24 GMT |
| Last-Modified header | Fri, 18 Dec 2026 15:22:49 GMT |
| ETag header | "20a73-662ea14b47885" |
| Content-Length header | 133747 |
| sha256 of the fetched page | e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2 |

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 26, column w = 12 (the table lists w <= n/2; the mirror cell A(26,8,14) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/a26.8.12.3108H">3108</a><sup>Šim</sup>-6741<sup>S</sup></td>
```

Lower bound **3108** (label Šim; the page's entry for that label reads "Šim: Filip Šimerda, emails 2026-12-06, shows A(24,10,9) ≥ 60, and email 2026-12-07 with 7 new codes."), upper bound **6741** (label S: Alexander Schrijver, New code upper bounds from the Terwilliger algebra and semidefinite programming, IEEE Trans. Inform. Theory 51 (2005) 2859-2866). The 3140-word code of this package exceeds the lower bound by 32 words.

## Codes named in this package (none is copied into it)

| code | URL | fetched (UTC) | HTTP status | Last-Modified | Content-Length | sha256 | words shared with the object (as written; with the hosted file's coordinates reversed) |
|---|---|---|---|---|---|---|---|
| 3108 words, Filip Šimerda (label Šim), hexadecimal rows | https://aeb.win.tue.nl/codes/cwc/d8/a26.8.12.3108H | 2026-12-18T17:33:25Z | 200 | Mon, 07 Dec 2026 08:51:57 GMT | 24873 | b83c891fd8e019615f76063d587ae8a21739efecf1ada472f78137176db67ece | 2643; 0 |

Hexadecimal rows are read as 26-digit binary rows (each number's binary expansion, padded on the left to 26 digits). The start file of the search for this code (`../inputs/starts/table-cw-26-8-12-3108.txt` in how-we-built-it/COMMANDS.md, sha256 365f7616c4602570c7c2df738f09c566239ad87c3a474e7b402d9c116ef6cc57) is the hosted 3108H file with each hexadecimal number written as its 26-digit binary expansion, in the same order; this conversion of the hosted file reproduces that start file byte for byte.

The included start code how-we-built-it/start-3139words.txt (3139 words, our own) shares 2997 words with the object and 2651 with the hosted code (0 with its coordinates reversed).

## Other claims and public codes for the same cell

No pull request names this cell or its mirror cell A(26,8,14): a search of the repository's pull requests and issues for "A(26,8,12)", "A(26,8,14)" and "26,8,12" returned none, and none of the 140 pull requests whose title contains "constant-weight" names either cell. On the main branch (commit f74d96a764569e8c1b6c59984784c593bca07cc4) TROPHY_CASE.md has no row for A(26,8,12) or A(26,8,14).

Echols (arXiv:2608.13906) and Lysenstøen (arXiv:2607.19550) list no value for A(26,8,12) or A(26,8,14). No code for this cell was found in the public repositories https://github.com/DenysPiven/constant-weight-codes, https://github.com/thibaud360/constant-weight-codes, https://github.com/RafaTyro/Constant-weight-code-records or https://github.com/masoud-al/constant-weight-codes (file lists read through the GitHub API), and a Zenodo search for the cell returned no record (read 2026-12-18T17:33:26Z).
