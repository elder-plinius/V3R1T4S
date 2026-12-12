# The record we beat: A(26,6,11)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-12T21:58:55Z |
| HTTP status | 200 |
| Date header | Sat, 12 Dec 2026 21:58:55 GMT |
| Last-Modified header | Sat, 12 Dec 2026 21:11:27 GMT |
| ETag header | "20752-66276407d33ac" |
| Content-Length header | 132946 |
| sha256 of the fetched page | 5ba1198dcdb518589100468901ef2d3322675a19f36bb7e704495fdf4e1f63b2 |

## Extracted cell

Section "Bounds on A(n,6,w)", row n = 26, column w = 11 (the table lists w <= n/2; the mirror cell A(26,6,15) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>
```

Lower bound **12724** (label Ali; the page's entry for that label reads "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."), upper bound **42017** (label Mo: B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195). The 12728-word code of this package exceeds the lower bound by 4 words.

The hosted code https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H (fetched 2026-12-12T14:22:42Z, HTTP status 200, Last-Modified Thu, 10 Dec 2026 15:34:08 GMT, Content-Length 101801, sha256 b83cad4c7b8a7cdad209ec93268bd359405c6dbec39a5f38fed4718fde0ad59b) has 12724 words of length 26 and weight 11; the object shares 9097 of its words with it (after the same hexadecimal-to-row conversion as how-we-built-it/seed_to_rows.py). It is not copied into this package.

Earlier readings: at 2026-12-12T14:21:09Z (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT, sha256 of the page 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb) the cell read the same. At 2026-12-10T11:36:31Z (Last-Modified Tue, 08 Dec 2026 21:24:43 GMT, sha256 of the page de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973) the cell read `<td><a href="cwc/d6/a26.6.11.12504H">12504</a><sup>Mea</sup>-42017<sup>Mo</sup></td>`: lower bound 12504 (label Mea, Benjamin Meadows; the start code of stage 1 below).

## The start code of stage 1 (the code hosted for this cell until 2026-12-10)

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H |
| fetched (UTC) | 2026-12-12T14:22:42Z |
| HTTP status | 200 |
| Date header | Sat, 12 Dec 2026 14:22:42 GMT |
| Last-Modified header | Tue, 01 Dec 2026 17:14:12 GMT |
| Content-Length header | 100041 |
| sha256 | 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130 |

how-we-built-it/seed_to_rows.py converts it to 12504 rows of 0/1 in the file's order (sha256 of the rows: 0fa179065ba2c50bf5c9d05dc8c9fbfcb091adbe322ee491ec30e86a1241d462). It is not copied into this package. The object shares 10134 of its 12728 words with it.

## Other claims on the same cell in this repository

Read through the GitHub API at 2026-12-12T21:59:23Z:

- Pull request #1439, "[claim] constant-weight-codes: A(26,6,11) >= 12727 (table 12724)", by Denys Piven, opened 2026-12-12T11:11:56Z, open (draft, not merged). 12727 words. The object here has 12728 words, 1 more, and shares 9043 words with it (after writing both in the same coordinate order; 25 as the two files are written).
- Pull request #1425, "[claim] constant-weight-codes: A(26,6,11) >= 12726 (table 12724)", by Benjamin Meadows, opened 2026-12-11T00:09:24Z, open (draft, not merged). 12726 words: the output of the same stage-3 run at round 9751 (how-we-built-it/COMMANDS.md). The object here has 12728 words, 2 more, and shares 12510 words with it.
- Pull request #1396, "[claim] constant-weight-codes: A(26,6,11) >= 12724", by masoud-al, opened 2026-12-09T09:13:53Z, open (draft, not merged). 12724 words, the same words as the table's hosted 12724-word code. The object here has 12728 words, 4 more.
- Pull requests #1364 (12544 words) and #1384 (12723 words), by Denys Piven, were closed on 2026-12-10 with the comment "Superseded by #1396 (a larger code for the same cell)."
