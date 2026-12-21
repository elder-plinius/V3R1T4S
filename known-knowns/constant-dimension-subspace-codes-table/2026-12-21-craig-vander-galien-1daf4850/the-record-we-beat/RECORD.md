# Table and status snapshot for A_2(8,4;3)

## Live Bayreuth table attempt

- URL: https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/
- UTC: 2026-12-21T21:43:46Z
- Result: timeout (`URLError: <urlopen error timed out>` after 20 s; single honest GET, 0 retries)

## Newest Wayback Machine capture (Bayreuth table cell A_2(8,4;3))

https://web.archive.org/web/20260315045032id_/https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/ 2026-12-21T21:44:25Z 200 672a630e425257c98adca2de6d5fffcca9fe893aa78704ce15a1666afdb5e324
HTTP/1.1 200 OK
date: Mon, 21 Dec 2026 21:44:33 GMT
content-type: text/html; charset=utf-8
content-length: 19635
x-archive-orig-date: Sun, 15 Mar 2026 05:16:09 GMT

- Availability check: `https://archive.org/wayback/available?url=https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/` at `2026-12-21T21:44:06Z` (HTTP 200, SHA-256 `a1618c58622426f4533dc6038fae6c645a1fe6759b57660de1430439db783cd0`) returned closest snapshot `20260315045032` (2026-03-15).
- Dual cell `A_2(8,4;5)`: Wayback availability checks for `https://subspacecodes.uni-bayreuth.de/table/2/8/4/5/` (`2026-12-21T21:44:07Z`) and `http://subspacecodes.uni-bayreuth.de/table/2/8/4/5/` (`2026-12-21T21:44:25Z`) returned empty `archived_snapshots`; Bayreuth indexes `k <= n/2` (`A_2(8,4;5) = A_2(8,4;3)` by orthogonal duality).
- Extracted Bayreuth table bounds for `A_2(8,4;3)`: lower bound **1,326** (Östergård, ALCOMA15; Braun–Östergård–Wassermann 2016), upper bound **1,493**.

## Status source (Kurz survey, arXiv:2112.11766)

https://arxiv.org/abs/2112.11766 2026-12-21T21:44:07Z 200 24723303e32759e552581a62d1225c82e1632f1df345be55454c90db8b129dd6
HTTP/1.1 200 OK
date: Mon, 21 Dec 2026 21:44:07 GMT
content-type: text/html; charset=utf-8
content-length: 38689
last-modified: Mon, 24 Aug 2026 18:38:26 GMT

- Latest version: `[v3]` (2025-12-20).
- Survey bounds for `A_2(8,4;3)`: Section 5.7 cites Zhou, Chen, Zhang, Shi and He (WASA 2021, LNCS 12937, 253–262) for **1,331** (no public matrices); Section 7 cites **1,326** via prescribed automorphisms.
- Claimed witness: **1,353** (`+27` over Bayreuth `1,326`, `+22` over Zhou et al. / Kurz `1,331`, and `<= 1,493`).
