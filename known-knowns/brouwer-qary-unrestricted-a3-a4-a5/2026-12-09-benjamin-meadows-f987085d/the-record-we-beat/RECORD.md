# The record we beat: A3(16,5)

Fetched with one plain curl request. Times are UTC.

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/ternary-1.html |
| fetched (UTC) | 2026-12-09T21:08:18Z |
| HTTP status | 200 |
| Date header | Wed, 09 Dec 2026 21:08:24 GMT |
| Last-Modified header | Fri, 04 Dec 2026 09:52:01 GMT |
| ETag header | "2870-661cbd3eb07b7" |
| Content-Length header | 10352 |
| sha256 of the fetched page | 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef |

## Extracted cell

The table has rows n (an `ub` row of upper bounds and an `lb` row of lower bounds for each n) and columns d; its header row, as it appears in the page source (columns d = 3 to 15):

```
</TD><TD></TD><TD> 3 </TD><TD> 4 </TD><TD> 5 </TD><TD> 6 </TD><TD> 7 </TD><TD> 8 </TD><TD> 9 </TD><TD> 10 </TD><TD> 11 </TD><TD> 12 </TD><TD> 13 </TD><TD> 14 </TD><TD> 15 </TD></TR><TR><TD>
```

Rows n = 16, as they appear in the page source; the third number of each is the d = 5 column:

```
16ub </TD><TD></TD><TD> 1240029 </TD><TD> 424001 </TD><TD> 77217 </TD><TD> 27356 </TD><TD> 6235 </TD><TD> 1923 </TD><TD> 451 </TD><TD> 114 </TD><TD> 27 </TD><TD> 9 </TD><TD> 4 </TD><TD> 3 </TD><TD> 3 </TD></TR><TR><TD>
16lb </TD><TD></TD><TD> 1062882 </TD><TD> 216513 </TD><TD> 19683 </TD><TD> 6561 </TD><TD> 1458 </TD><TD> 486 </TD><TD> 243 </TD><TD> 54 </TD><TD> = </TD><TD> = </TD><TD> = </TD><TD> = </TD><TD> = </TD></TR><TR><TD>
```

Lower bound **19683**, upper bound **77217**.

## Notes on the page

The page gives no note on either bound of this cell. Under the table it says: "The table above is the one from A.E. Brouwer, H.O. Hämäläinen, P.R.J. Östergård & N.J.A. Sloane, Bounds on Mixed Binary/Ternary Codes, IEEE Trans. Inf. Th. 44 (1998) 140-161. with the following subsequent improvements:", and none of the improvements listed after it names A3(16,5).
