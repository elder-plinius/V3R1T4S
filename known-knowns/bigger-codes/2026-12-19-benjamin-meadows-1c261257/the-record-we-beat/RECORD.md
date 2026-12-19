# The record we beat: A(26,6,11)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-19T20:43:09Z |
| HTTP status | 200 |
| Date header | Sat, 19 Dec 2026 20:43:12 GMT |
| Last-Modified header | Sat, 19 Dec 2026 14:10:04 GMT |
| ETag header | "20a8f-662fd2e65c301" |
| Content-Length header | 133775 |
| sha256 of the fetched page | b8be30a89af2dc1690d91407935b800d234400475881efe62bf1b2f3a9dae07d |

## Extracted cell

Section "Bounds on A(n,6,w)", row n = 26, column w = 11 (the table lists w <= n/2; the mirror cell A(26,6,15) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```

Lower bound **12724** (label Ali; the page's entry for that label reads "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."), upper bound **42017** (label Mo: B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195). The 12750-word code of this package exceeds the lower bound by 26 words, and the 12741-word code of pull request #1460, merged on 2026-12-16 and the previous best for this cell in the repository, by 9 words.

The hosted code https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H (fetched 2026-12-19T05:09:13Z, HTTP status 200, Last-Modified Thu, 10 Dec 2026 15:34:08 GMT, Content-Length 101801, sha256 b83cad4c7b8a7cdad209ec93268bd359405c6dbec39a5f38fed4718fde0ad59b) has 12724 words of length 26 and weight 11; the object shares 9032 of its words with it (each hexadecimal number written as its 26-digit binary expansion, padded on the left). It is not copied into this package.

Earlier reading: At 2026-12-19T05:01:51Z (Last-Modified Fri, 18 Dec 2026 15:22:49 GMT, sha256 of the page e7450c8398f353d85f226b2d157167e0a1e7eb29542253a388bb5b9e9d1bdfe2) the cell read the same.

## The ancestry of the start code

The start code of this package is the 12741-word object of pull request #1460 (how-we-built-it/start-12741words.txt, sha256 5c2342dce5c2c8fb86db41ae6841d574fef65822d316d875609031ca835bd207); the object shares 12220 of its 12750 words with it. That code was built by the six stages described in the package of #1460 from the 12504-word code the table hosted for this cell until 2026-12-10:

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H |
| fetched (UTC) | 2026-12-19T05:09:15Z |
| HTTP status | 200 |
| Last-Modified header | Tue, 01 Dec 2026 17:14:12 GMT |
| Content-Length header | 100041 |
| sha256 | 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130 |

It has 12504 words (label Mea, Benjamin Meadows; pull request #1316). It is not copied into this package. The object shares 9961 of its words with it.

That 12504-word code was built (pull request #1316) from the 8733-word A(25,6,11) code credited to Jiang Chang (label Cha; arXiv:2611.00173), https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8733H (sha256 4aff8c8ef9841f73faef082760a36f3949cb9eda5291461d525eccce506a6e37 when fetched on 2026-12-13; on 2026-12-19 that URL answered HTTP status 404, and the table's value for A(25,6,11) is 8761, label Piv), lengthened by appending a 0 coordinate to every word. The object shares 8390 of its words with that lengthened code. It is not copied into this package.

## Other claims on the same cell in this repository

Read through the GitHub API at 2026-12-19T20:43:12Z:

- Pull request #1460, "[claim] constant-weight-codes: A(26,6,11) >= 12741 (table 12724)", by Benjamin Meadows, opened 2026-12-14T05:19:03Z, merged on 2026-12-16T13:06:03Z; the previous best for this cell in the repository. 12741 words: the output of stage 6, the start of stage 7 here. The object has 9 more words and shares 12220 words with it.
- Pull request #1448 (12729 words), by Benjamin Meadows, opened 2026-12-13T17:26:43Z, closed on 2026-12-14T05:19:06Z without merging, superseded by #1460. The object shares 11913 words with it.
- Pull request #1445 (12728 words), by Benjamin Meadows, opened 2026-12-12T22:18:58Z, closed on 2026-12-13T17:26:56Z without merging, superseded by #1448. The object shares 11819 words with it.
- Pull request #1439 (12727 words), by Denys Piven, opened 2026-12-12T11:11:56Z, closed on 2026-12-17T23:33:44Z without merging, with the comment "Closing: superseded by #1460 (A(26,6,11) >= 12741).". The object shares 8982 words with it (after writing both in the same coordinate order; 26 as the two files are written).
- Pull request #1425 (12726 words), by Benjamin Meadows, opened 2026-12-11T00:09:24Z, merged on 2026-12-14T13:41:56Z. The object shares 11812 words with it.
- Pull request #1396 (12724 words, the same words as the table's hosted 12724-word code), by masoud-al, opened 2026-12-09T09:13:53Z, open (draft: true, not merged) as of 2026-12-19T20:43:12Z. The object shares 9032 words with it.
- TROPHY_CASE.md (main branch) row 12: A(26,6,11) >= 12222, file known-knowns/bigger-codes/codes/A26_6_11_12222.txt.
- Pull requests #1364 (12544 words) and #1384 (12723 words), by Denys Piven, closed on 2026-12-10 without merging; #1276 (12335 words) and #1316 (12504 words), by Benjamin Meadows, closed without merging.
