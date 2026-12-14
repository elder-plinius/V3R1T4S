# The record we beat: A(27,8,12)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-13T17:27:27Z |
| HTTP status | 200 |
| Date header | Sun, 13 Dec 2026 17:27:27 GMT |
| Last-Modified header | Sun, 13 Dec 2026 14:23:30 GMT |
| ETag header | "20886-66284ab575c03" |
| Content-Length header | 133254 |
| sha256 of the fetched page | 1f16bb0927fb35e38885001b5ba8d3ef767f827117ba8cc58cc5834083bb6876 |

An earlier reading, at 2026-12-13T04:50:04Z (Last-Modified Sat, 12 Dec 2026 21:11:27 GMT, sha256 of the page 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2), showed the same cell.

## Extracted cell

Section "Bounds on A(n,8,w)", row n = 27, column w = 12 (the table lists w <= n/2; the mirror cell A(27,8,15) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d8/a27.8.12.3399H">3399</a><sup>Fra</sup>-10460<sup>KT</sup></td>
```

Lower bound **3399** (label Fra; the page's entry for that label reads "Fra: Thibaud Francony, email 2026-12-07, with 4 new codes."), upper bound **10460** (label KT: Hyun Kwang Kim and Phan Thanh Toan, Improved Semidefinite Programming Bound on Sizes of Codes, arXiv:1212.3467). The 3401-word code of this package exceeds the lower bound by 2 words.

The hosted code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3399H (fetched 2026-12-13T04:54:18Z, HTTP status 200, Last-Modified Tue, 08 Dec 2026 16:09:30 GMT, Content-Length 95172, sha256 c28284644ef5b64a914b064ab62e77e257a30db4b307e00c20eae3bfbd4c86f9) has 3399 words of length 27 and weight 12, written as 0/1 rows; the object shares 6 of its words with it as the two files are written (3 with the coordinates of the hosted file reversed). It is not copied into this package.

## The start code of run 1 (hosted for the cell itself)

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3387H |
| fetched (UTC) | 2026-12-13T04:54:19Z |
| HTTP status | 200 |
| Date header | Sun, 13 Dec 2026 04:54:20 GMT |
| Last-Modified header | Fri, 27 Nov 2026 22:15:29 GMT |
| Content-Length header | 27105 |
| sha256 | 8e2143cfad6800d60bca19756fa8c05f7a2287ee0efdcec4f94a009e446988fe |

A code by the same contributor (hexadecimal words), built by the same search from the 3374-word code https://aeb.win.tue.nl/codes/cwc/d8/a27.8.12.3374H (label Di: Kerem Dilker; pull request #1262), which it shares 2699 words with; the object shares 2611 words with the 3374-word code (fetched 2026-12-13, sha256 91aff7ff2e09ed7449bd464412f5ceba1e37e02d5d2f08fc46ee89d835baf7a6). It is not copied into this package. Read as 27-digit binary rows (each hexadecimal number's binary expansion, padded on the left to 27 digits), it shares 3038 words with the object.

## Other claims on the same cell in this repository

Read through the GitHub API (all pull requests, open and closed) at 2026-12-13T17:27:55Z:

- Pull request #1347, "[claim] constant-weight-codes: A(27,8,12) >= 3400 (table 3393)", by Benjamin Meadows, opened 2026-12-04T15:06:09Z, merged 2026-12-13T13:32:50Z (merge commit 3885b25744c5a72f69606f1dd6b3ec8cdf2a2e94; folder known-knowns/bigger-codes/2026-12-03-benjamin-meadows-ffb0a04d). 3400 words, the best value known for this cell: the output of run 13 of the same chain, included here as how-we-built-it/start-3400words.txt. The object here has 3401 words, 1 more, and shares 3361 words with it.
- Pull request #1281, "[claim] constant-weight-codes: A(27,8,12) >= 3393 (table 3387)", by Benjamin Meadows, opened 2026-11-28, closed 2026-12-03, not merged.
- Pull request #1262, "[claim] constant-weight-codes: A(27,8,12) >= 3387 (table 3374)", by Benjamin Meadows, opened 2026-11-27, closed 2026-11-28, not merged.

No other pull request title names this cell, a GitHub search of the repository's pull requests for "A(27,8,12)" and for "A(27,8,15)" returned only these three, and on the main branch (commit e9776400e4a170d5b4f4770c29825860525dff38) the only files under known-knowns/ or in TROPHY_CASE.md that name the cell are those of the merged folder of #1347.
