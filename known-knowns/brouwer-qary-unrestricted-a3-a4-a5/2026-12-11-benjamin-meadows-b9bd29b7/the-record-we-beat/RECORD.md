# The record we beat: A3(12,5)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/ternary-1.html |
| fetched (UTC) | 2026-12-12T04:01:41Z |
| HTTP status | 200 |
| Date header | Sat, 12 Dec 2026 04:01:42 GMT |
| Last-Modified header | Fri, 04 Dec 2026 09:52:01 GMT |
| ETag header | "2870-661cbd3eb07b7" |
| Content-Length header | 10352 |
| sha256 of the fetched page | 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef |

## Extracted cell

The table has rows n (an `ub` row of upper bounds and an `lb` row of lower bounds for each n) and columns d; its header row, as it appears in the page source (columns d = 3 to 15):

```
</TD><TD></TD><TD> 3 </TD><TD> 4 </TD><TD> 5 </TD><TD> 6 </TD><TD> 7 </TD><TD> 8 </TD><TD> 9 </TD><TD> 10 </TD><TD> 11 </TD><TD> 12 </TD><TD> 13 </TD><TD> 14 </TD><TD> 15 </TD></TR><TR><TD>
```

Rows n = 12, as they appear in the page source; the third number of each is the d = 5 column:

```
12ub </TD><TD></TD><TD> 19683 </TD><TD> 6839 </TD><TD> 1557 </TD><TD> 729 </TD><TD> 108 </TD><TD> 36 </TD><TD> 9 </TD><TD> 4 </TD><TD> 3 </TD></TR><TR><TD>
12lb </TD><TD></TD><TD> = </TD><TD> 4374 </TD><TD> 729 </TD><TD> = </TD><TD> 60 </TD><TD> = </TD><TD> = </TD><TD> = </TD><TD> = </TD></TR><TR><TD>
```

Lower bound **729**, upper bound **1557**. Not an `=` entry.

## Notes on the page

The only note on the page that names this cell is the upper bound "A3(12,5) ≤ 1557" in the list credited to "(Dion Gijswijt, Alexander Schrijver, Hajime Tanaka, New upper bounds for nonbinary codes based on the Terwilliger algebra and semidefinite programming, preprint, 2004; JCT (A) 113 (2006) 1719-1731.)". No note gives a lower bound for A3(12,5). The page says "The table above is the one from A.E. Brouwer, H.O. Hämäläinen, P.R.J. Östergård & N.J.A. Sloane, Bounds on Mixed Binary/Ternary Codes, IEEE Trans. Inf. Th. 44 (1998) 140-161. with the following subsequent improvements:", so the lower bound 729 is that of the 1998 table.
