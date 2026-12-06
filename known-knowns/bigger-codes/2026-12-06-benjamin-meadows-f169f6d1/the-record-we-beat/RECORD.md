# The record we beat: A(22,4,8)

Fetched with one plain curl request; a copy of the page is kept outside this folder. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-06T13:54:15Z |
| HTTP status | 200 |
| Date header | Sun, 06 Dec 2026 13:54:14 GMT |
| Last-Modified header | Sun, 06 Dec 2026 10:58:03 GMT |
| ETag header | "20135-661f4fbb96d13" |
| Content-Length header | 131381 |
| sha256 of the fetched page | 400c51a900910af97204f5a9042e5bb5f7f2ab4cec8c6ad40a542d477c18ef7d |

## Extracted cell

Section "Bounds on A(n,4,w)", row n = 22, column w = 8 (the table lists w <= n/2; the mirror cell A(22,4,14) is the same entry). The cell as it appears in the page source:

```
<td>16527<sup>p</sup></td>
```

Lower bound **16527** (label p: using partitions, see [BSSS] (A. E. Brouwer, J. B. Shearer, N. J. A. Sloane and W. D. Smith, IEEE Trans. Inform. Theory 36 (1990) 1334-1380)). No upper bound is printed in the d = 4 section; the Johnson bound is 20674.

## The published start data

The table gives no code file for this cell. Stage 1 builds a 16527-word partition product (the size of the table's lower bound, label p) from five partition files Brouwer hosts at https://aeb.win.tue.nl/codes/partitions/:

| file | HTTP status | Last-Modified header | sha256 |
|---|---|---|---|
| https://aeb.win.tue.nl/codes/partitions/part10.4/a.pk | 200 | Mon, 09 Nov 2009 14:19:21 GMT | 7f03c2165a2202475b924ad2b70b0ce20e27abcf2e5add4d447cb88d0e9abf0f |
| https://aeb.win.tue.nl/codes/partitions/part10.4/d.pk | 200 | Mon, 09 Nov 2009 14:19:21 GMT | 4227c31bf6797d51f0b84ba3f9bd1e5d1e12d164879e7fa21e10603e61ae1aeb |
| https://aeb.win.tue.nl/codes/partitions/part12.4/ag.pk | 200 | Mon, 22 Mar 2010 18:32:31 GMT | 8866dfb4405c83e111a81f013e184702c2820db4592e2561ddfd19c299c870a8 |
| https://aeb.win.tue.nl/codes/partitions/part12.4/ap.pk | 200 | Mon, 22 Mar 2010 18:32:31 GMT | 83a70203a57ca5f65427add4db8b1eda32c4ab9eef4f4c21285ca99787246d60 |
| https://aeb.win.tue.nl/codes/partitions/part12.6/j.pk | 200 | Mon, 22 Mar 2010 18:32:31 GMT | ddffecfc1b17701e828e38a79917bfa49ae29ee2d1f41a1cb17f71f01f3bd399 |
