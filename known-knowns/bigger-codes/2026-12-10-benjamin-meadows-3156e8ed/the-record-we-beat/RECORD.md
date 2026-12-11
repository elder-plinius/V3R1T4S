# The record we beat: A(26,6,11)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-10T11:36:31Z |
| HTTP status | 200 |
| Date header | Thu, 10 Dec 2026 11:36:32 GMT |
| Last-Modified header | Tue, 08 Dec 2026 21:24:43 GMT |
| ETag header | "203e2-66225f8902585" |
| Content-Length header | 132066 |
| sha256 of the fetched page | de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 |

Second reading, 2026-12-11: fetched 2026-12-11T00:00:15Z, HTTP status 200, Date Fri, 11 Dec 2026 00:00:16 GMT, Last-Modified Thu, 10 Dec 2026 23:38:19 GMT, ETag "20533-66250120aec83", Content-Length 132403, sha256 of the fetched page 7e9fc215b1c50038a7668db07aae3e9c1f8dcf7dd892a590f0a5687834ac07e1. The cell then reads `<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`: lower bound 12724 (label Ali; the page's entry reads "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."), upper bound 42017 (label Mo). The hosted code https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12724H (fetched 2026-12-11T00:00:28Z, HTTP status 200, Last-Modified Thu, 10 Dec 2026 15:34:08 GMT, Content-Length 101801, sha256 b83cad4c7b8a7cdad209ec93268bd359405c6dbec39a5f38fed4718fde0ad59b) has 12724 words of length 26 and weight 11; the object shares 9112 of its words with it (after the same hexadecimal-to-row conversion as seed_to_rows.py). The 12726-word code of this package exceeds the cell by 2 words.

## Extracted cell (first reading, 2026-12-10)

Section "Bounds on A(n,6,w)", row n = 26, column w = 11 (the table lists w <= n/2; the mirror cell A(26,6,15) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d6/a26.6.11.12504H">12504</a><sup>Mea</sup>-42017<sup>Mo</sup></td>
```

Lower bound **12504** (label Mea; the page's entry for that label reads "Mea: Benjamin Meadows, A(30,12,9) ≥ 45 and much more (emails, 2026-11-26,27,28, 2026-12-01)."; the 12504-word code is an earlier code by the same contributor), upper bound **42017** (label Mo: B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195).

## The start code of stage 1 (the code hosted for this cell until 2026-12-10)

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.12504H |
| fetched (UTC) | 2026-12-10T11:36:33Z |
| HTTP status | 200 |
| Date header | Thu, 10 Dec 2026 11:36:33 GMT |
| Last-Modified header | Tue, 01 Dec 2026 17:14:12 GMT |
| Content-Length header | 100041 |
| sha256 | 3a9312aa5b12d8832138426106228cb024a0afed53efd3dd1e1e4a6eef58c130 |

how-we-built-it/seed_to_rows.py converts it to 12504 rows of 0/1 in the file's order (sha256 of the rows: 0fa179065ba2c50bf5c9d05dc8c9fbfcb091adbe322ee491ec30e86a1241d462). It is not copied into this package. The object shares 10157 of its 12726 words with it.

## Other claims on the same cell in this repository

Read through the GitHub API at 2026-12-10T11:36:41Z:

- Pull request #1396, "[claim] constant-weight-codes: A(26,6,11) >= 12724", by masoud-al, opened 2026-12-09T09:13:53Z, open (draft, not merged). 12724 words, not in the table at the first reading; at the second reading the table's lower bound is 12724 (label Ali: Masoud Alipour). The object here has 12726 words, 2 more.
- Pull request #1384, "[claim] constant-weight-codes: A(26,6,11) >= 12723 (table 12504; PR #1364 12544)", by Denys Piven, opened 2026-12-08T07:19:09Z, closed 2026-12-10T08:53:49Z with the comment "Superseded by #1396 (a larger code for the same cell)."
- Pull request #1364, "[claim] constant-weight-codes: A(26,6,11) >= 12544 (table 12504)", by Denys Piven, opened 2026-12-07T20:39:27Z, closed 2026-12-10T08:53:46Z with the same comment.
