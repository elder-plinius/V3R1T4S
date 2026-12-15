# The record we beat: A(25,4,6)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-15T01:24:07Z |
| HTTP status | 200 |
| Date header | Tue, 15 Dec 2026 01:24:08 GMT |
| Last-Modified header | Sun, 13 Dec 2026 21:22:48 GMT |
| ETag header | "208ee-6628a86df06be" |
| Content-Length header | 133358 |
| sha256 of the fetched page | 0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d |

An earlier reading, at 2026-12-14T08:37:31Z, returned the same page (same Last-Modified and sha256).

## Extracted cell

Section "Bounds on A(n,4,w)", row n = 25, column w = 6 (the table lists w <= n/2; the mirror cell A(25,4,19) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d4/a25.4.6.7954H">7954</a><sup>Ali</sup></td>
```

Lower bound **7954** (label Ali; the page's entry for that label reads "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes."). No upper bound is printed in this cell (the d = 4 rows give lower bounds only); the Johnson bound is 8379 = floor(25/6 floor(24/5 floor(23/4 floor(22/3 floor(21/2))))). The 7956-word code of this package exceeds the lower bound by 2 words.

## Hosted codes used or compared

| code | URL | fetched (UTC) | HTTP | Last-Modified | Content-Length | sha256 | shared with the object |
|---|---|---|---|---|---|---|---|
| 7954 words (label Ali), start code | https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7954H | 2026-12-15T01:29:08Z | 200 | Thu, 10 Dec 2026 15:34:08 GMT | 63641 | 82ca0052cc8ec3c40e0c336989dbbafce120b6ae2a202621f8414d5f4000563f | 7504 |
| 7800 words (label Ad), the table's earlier code, start of our 7891-word code | https://aeb.win.tue.nl/codes/cwc/d4/a25.4.6.7800H | 2026-12-15T01:29:10Z | 200 | Mon, 09 Nov 2026 17:58:39 GMT | 62409 | b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e | 6477 |

Both files are hexadecimal rows after a line `$BASE=16`, read as 25-digit binary expansions. Neither is copied into this package; rebuild.sh downloads and decodes the 7954-word code.

## Other claims on the same cell in this repository

Read through the GitHub API at 2026-12-15T01:35:44Z:

- Pull request #1394, "[claim] constant-weight-codes: A(25,4,6) >= 7954", by masoud-al, opened 2026-12-09T09:12:58Z, open. Its object (sha256 14236bae699d4ee3dc860f9a96cdfe54b3e439aad054360d849486e91efb32ef, hexadecimal rows) has the same 7954 words as the table's hosted code; the object here shares 7504 words with it.
- Pull request #1375, "[claim] constant-weight-codes: A(25,4,6) >= 7951 (table 7800; PR #1348 7891)", by Denys Piven, opened 2026-12-08T07:18:24Z, closed 2026-12-10T08:53:51Z, not merged. 7951 words; the object here shares 6740 words with it as written, 7376 with its coordinate order reversed.
- Pull request #1348, "[claim] constant-weight-codes: A(25,4,6) >= 7891 (table 7800)", by Benjamin Meadows, opened 2026-12-04T15:06:14Z, merged 2026-12-05T13:15:12Z. 7891 words, included here as how-we-built-it/start-own-7891words.txt; the object here shares 6737 words with it.

A GitHub search of the repository's pull requests for "25,4,6" returned only these three cell claims (and the closed A(24,4,5) claim #1357), and searches for the numbers 7955, 7956, 7957 and 7960 found no claim on this cell.
