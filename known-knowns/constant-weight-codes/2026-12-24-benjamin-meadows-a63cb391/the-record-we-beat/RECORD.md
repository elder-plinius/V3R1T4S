# The record we beat: A(25,6,11)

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

Section "Bounds on A(n,6,w)", row n = 25, column w = 11 (the table lists w <= n/2; the mirror cell A(25,6,14) is not listed separately). The cell as it appears in the page source:

```
<td><a href="cwc/d6/a25.6.11.8817H">8817</a><sup>Smi</sup>-24630</td>
```

Lower bound **8817** (label Smi; the page's entry for that label reads "Smi: Warren Smith, emails 2026-11-02, 17, 2026-12-21 with 1+4+3 codes."), upper bound **24630** (no label). The 8867-word code of this package exceeds the lower bound by 50 words.

## The start code

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/cwc/d6/a25.6.11.8817H |
| fetched (UTC) | 2026-12-24T03:42:37Z |
| HTTP status | 200 |
| Last-Modified header | Mon, 21 Dec 2026 20:43:07 GMT |
| Content-Length header | 70545 |
| sha256 | e6e4845cf02d59fca520f0428a7f39f041293d0e6b522efea07058b96a43e1df |

It has 8817 words of length 25 and weight 11 at minimum distance 6 (each hexadecimal number written as its 25-digit binary expansion, padded on the left). It is the start of the search (how-we-built-it/COMMANDS.md) and the only code from outside the search in its ancestry. The object shares 2 of its 8867 words with it (1 when the hosted code's coordinates are read in the reverse order). The file carries no licence statement; it is not copied into this package, and how-we-built-it/rebuild.sh downloads it.

## Other claims and codes for this cell

Read through the GitHub API at 2026-12-24T03:42:39Z:

- Pull request #1545, "[claim] constant-weight-codes: A(25,6,11) >= 8847 (table 8817)", by Benjamin Meadows, opened 2026-12-23T04:56:07Z, open (draft: true, not merged) as of 2026-12-24T03:42:39Z. Its 8847-word code is the output of stage 2 of this package; the object shares 8444 words with it (21 with its coordinates reversed). This claim supersedes it.
- Pull request #1371, "[claim] constant-weight-codes: A(25,6,11) >= 8761 (table 8733; PR #567 8734)", by Denys Piven, opened 2026-12-08T07:18:06Z, open (draft: true, not merged) as of 2026-12-24T03:42:39Z. Its 8761-word code shares no word with the object (25 with its coordinates reversed).
- Pull request #567, "[claim] constant-weight-codes: A(25,6,11) >= 8734 (table 8718; public claim 8720)", by DrZuzzjen, opened 2026-10-19T12:34:22Z, open (draft: true, not merged) as of 2026-12-24T03:42:39Z.
- Pull request #437, "[claim] constant-weight-codes: A(25,6,11) >= 8720 (table 8718)", by calgulbenkian, opened 2026-10-18T18:13:01Z, closed without merging on 2026-11-03T22:49:25Z.
- TROPHY_CASE.md (main branch, commit f74d96a764569e8c1b6c59984784c593bca07cc4) row 8: A(25,6,11) >= 8718. No pull request or issue names the mirror cell A(25,6,14) other than #1545, #1371 and #437 above.
- https://github.com/DenysPiven/constant-weight-codes, folder codes/d6: files for this cell of 8734 and 8761 words; nothing larger.
- https://github.com/Musab-Banat/constant-weight-codes-records, folder codes: no file for A(25,6,11) or A(25,6,14).
