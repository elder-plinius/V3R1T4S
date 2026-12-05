# The record we beat: A(22,4,7)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-04T13:38:53Z |
| HTTP status | 200 |
| Date header | Fri, 04 Dec 2026 13:38:54 GMT |
| Last-Modified header | Thu, 03 Dec 2026 01:01:20 GMT |
| ETag header | "1ffbc-661b04c34d3ef" |
| Content-Length header | 131004 |
| sha256 of the fetched page | 6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7 |

## Extracted cell

Section "Bounds on A(n,4,w)", row n = 22, column w = 7 (the table lists w <= n/2; the mirror cell A(22,4,15) is not listed separately). The cell as it appears in the page source:

```
<td>8338<sup>p</sup></td>
```

Lower bound **8338** (label p: using partitions, see [BSSS] (A. E. Brouwer, J. B. Shearer, N. J. A. Sloane and W. D. Smith, IEEE Trans. Inform. Theory 36 (1990) 1334-1380)). No upper bound is printed in the d = 4 section; the Johnson bound is 10032.

## The start code (built from hosted partitions)

The table gives no code file for this cell. The search started from an 8338-word partition product (the size of the table's lower bound, label p) built from four partition files Brouwer hosts at https://aeb.win.tue.nl/codes/partitions/:

| file | Last-Modified header | sha256 |
|---|---|---|
| https://aeb.win.tue.nl/codes/partitions/part10.3/a.pk | Sat, 31 Oct 2009 15:42:29 GMT | 3cd5c57010157ee5a4a09082586f1fa7ea03a2471e9ba8a1a316531a9dd2d166 |
| https://aeb.win.tue.nl/codes/partitions/part10.5/a.pk | Wed, 09 Dec 2009 21:01:45 GMT | c3a387c619dcebba85ee6b65b8a9625c93268bbd08cde4f278d58ab0d6a0a405 |
| https://aeb.win.tue.nl/codes/partitions/part12.4/by.pk | Mon, 22 Mar 2010 18:32:31 GMT | a370052d089efc2748fd3821e85cf19d7ce224fe2619184b67cdd45814e396e1 |
| https://aeb.win.tue.nl/codes/partitions/part12.6/e.pk | Mon, 22 Mar 2010 18:32:31 GMT | 20b5cdc516cd380f4487e2b40dd54c50a72a11da4700e88951bac86b7c3ef4ae |
