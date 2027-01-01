# The record we beat: A(25,6,11)

Fetched with one plain curl request (curl's default User-Agent). Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2027-01-01T12:14:45Z |
| HTTP status | 200 |
| Date header | Fri, 01 Jan 2027 12:14:46 GMT |
| Last-Modified header | Tue, 29 Dec 2026 18:43:25 GMT |
| ETag header | "20dd9-663ca2a60bd9b" |
| Content-Length header | 134617 |
| sha256 of the fetched page | cef981d8ded2d2444e625c9f0a1cbc010db4782a8d43f75e1d7debe6ba07cd55 |

## Extracted cell

Section "Bounds on A(n,6,w)", row n = 25, column w = 11 (the table lists w <= n/2; the mirror cell A(25,6,14) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d6/a25.6.11.8867H">8867</a><sup>Mea</sup>-24630</td>
```

Lower bound **8867** (label Mea; the page's entry for that label begins "Mea: Benjamin Meadows,"), upper bound **24630** (no label). The 8905-word code of this package exceeds the lower bound by 38 words.

## The table's code for the cell

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8867H |
| fetched (UTC) | 2027-01-01T12:14:59Z |
| HTTP status | 200 |
| Last-Modified header | Mon, 28 Dec 2026 08:17:39 GMT |
| Content-Length header | 70945 |
| sha256 | 7505f1ffa6509c4371baf8af9e1627a1e51295b4225e776fb3a0a7b6c4650708 |

Read as 25-digit binary expansions of its hexadecimal numbers, it is word for word the 8867-word code of pull request #1567 of this repository (object sha256 a63cb391d77a928f7c4f16acac1d08cb2a540c4bb80319ce649b5c1aa5ff4c79), the same contributor's code. The object of this package shares 7638 of its 8905 words with it (22 with the coordinates reversed).

## Other claims on this cell

Read through the GitHub API at 2027-01-01T12:16:37Z:

- Pull request #1624, "[claim] constant-weight-codes: A(25,6,11) >= 8894 (table 8847)", by Masoud Alipour (masoud-al), opened 2026-12-28T06:31:39Z, open (draft, not merged). Its credits state that its seed is his 8892-word code of pull request #1612, "derived from Benjamin Meadows's code in PR #1567". The object of this package shares 7627 words with its 8894-word code (hexadecimal words read most significant bit first, bit 24 = coordinate 0).
- Pull request #1612, "[claim] constant-weight-codes: A(25,6,11) >= 8892 (table 8847)", by Masoud Alipour (masoud-al), opened 2026-12-27T02:13:18Z, closed without merging 2026-12-28T19:57:25Z. The object shares 7627 words with its code.
- Pull request #1567, "[claim] constant-weight-codes: A(25,6,11) >= 8867 (table 8817)", by Benjamin Meadows, opened 2026-12-24T13:56:38Z, open (draft, not merged). This claim supersedes it.
- Pull request #1545 (8847, Benjamin Meadows), closed 2026-12-24T13:57:13Z; #1371 (8761, Denys Piven), closed 2026-12-26T13:05:10Z; #567 (8734, DrZuzzjen), closed 2026-12-28T04:09:30Z; #437 (8720, calgulbenkian), closed 2026-11-03T22:49:25Z.
- TROPHY_CASE.md on the main branch (commit f74d96a764569e8c1b6c59984784c593bca07cc4) lists A(25,6,11) >= 8718.
- Searches of pull requests and issues for "A(25,6,11)", "25,6,11", "25-6-11" and "8905" found no other claim on this cell and no claim of 8905 or more.
