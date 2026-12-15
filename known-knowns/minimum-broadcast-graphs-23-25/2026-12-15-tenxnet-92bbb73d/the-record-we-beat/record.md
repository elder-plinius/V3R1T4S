# The record we beat

## Primary table (named by the bank target)

M. Fakharan, *Dimensional Broadcast Schemes and Their Applications in Broadcast Graphs*, PhD thesis,
Concordia University, 2025, Section 1.3, printed pages 20-21.

- Record page: https://spectrum.library.concordia.ca/id/eprint/996508/
- PDF: https://spectrum.library.concordia.ca/id/eprint/996508/1/Fakharan_PhD_F2025.pdf
- Successful fetch: 2026-12-03T03:28:07Z, HTTP 200, 675409 bytes,
  sha256 50049e5c16c5de93455a3330d78621206acaca15ce4188282a6e01366b2033a0.
  The fetching tool did not record response headers.
- Re-fetch attempt: 2026-12-15T08:27:12Z, HTTP 403 Forbidden (Date: Tue, 15 Dec 2026 08:27:13 GMT;
  Server: Apache/2.4.71 (Ubuntu); Content-Type: text/html; charset=iso-8859-1; Content-Length: 335),
  sha256 of the 403 body 0246b604a5540e2ca167c196ab1eb326a3d260da526568c0e3b8622e5fda2f29.
- A member of the review panel fetched the PDF again on 2026-12-15 (about 08:35 UTC) and obtained the same 675409
  bytes with the same sha256 (see `panel/criterion.md`).
- Extracted cell, printed page 20: "B(23) = 33 or 34 [21, 83]". Printed page 21: "From 2014 till now, the
  values of B(23), B(24) and B(25) are unknown." References [21] and [83] of the thesis are Lü and Zhang
  (2000) and Mitchell and Hedetniemi (1980).
- Compared value: best published upper bound B(23) <= 34. Claimed: a broadcast graph with 33 edges.

## Secondary table

OEIS A007192, "Number of edges in minimal broadcast graph with n nodes".

- URL: https://oeis.org/A007192 (fetched as https://oeis.org/search?q=id:A007192&fmt=json)
- Fetch: 2026-12-15T08:29:30Z, HTTP 200 (date: Tue, 15 Dec 2026 08:29:31 GMT; content-type: application/json;
  content-length: 3167; server: cloudflare), sha256 1c8d492128732f854119c40b53ef9008175ccdf6c1fac40456a5c4225a2f28d2.
- Extracted cell: the data field ends at n = 22 (0,1,2,4,5,6,8,12,10,12,13,15,18,21,24,32,22,23,25,26,28,31);
  there is no term for n = 23.
