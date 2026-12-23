# The record we beat: A(26,6,11)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-23T10:01:21Z |
| HTTP status | 200 |
| Date header | Wed, 23 Dec 2026 10:01:21 GMT |
| Last-Modified header | Mon, 21 Dec 2026 20:43:07 GMT |
| ETag header | "20ab5-6632ae7bd20d4" |
| Content-Length header | 133813 |
| sha256 of the fetched page | c08a2b7e80945bbfd90e19de81ec8d0a4d3dc8401b814a1ab027c1ef122e9aaf |

## Extracted cell

Section "Bounds on A(n,6,w)", row n = 26, column w = 11 (the table lists w <= n/2; the mirror cell A(26,6,15) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d6/a26.6.11.13887H">13887</a><sup>Smi</sup>-42017<sup>Mo</sup></td>
```

Lower bound **13887** (label Smi; the page's entry for that label reads "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."), upper bound **42017** (label Mo: B. Mounits, T. Etzion and S. Litsyn, Advances of Math. in Communications 1 (2007) 173-195). The 13926-word code of this package exceeds the lower bound by 39 words.

## The start code

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d6/a26.6.11.13887H |
| fetched (UTC) | 2026-12-23T10:01:25Z |
| HTTP status | 200 |
| Last-Modified header | Mon, 21 Dec 2026 20:43:07 GMT |
| Content-Length header | 111105 |
| sha256 | a4e03c8a2dc02bf86363d0ecd443c9dbbb40fd891bf543984b44c876f5691422 |

It has 13887 words of length 26 and weight 11 at minimum distance 6 (each hexadecimal number written as its 26-digit binary expansion, padded on the left). It is the start of the search (how-we-built-it/COMMANDS.md) and the only code from outside the search in its ancestry. The object shares 13163 of its 13926 words with it (28 when the hosted code's coordinates are read in the reverse order). The file carries no licence statement; it is not copied into this package, and how-we-built-it/rebuild.sh downloads it.

## Other claims and codes for this cell

Read through the GitHub API at 2026-12-23T10:01:25Z:

- Pull request #1544, "[claim] constant-weight-codes: A(26,6,11) >= 13920 (table 13887)", by Benjamin Meadows, opened 2026-12-23T02:06:05Z, open (draft: true, not merged) as of 2026-12-23T09:59:54Z. Its code descends from the same start code by ruin and recreate alone (other seeds and settings) and is not in the ancestry of the object; the object shares 13185 words with it (28 with its coordinates reversed). This claim supersedes it.
- Pull request #1517 (12750 words), by Benjamin Meadows, opened 2026-12-19T21:30:28Z, closed without merging on 2026-12-22T18:01:55Z; pull request #1460 (12741 words), by Benjamin Meadows, opened 2026-12-14T05:19:03Z, merged on 2026-12-16T13:06:03Z. Both descend from the 12504-word code a26.6.11.12504H, not from Smith's code.
- Pull request #1396 (12724 words), by masoud-al, opened 2026-12-09T09:13:53Z, open (draft: true, not merged) as of 2026-12-23T09:59:54Z.
- Pull requests #1276 (12335 words), #1316 (12504), #1425 (12726, merged), #1445 (12728) and #1448 (12729) by Benjamin Meadows, and #1364 (12544), #1384 (12723) and #1439 (12727) by Denys Piven: all closed, all smaller.
- TROPHY_CASE.md (main branch, commit f74d96a764569e8c1b6c59984784c593bca07cc4) row 12: A(26,6,11) >= 12222. No pull request or issue names the mirror cell A(26,6,15) other than those above.
- https://github.com/DenysPiven/constant-weight-codes, folder codes/d6: files for this cell of 12723, 12724, 12726, 12727, 12741 and 12750 words; nothing larger.
- https://github.com/Musab-Banat/constant-weight-codes-records, folder codes: no file for A(26,6,11) or A(26,6,15).
