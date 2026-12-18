# The record we beat: A(27,8,12)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-15T01:16:25Z |
| HTTP status | 200 |
| Date header | Tue, 15 Dec 2026 01:16:28 GMT |
| Last-Modified header | Sun, 13 Dec 2026 21:22:48 GMT |
| ETag header | "208ee-6628a86df06be" |
| Content-Length header | 133358 |
| sha256 of the fetched page | 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d |

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 27, column w = 12 (the table lists w <= n/2; the mirror cell A(27,8,15) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>
```

Lower bound **3399** (label Fra; the page's entry for that label reads "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."), upper bound **10460** (label KT: Hyun Kwang Kim and Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467). The 3425-word code of this package exceeds the lower bound by 26 words.

## Codes named in this package (none is copied into it)

| code | URL | fetched (UTC) | HTTP status | Last-Modified | Content-Length | sha256 | words shared with the object (as written; with the hosted file's coordinates reversed) |
|---|---|---|---|---|---|---|---|
| 3399 words, Thibaud Francony (label Fra), 0/1 rows | https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3399H | 2026-12-13T04:54:18Z | 200 | Tue, 08 Dec 2026 16:09:30 GMT | 95172 | c28284644ef5b64a914b064ab62e77e257a30db4b307e00c20eae3bfbd4c86f9 | 6; 3 |
| 3387 words, Benjamin Meadows (built from the 3374-word code), hexadecimal rows | https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H | 2026-12-13T04:54:19Z | 200 | Fri, 27 Nov 2026 22:15:29 GMT | 27105 | 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe | 2726; 5 |
| 3374 words, Kerem Dilker (label Di), hexadecimal rows | https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3374H | 2026-12-13T06:10:59Z | 200 | Thu, 26 Nov 2026 20:15:24 GMT | 27001 | 91aff7ff2e09ed7449bd464412f5ceba1e37e02d5d2f08fc46ee89d835baf7a6 | 2417; 3 |

Hexadecimal rows are read as 27-digit binary rows (each number's binary expansion, padded on the left to 27 digits), as the previous packages for this cell read them. All three URLs still answered HTTP 200 with the same lengths on 2026-12-15. The 3399-word start file of the search (how-we-built-it/COMMANDS.md) is the hosted 3399H file byte for byte (same sha256).

The included start code how-we-built-it/start-3424words.txt (3424 words, our own) shares 3297 words with the object, 2798 with the 3401-word code of pull request #1449, 2718 with the hosted 3387-word code, 2432 with the 3374-word code and 8 with the 3399-word code.

## Other claims on the same cell in this repository

Read through the GitHub API (all pull requests, open and closed) at 2026-12-15T01:16:34Z:

- Pull request #1449, "[claim] constant-weight-codes: A(27,8,12) >= 3401 (table 3399)", by Benjamin Meadows, opened 2026-12-13T19:36:01Z, merged 2026-12-14T16:46:16Z (merge commit 03b515a25ab2c837a465f6388ff1ed19ca7b5ba3; folder known-knowns/bigger-codes/2026-12-13-benjamin-meadows-f487ad89). 3401 words, the best value known for this cell, and the start of the first round of the search that produced this code (byte for byte its object, sha256 f487ad89...). The object here has 3425 words, 24 more, and shares 2810 words with it.
- Pull request #1347, "[claim] constant-weight-codes: A(27,8,12) >= 3400 (table 3393)", by Benjamin Meadows, opened 2026-12-04T15:06:09Z, merged 2026-12-13T13:32:50Z (merge commit 3885b25744c5a72f69606f1dd6b3ec8cdf2a2e94; folder known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d). 3400 words; its words were candidates in one stage of the search. The object shares 2809 words with it.
- Pull request #1281, "[claim] constant-weight-codes: A(27,8,12) >= 3393 (table 3387)", by Benjamin Meadows, opened 2026-11-28, closed 2026-12-03, not merged.
- Pull request #1262, "[claim] constant-weight-codes: A(27,8,12) >= 3387 (table 3374)", by Benjamin Meadows, opened 2026-11-27, closed 2026-11-28, not merged.

No other pull request title names this cell; a GitHub search of the repository's pull requests for "A(27,8,12)" and for "A(27,8,15)" returned only these four (2026-12-15T01:16:55Z). On the main branch (commit 80cd7939aef9d1c6dea8e2b8b13c0db9b485ee60) the only files under known-knowns/ or in TROPHY_CASE.md that name the cell are those of the merged folders of #1347 and #1449.
