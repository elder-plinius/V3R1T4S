# The record we beat: A3(15,5)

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

Rows n = 15, as they appear in the page source; the third number of each is the d = 5 column:

```
15ub </TD><TD></TD><TD> 434815 </TD><TD> 149585 </TD><TD> 29213 </TD><TD> 9904 </TD><TD> 2204 </TD><TD> 685 </TD><TD> 165 </TD><TD> 39 </TD><TD> 10 </TD><TD> 6 </TD><TD> 3 </TD><TD> 3 </TD></TR><TR><TD>
15lb </TD><TD></TD><TD> 354294 </TD><TD> 83106 </TD><TD> 7929 </TD><TD> 3321 </TD><TD> 729 </TD><TD> 243 </TD><TD> 81 </TD><TD> 31 </TD><TD> = </TD><TD> = </TD><TD> = </TD><TD> = </TD></TR><TR><TD>
```

Lower bound **7929**, upper bound **29213**.

## Notes on the page

Notes on the page that name this cell: "A3(15,5) ≥ 7812" in the list credited to "(Antti Laaksonen & Patric R. J. Östergård, New Lower Bounds on Error-Correcting Ternary, Quaternary and Quinary Codes, pp 228-237 in: International Castle Meeting on Coding Theory and Applications ICMCTA 2017, Lecture Notes in Computer Science 10495, Springer, 2017)"; "A3(14,8) ≥ 123, A3(15,5) ≥ 7929 (Oscar Sanchez, email, 2026-10-17)."; and the upper bound "A3(15,5) ≤ 29213" in the list credited to "(Dion Gijswijt, Alexander Schrijver, Hajime Tanaka, New upper bounds for nonbinary codes based on the Terwilliger algebra and semidefinite programming, preprint, 2004; JCT (A) 113 (2006) 1719-1731.)".
