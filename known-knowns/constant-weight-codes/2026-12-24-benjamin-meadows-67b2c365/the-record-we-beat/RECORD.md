# The record we beat: A(25,6,9)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-24T03:42:36Z |
| HTTP status | 200 |
| Date header | Thu, 24 Dec 2026 03:42:35 GMT |
| Last-Modified header | Mon, 21 Dec 2026 20:43:07 GMT |
| ETag header | "20ab5-6632ae7bd20d4" |
| Content-Length header | 133813 |
| sha256 of the fetched page | c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf |

## Extracted cell

Section "Bounds on A(n,6,w)", row n = 25, column w = 9 (the table lists w <= n/2; the mirror cell A(25,6,16) is not listed separately). The cell as it appears in the page source:

```
<td><span class="nw"><a href="cwc/d6/a25.6.9.4260H">4260</a><sup>sb</sup></span>-12620</td>
```

Lower bound **4260** (label sb; the page's entry for that label reads "sb: shortened code (from code of length n+1 and weight w), using explicit inspection."), upper bound **12620** (no label). The 4308-word code of this package exceeds the lower bound by 48 words.

## The start code

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d6/a25.6.9.4260H |
| fetched (UTC) | 2026-12-24T03:42:39Z |
| HTTP status | 200 |
| Last-Modified header | Sun, 18 Apr 2010 16:21:55 GMT |
| Content-Length header | 34089 |
| sha256 | 549e4d560b2a0f45a8ef187345c8b1df699cc97712895ed98277ce0f41f7280f |

It has 4260 words of length 25 and weight 9 at minimum distance 6 (each hexadecimal number written as its 25-digit binary expansion, padded on the left). It is the start of the search (how-we-built-it/COMMANDS.md) and the only code from outside the search in its ancestry. The object shares 3826 of its 4308 words with it. The file carries no licence statement; it is not copied into this package, and how-we-built-it/rebuild.sh downloads it.

It is the shortening of the table's A(26,6,9) >= 5760 code, https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5760H (fetched 2026-12-23T08:31:56Z, HTTP status 200, Last-Modified Sun, 18 Apr 2010 16:18:02 GMT, sha256 47697f5b9adfb7da4225531499766738e0ff89a222e55e72504fd9880c85a457): its words with a 0 in the leading bit (2^25), that bit deleted, are exactly the hosted 4260 numbers, in the same order (how-we-built-it/shorten.py, how-we-built-it/logs/start-code-as-shortening.txt). Archived copies of the table on web.archive.org (2011-04-14, 2012-05-02, 2020-05-27) show the A(26,6,9) cell as `<td class="nw"><a href="cwc/d6/a26.6.9.5760H">5760</a>-16122</td>`: no label, light yellow background, which the page explains as "For n ≤ 28, the lower bounds first given here are shown with a light yellow background." Both codes are A. E. Brouwer's entries on his table.

## Shortenings of the neighbour codes

A code for A(26,6,9) gives an A(25,6,9) code by keeping the words with a 0 at one coordinate and deleting it; a code for A(26,6,10) gives one by keeping the words with a 1 at one coordinate and deleting it. The largest such shortening over all 26 coordinates, for every public code of these cells that was found:

| code | words | largest A(25,6,9) shortening |
|---|---|---|
| table A(26,6,9), https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5998H (label Piv, current) | 5998 | 4258 |
| table file https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5997H (earlier entry, label Gu) | 5997 | 4260 |
| table file https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5986H (earlier entry) | 5986 | 4256 |
| table file https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5761H (earlier entry) | 5761 | 4260 |
| table file https://aeb.win.tue.nl/codes/cwc/d6/a26.6.9.5760H (earlier entry, the parent of the cell's code) | 5760 | 4260 |
| pull request #1382 (Denys Piven), object/A-26-6-9-5998words.txt | 5998 | 4258 |
| pull request #352 (DrZuzzjen), object/A26_6_9_5997.txt | 5997 | 4260 |
| table A(26,6,10), https://aeb.win.tue.nl/codes/cwc/d6/a26.6.10.9025H (label Dz, current) | 9025 | 3477 |

None reaches 4308. The table's A(26,6,9) and A(26,6,10) entries were unchanged at the fetch above. Lengthening (appending a coordinate) the table's A(24,6,9) code (3080 words, label BHLÖ) or A(24,6,8) code (1925 words, label Mi) gives A(25,6,9) codes of at most those sizes.

## Other claims and codes for this cell

Read through the GitHub API at 2026-12-24T03:42:39Z:

- Searches of this repository's pull requests and issues for "A(25,6,9)", "A(25,6,16)", "25,6,9" and "25,6,16": only pull request #1546. Of the 150 pull requests with "constant-weight" in the title, none other than #1546 names A(25,6,9) or A(25,6,16).
- Pull request #1546, "[claim] constant-weight-codes: A(25,6,9) >= 4303 (table 4260)", by Benjamin Meadows, opened 2026-12-23T14:17:53Z, open (draft: true, not merged) as of 2026-12-24T03:42:39Z. Its 4303-word code is the state of stage 3 of this package at round 1357; the object shares 4050 words with it (3953 with its coordinates reversed). This claim supersedes it.
- Pull request #1382, "[claim] constant-weight-codes: A(26,6,9) >= 5998 (table 5997)", by Denys Piven, opened 2026-12-08T07:18:59Z, open (draft: true, not merged) as of 2026-12-24T03:42:39Z; pull request #352, "[claim] constant-weight-codes: A(26,6,9) >= 5997 (+11)", by DrZuzzjen, opened 2026-10-17T14:34:14Z, merged 2026-10-17T16:12:01Z. Their codes are for the neighbour cell; their shortenings are in the table above.
- TROPHY_CASE.md (main branch, commit f74d96a764569e8c1b6c59984784c593bca07cc4): no row for A(25,6,9) or A(25,6,16). The INDEX.csv files on the main branch: no row for either cell.
- https://github.com/DenysPiven/constant-weight-codes, folder codes/d6: no file for A(25,6,9) or A(25,6,16) (files for A(26,6,9) of 5997 and 5998 words).
- https://github.com/Musab-Banat/constant-weight-codes-records, folder codes: no file for A(25,6,9), A(25,6,16) or A(26,6,9).
